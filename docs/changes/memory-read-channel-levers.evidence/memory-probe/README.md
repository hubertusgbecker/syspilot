# Memory read-channel probe

Measures whether a Copilot CLI Actor reads and applies its memory. Evidence for Contract `docs/changes/memory-read-channel-levers.md`; results are in [../memory-reliability-concept.md](../memory-reliability-concept.md).

## Reproduce

1. Copy `fixtures/` to `/tmp/memprobe/` (the scripts and the agent files use this absolute path) and run `git init` in each of `r0 r2 v0 v2`.
2. Requirements: Copilot CLI 1.0.128 or newer and Python 3.9+; the scripts set `COPILOT_ALLOW_ALL=true`. Model via `PROBE_MODEL` (default `claude-haiku-5.5`). Each call costs about 0.1–0.3 AI credits.
3. `probe.py` runs the fact probes (start reads and fact retention after `/compact`); `probe2.py` runs the rule-application probe; `rerun_missing.py` tops up trials that failed for infrastructure reasons; `agg.py` aggregates `results_rules.jsonl` (Wilson intervals, Fisher tests).

## Fixtures

- `v0` / `r0`: only the two Jarvis-managed agent lines (baseline).
- `v2` / `r2`: baseline plus the imperative start/compaction line (lever L1).
- `v*` carry facts as canaries; `r*` carry rules as canaries in the agent body, `context.md`, a linked file, and a `sessionStart` hook.

## Data

- `results_rules.jsonl`: all rule-probe trials, including invalid ones (`valid: false`, excluded by a pre-set criterion: five lines parsed, compaction matches the condition, no network error).
- `results_valid.json`: valid fact-probe trials after `/compact`.

## Limits

One model, n = 10 per cell, toy sessions, no automatic mid-task compaction. See section 6 of the concept.
