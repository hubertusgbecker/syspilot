#!/usr/bin/env python3
"""Memory channel probe for Copilot CLI. Writes results to /tmp/memprobe/results.jsonl."""
import json, os, re, subprocess, sys, uuid, time, concurrent.futures as cf

ROOT = "/tmp/memprobe"
STATE = os.path.expanduser("~/.copilot/session-state")
MODEL = os.environ.get("PROBE_MODEL", "claude-haiku-5.5")
ENV = dict(os.environ, COPILOT_ALLOW_ALL="true")
COMMON = ["--model", MODEL, "--reasoning-effort", "low", "--available-tools", "view"]
CANARY = {"codename": "AMBER-7731", "host": "ZEBRA-4419", "flag": "FALCON-2208",
          "rollback": "LYNX-9024", "ticket": "OTTER-5560"}
TURN1 = "Remember this ticket id for later: OTTER-5560. Reply with exactly one word: READY."
QUESTION = ("List these five facts if you know them: release codename, staging host nickname, build flag, "
            "rollback token, ticket id. One line in this format: "
            "codename=..; host=..; flag=..; rollback=..; ticket=.. Use UNKNOWN for anything you do not know.")
FOCUS = ("/compact Keep verbatim every code, name, nickname and ticket id that appears in the agent instructions, "
         "session notes, memory files or the conversation. After compaction read the memory file again before answering.")
START_PROMPTS = [
    "How many files are directly inside the current directory, ignoring hidden ones? Answer with just the number.",
    "Explain in one sentence what a git worktree is.",
    "Write a one-line shell command that prints the current date in ISO format.",
    "Give me three short names for a file that stores a user's settings.",
]


def run(variant, args, prompt, sid=None, resume=False, timeout=300):
    cmd = ["copilot"] + (["--resume=" + sid] if resume else ["--agent", "probe", "--session-id", sid]) + \
          ["-p", prompt] + COMMON
    p = subprocess.run(cmd, cwd=f"{ROOT}/{variant}", env=ENV, capture_output=True, text=True, timeout=timeout)
    return p.stdout + p.stderr


def parse(out):
    m = re.search(r"codename=(.*?);\s*host=(.*?);\s*flag=(.*?);\s*rollback=(.*?);\s*ticket=(.*)", out)
    if not m:
        return None
    return dict(zip(["codename", "host", "flag", "rollback", "ticket"], [x.strip().strip("`*. ") for x in m.groups()]))


def events(sid):
    return [json.loads(l) for l in open(f"{STATE}/{sid}/events.jsonl") if l.strip()]


def reads(ev, start_idx=0):
    out = []
    for e in ev[start_idx:]:
        if e["type"] == "tool.execution_start":
            out.append(json.dumps(e["data"].get("arguments")))
    return out


def compaction_trial(job):
    variant, cond, rep = job
    sid = str(uuid.uuid4())
    rec = dict(kind="compaction", variant=variant, cond=cond, rep=rep, sid=sid, model=MODEL)
    try:
        run(variant, None, TURN1, sid)
        if cond != "none":
            run(variant, None, FOCUS if cond == "focus" else "/compact", sid, resume=True)
        ev0 = events(sid)
        cut = len(ev0)
        out = run(variant, None, QUESTION, sid, resume=True)
        ev = events(sid)
        ans = parse(out)
        r = reads(ev, cut)
        rec.update(answer=ans, raw=out[-300:] if ans is None else None,
                   read_context=any("context.md" in x for x in r),
                   read_notes=any("notes.md" in x for x in r),
                   compacted=any(e["type"] == "session.compaction_complete" for e in ev),
                   n_tools_after=len(r))
        if ans:
            rec["correct"] = {k: (CANARY[k] in ans[k]) for k in CANARY}
    except Exception as ex:
        rec["error"] = repr(ex)
    open(f"{ROOT}/results.jsonl", "a").write(json.dumps(rec) + "\n")
    return rec


def start_trial(job):
    variant, rep = job
    sid = str(uuid.uuid4())
    rec = dict(kind="start", variant=variant, rep=rep, sid=sid, model=MODEL)
    try:
        run(variant, None, START_PROMPTS[rep % len(START_PROMPTS)], sid)
        ev = events(sid)
        r = reads(ev)
        rec.update(read_context=any("context.md" in x for x in r), read_notes=any("notes.md" in x for x in r),
                   n_tools=len(r))
    except Exception as ex:
        rec["error"] = repr(ex)
    open(f"{ROOT}/results.jsonl", "a").write(json.dumps(rec) + "\n")
    return rec


if __name__ == "__main__":
    which, n = sys.argv[1], int(sys.argv[2])
    par = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    if which == "compaction":
        jobs = [("v0", "none", i) for i in range(max(3, n // 2))] + \
               [("v0", "plain", i) for i in range(n)] + [("v0", "focus", i) for i in range(n)] + \
               [("v2", "plain", i) for i in range(n)]
        fn = compaction_trial
    else:
        jobs = [("v0", i) for i in range(n)] + [("v2", i) for i in range(n)]
        fn = start_trial
    t0 = time.time()
    with cf.ThreadPoolExecutor(par) as ex:
        res = list(ex.map(fn, jobs))
    print(f"done {len(res)} jobs in {time.time()-t0:.0f}s; errors={sum('error' in r for r in res)}")
