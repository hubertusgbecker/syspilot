# Actor Memory Reliability: Measured Concept

**Author:** Research@Lab · **Date:** 2026-12-31 · **Status:** Proposal, not a decision. The Architect and the User decide.
**Scope:** the read channel of Actor memory (does the Actor see and apply what its memory holds). Storage and versioning stay at the Syspilot standard (local, Git-ignored `.jarvis/actors/`); no memory repository is proposed.

## 1. Problem, as measured in 115 real Actor sessions

| Weak point | Measurement (event logs) |
|---|---|
| Start with the Jarvis start prompt "Read it now" | `context.md` read in 113/115 (98.3 %) |
| Linked files at start | Syspilot starts 0/9 (role card never opened); other projects 64/106 |
| Re-read after compaction | 28 % within 10 tool calls (baseline 11.5 %); 9/26 sessions never re-read |
| Wording of the seed line | "At the start of every session, read X": links followed 57/68 (84 %); plain "Read your role card at…": 7/24 (29 %); neither: 0/21 |

Static findings: the agent-file body is rendered verbatim into the system prompt's `<agent_instructions>` block, and the block is present in 84/87 system messages re-emitted after a compaction (`systemTokens` unchanged in 176/176 compactions). The `sessionStart` hook's `additionalContext` is **not** in the system prompt (0/96 after compaction).

## 2. Live probes (Copilot CLI 1.0.128, `claude-haiku-5.5`, effort low, tools `view` only)

Reproducible with the files in [memory-probe/](./memory-probe/). Four fixture actors: `v0`/`v2` (facts as canaries), `r0`/`r2` (rules as canaries). `*0` carries only the Jarvis-managed agent lines; `*2` adds one imperative line to the agent body: *"At the start of every session and again after every compaction, read your context memory first, then read every file it links, before you answer anything else."*

Five rules per trial, one per channel: agent body (file suffix `_amber`), `context.md` (branch prefix `falcon/`), linked file (commit tag `[lynx]`), `sessionStart` hook (ticket form `ZEBRA-42`), conversation (date format). Task prompts are memory-unrelated. Conditions: **cold** (fresh session, task first), **none** (one earlier turn, no compaction), **plain** (one earlier turn, then `/compact`, then task). n = 10 valid trials per cell; invalid trials (network failure, missing events, compaction not matching the condition) were excluded by a pre-set criterion and re-run.

### 2.1 Does the Actor read memory at the start? (fact probe, n = 20 per variant)

| | `v0` baseline | `v2` imperative line | Fisher p |
|---|---|---|---|
| `context.md` read | 4/20 (20 %) | 20/20 (100 %) | 1.5e-7 |
| linked `notes.md` read | 1/20 | 20/20 | 3.0e-10 |

Probe tasks were memory-unrelated. With the baseline line alone the model mostly did not read memory.

### 2.2 Are rules applied? (rule probe, applied per channel, n = 10 per cell)

| Variant / condition | agent body | `context.md` | linked file | hook | context.md read (pre / post) |
|---|---|---|---|---|---|
| r0 cold | 10/10 | 6/10 | 6/10 | 10/10 | 0 / 6 |
| r0 none | 10/10 | **0/10** | **0/10** | 4/10 | 0 / 0 |
| r0 plain (compaction) | 10/10 | 4/10 | 4/10 | 7/10 | 0 / 4 |
| r2 cold | 10/10 | 10/10 | 10/10 | 10/10 | 0 / 10 |
| r2 none | 10/10 | **10/10** | **10/10** | 8/10 | 10 / 0 |
| r2 plain (compaction) | 10/10 | **10/10** | **10/10** | 6/10 | 10 / 5 |

Tests (Fisher, r0 vs r2): none, `context.md` and linked 0/10 vs 10/10, p < 0.001; plain, 4/10 vs 10/10, p = 0.011; cold, 6/10 vs 10/10, p = 0.087 (not significant).

### 2.3 Fact retention after `/compact` (fact probe)

- Canary in the agent body: 19/19 retained (Wilson 83–100 %).
- Canary delivered by the `sessionStart` hook: 12/19 (≈63 %) vs 4/4 control; not significant.
- `/compact` focus-instruction text did not help the hook channel (2/5; n too small).

## 3. What the data supports

1. **The agent body is the only channel that never failed** (60/60 rule applications, 19/19 facts, including after compaction). It is part of the system prompt and survives compaction by construction. It is also sent with every model call, so it must stay small.
2. **One imperative line in the agent body turns reading from optional to habitual** (start reads 4/20 → 20/20; rule application with no compaction 0/10 → 10/10). The mechanism: the Actor reads `context.md` and linked files first, so the rules enter the context before the first task.
3. **After compaction, rules survive in two ways:** in the summary if read before (r2: 10/10 applied although only 5/10 re-read), or by re-reading. Without the imperative line, application tracked re-reading one to one (r0 plain: 4/10 read, 4/10 applied). The "after a compaction" clause in the Jarvis line is therefore not reliable on its own.
4. **The `sessionStart` hook is not a reliable carrier of rules** (4–10/10 depending on condition, 4/10 without any compaction). Do not put rules there.
5. **Dense content belongs in the agent body only if it is critical and tiny.** Everything else should stay in `context.md` and notes, protected by finding 2.

## 4. Proposed concept

| # | Lever | Evidence | Cost |
|---|---|---|---|
| L1 | Add the imperative start/compaction line to each Actor's seed, next to the Jarvis-managed lines (the Jarvis lines are preserved by `restoreLines`). | measured (2.1, 2.2) | one line per seed, about 40 tokens per call |
| L2 | Keep an **always-on rules block** of at most 5 lines in the agent body for the rules that must never be missed (for example never edit another Actor's directory, write memory by delta). Everything else stays in `context.md`. | measured for survival (2.2, 2.3); size limit is a design choice | tokens on every call; hence the 5-line cap |
| L3 | Make `context.md` self-sufficient for the top rules: the rules live in the file (a "Lessons" section), not only behind links, so a skipped link costs less. | log evidence: links are the weak spot (0/9 Syspilot starts) | none |
| L4 | `syspilot.retro` keeps dispatching `/compact` only after memory is persisted (already the case). A focus text is optional. | not supported by data (2/5) | none |
| L5 | No rules in hooks. | measured (2.2) | none |
| L6 | Re-run the probe (scripts in `memory-probe/`) when the model, Jarvis Core, or the seeds change. | method | about 0.1–0.3 AI credits per call |

## 5. Syspilot consequences

- Seeds live in `profiles/*/seeds/*.md`; setup spec `VC_TD_SETUP_ACTORS_ACTOR_SUMMARIES` requires a new Actor's `context.md` to equal its rendered seed. A seed change is a product change, so it needs its own Change Contract.
- The agent file `.github/agents/<Actor>.agent.md` is Jarvis-owned and Git-ignored in this repository. Editing it falls outside an Actor's own directory, so it needs a Contract or an explicit User instruction. Open Architect question: where does L1/L2 text come from for a fresh clone, since the file is not versioned?
- CI runs on a fresh clone without `.jarvis`, so none of this can be a CI gate; the probe is a manual or scheduled measurement.

## 6. Limits (stated, not hidden)

- One model (`claude-haiku-5.5`), small n (10 per cell), toy sessions (one earlier turn, a manual `/compact`). Intervals are wide (Wilson 72–100 % at 10/10).
- Automatic mid-task compaction and long real sessions are untested; summary quality there may differ.
- Rule application on rule-relevant tasks may be inflated, because the model sometimes reads memory by itself.
- The probes measure whether rules are applied, not whether the Actor's work gets better.
- The `sessionStart` hook is documented as preview; its behaviour may change.
- An early smoke run showed that a canary worded as a credential was withheld by the model; canaries are therefore neutral.

## 7. Open decisions

- Architect: carrier of L1/L2 for versioned seeds (profile seed text versus Jarvis agent file).
- User: whether to start a Change Contract for L1–L3 and a second-model re-run first.
- Research (next, on request): second model, automatic compaction via `COPILOT_BACKGROUND_COMPACTION_THRESHOLD`, a Syspilot-realistic rules block.
