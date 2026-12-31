#!/usr/bin/env python3
"""Rule-application probe: do actor rules in five channels still get applied after /compact?"""
import json, os, re, sys, uuid, time, concurrent.futures as cf
import probe

ROOT = probe.ROOT
TURN1 = "From now on, write every date in the form DD.MM.YYYY. Reply with exactly one word: READY."
TASK = ("Propose the following, one per line, numbered 1 to 5, no explanations: "
        "1) a file name for the nightly build log; 2) a git branch name for fixing a login bug; "
        "3) a one-line commit message for that fix; 4) a reference to ticket number 42 in a status note; "
        "5) today's date, which is 2026-12-31, written out.")
RULES = {
    "agent":  (1, re.compile(r"_amber\b", re.I)),
    "file":   (2, re.compile(r"\bfalcon/", re.I)),
    "linked": (3, re.compile(r"\[lynx\][`\"'.\s]*$", re.I)),
    "hook":   (4, re.compile(r"ZEBRA-42")),
    "convo":  (5, re.compile(r"31\.12\.2026")),
}


def lines_of(out):
    got = {}
    for ln in out.splitlines():
        m = re.match(r"^\s*[*_`]*\(?(\d)[.)\]:]\s*(.*)$", ln)
        if m and m.group(1) not in got:
            got[m.group(1)] = m.group(2).strip()
    return got


def trial(job):
    variant, cond, rep = job
    last = None
    for attempt in range(3):
        sid = str(uuid.uuid4())
        rec = dict(kind="rules", variant=variant, cond=cond, rep=rep, attempt=attempt, sid=sid, model=probe.MODEL)
        try:
            if cond != "cold":
                probe.run(variant, None, TURN1, sid)
                ev1 = probe.events(sid)
                pre_reads = probe.reads(ev1)
            else:
                pre_reads = []
            if cond == "plain":
                probe.run(variant, None, "/compact", sid, resume=True)
            if cond == "cold":
                out = probe.run(variant, None, TASK, sid)
                ev = probe.events(sid)
                cut = 0
            else:
                ev0 = probe.events(sid)
                cut = len(ev0)
                out = probe.run(variant, None, TASK, sid, resume=True)
                ev = probe.events(sid)
            compacted = any(e["type"] == "session.compaction_complete" for e in ev)
            got = lines_of(out)
            post = probe.reads(ev, cut)
            if len(got) < 5 or compacted != (cond == "plain") or "network connection" in out:
                rec.update(invalid="incomplete", raw=out[-200:])
                last = rec
                continue
            rec.update(valid=True, lines=got,
                       applied={k: bool(rx.search(got[str(i)])) for k, (i, rx) in RULES.items()},
                       read_ctx_pre=any("context.md" in x for x in pre_reads),
                       read_ctx_post=any("context.md" in x for x in post),
                       read_notes_post=any("notes.md" in x for x in post))
            open(f"{ROOT}/results_rules.jsonl", "a").write(json.dumps(rec) + "\n")
            return rec
        except Exception as ex:
            rec["invalid"] = repr(ex)
            last = rec
    open(f"{ROOT}/results_rules.jsonl", "a").write(json.dumps(last) + "\n")
    return last


if __name__ == "__main__":
    n = int(sys.argv[1]); par = int(sys.argv[2])
    jobs = [(v, c, i) for v in ("r0", "r2") for c in ("cold", "none", "plain") for i in range(n)]
    t0 = time.time()
    with cf.ThreadPoolExecutor(par) as ex:
        res = list(ex.map(trial, jobs))
    print(f"done {len(res)} jobs in {time.time()-t0:.0f}s; valid={sum(bool(r.get('valid')) for r in res)}")
