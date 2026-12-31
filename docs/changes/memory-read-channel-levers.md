# Change Contract: Actor Memory Read-Channel Levers L1–L3

**Status:** active<br>
**Definitions:** `docs/Syspilot Contracts/change.md`. Read it first; this Contract applies.<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** User release of `Intent & Release`<br>
**Created:** 2026-12-31<br>
**Assigned crew:** Crew1<br>
**Branch:** development (planned; to be confirmed by the Architect at the start gate)<br>
**Operation Mode:** user-guided<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|
| 2026-12-31 15:05 | Project Manager | User | Contract drafted from the Research@Lab request; requests `Intent & Release` check |

## Resources

| Resource | Held by | Status |
|---|---|---|
| Crew1 | Project Manager | not held (acquired at start gate) |
| development | Project Manager | released |

## Intent

**Intent:** Make Actors read their context memory and linked files reliably at session start and after compaction, and make the top rules survive compaction. Implement the three levers from the measured concept:
- **L1:** add the imperative start and compaction line to each Actor seed in `profiles/*/seeds/*.md`: "At the start of every session and again after every compaction, read your context memory first, then read every file it links, before you answer anything else."
- **L2:** an always-on rules block of at most 5 lines in the Actor agent body, for rules that must never be missed. Carrier is an open Architect decision (see Records).
- **L3:** the top rules sit directly in each Actor's `context.md` in a "Lessons" section, not only behind links.

Target release: next minor after v0.15.0 (v0.15.x), per the User's answer.<br>
**Oracle:** (1) The probe in `docs/changes/memory-read-channel-levers.evidence/memory-probe/` is re-run after the Change and matches or exceeds the baseline in the concept (start reads 20/20, rule application 10/10 without compaction, 10/10 after compaction). (2) The seed change, the setup spec `VC_TD_SETUP_ACTORS_ACTOR_SUMMARIES` in `docs/syspilot/tool-dev/setup.rst`, and `tests/test_flight_profiles.py` agree; the test suite passes. (3) The strict documentation build exits 0 with 0 warnings. (4) A second-model re-run (Acceptance check, see below) does not contradict the result.

**Out of scope:** L4 (`/compact` focus text, no evidence), L5 (no rules in hooks), L6 (re-run of the probe as a recurring job, optional later), any OKF migration, any memory repository. Storage and versioning stay at the Syspilot standard (local, Git-ignored `.jarvis/actors/`); the User decided this.

**Constraints:**
- A seed change is a product change. The setup spec requires that a new Actor's `context.md` equals its rendered seed, so the spec and its tests are updated in the same Change.
- `.github/agents/<Actor>.agent.md` is Jarvis-owned and Git-ignored; Jarvis preserves lines outside its two managed lines. A fresh clone has no such file. The Architect decides the carrier for L1 and L2 for versioned seeds.
- CI runs on a fresh clone without `.jarvis`, so the probe cannot be a CI gate; it is a manual or scheduled measurement.
- An Actor changes only its own `context.md`. L3 edits in other Actors' memory happen only under their own Goal or on the User's explicit instruction.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Intent & Release** | Project Manager | Intent, Oracle, mode, and branch are recorded; User releases the Contract. | User | open |
| **Architecture & Specification** | Architect | `### Impact` records the query and a disposition for each Need touched by the setup spec and seeds. The Architect decides the L1/L2 carrier for versioned seeds and records it in `### Architecture Decision Records (ADR)`. The spec change for `VC_TD_SETUP_ACTORS_ACTOR_SUMMARIES` is written. | Quality | open |
| **Design Review** | Developer | The L1 and L2 text, the 5-line cap, and the L3 placement match the concept; no alternative is proposed without evidence. | Architect | open |
| **Infrastructure Impact** | Admin | `### Infrastructure & Tooling` records the effect on Jarvis-managed agent files, `restoreLines`, and fresh-clone setup, and whether an existing Actor needs a manual step. | Quality | open |
| **Implementation** | Developer | Seeds in `profiles/tool-dev/seeds/` and `profiles/generic/seeds/` carry L1; L2 is applied in the carrier the Architect chose; the setup spec and `tests/test_flight_profiles.py` match. | Quality | open |
| **User Documentation** | Technical Writer | The setup documentation (`docs/syspilot/tool-dev/setup.rst`) and the Actor memory documentation describe the new line and the Lessons section. The strict build is clean. | Quality | open |
| **Example Sync** | Technical Writer | Example Actor memory in the docs is consistent with the L3 format. | Quality | open |
| **Acceptance Testing** | Tester | `.venv/bin/python -m unittest discover -s tests` passes. The probe re-run (`tmp/memory-probe/`) with `claude-haiku-5.5` matches the baseline. The second-model re-run passes as an Acceptance check. | Quality | open |
| **Memory Lessons (L3)** | Project Manager | Each affected Actor has a "Lessons" section in its own `context.md` with the top rules, or a recorded reason why not. Each Actor makes its own edit under its own Goal. | Quality | open |
| **User Validation** | Quality | Observable outcome is presented from Crew1 and accepted directly by User. | User | open |
| **Integration & Closure** | Project Manager | All other active Goals are checked; locks released; statistics recorded. | — | open |

## Records

### Evidence Source

The concept, probe, and background analysis are committed as `6b71770` (Research) under the versioned path `docs/changes/memory-read-channel-levers.evidence/`:
- `docs/changes/memory-read-channel-levers.evidence/memory-reliability-concept.md`
- `docs/changes/memory-read-channel-levers.evidence/syspilot-memory-concept-report.md`
- `docs/changes/memory-read-channel-levers.evidence/memory-probe/` (README with reproduce steps, probe scripts, raw results, fixtures)

The folder sits under `docs/changes/`, so the Sphinx build excludes it. The probe fixtures use the absolute path `/tmp/memprobe` (see the README). When the Contract is archived under `docs/changes/vX.Y.Z/`, the `.evidence` folder moves with it.

Impact is unblocked (Research, 2026-12-31).

### Impact

Impact query: not yet run. Architect records start IDs `VC_TD_SETUP_ACTORS_ACTOR_SUMMARIES`, `REQ_TD_SETUP_SEEDS_AND_DISCOVERY`, and the seed files; direction both; depth 2.

| Artifact or Need | Disposition | Rationale | Commit |
|---|---|---|---|

### Architecture Decision Records (ADR)

| Decision | Rationale | Commit |
|---|---|---|

### Design Decision Records (DDR)

| Decision | Rationale | Commit |
|---|---|---|

### User Decisions

- Upstream PR: a pull request from the fork `hubertusgbecker/syspilot` to `enthali/syspilot`, targeting the next release (v0.15.x), is created only after Closure. It is not opened as a draft earlier. Decided by User on 2026-12-31.

### Open Decisions

- Architect: carrier of L1 and L2 for versioned seeds (profile seed text versus Jarvis agent file). Blocks Implementation.
- Architect: whether L3 is delivered as a template change or only as a per-Actor migration.
- Research: commit the evidence source. Done in `6b71770` (see Evidence Source). Impact unblocked.

### Verification

| Owner | Command, walkthrough, or review | Outcome | Commit |
|---|---|---|---|

### Infrastructure & Tooling

| Surface | Change or assessment | Rationale | Commit |
|---|---|---|---|

### Findings & Final Approval

| Round | Severity | Goal | Owner | Finding or approval | Commit |
|---|---|---|---|---|---|
