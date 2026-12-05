# Change Contract: migration-checks

**Status:** approved<br>
**Process owner:** Project Manager<br>
**Current responsibility:** Developer<br>
**Current blocker:** none<br>
**Created:** 2026-12-05<br>
- **Operation Mode**: user-guided

## Handover log

Owned by: Project Manager

The handing-over actor appends one line as the last act before handing over, in the same commit that changes `Current responsibility`, taking `Date` as `YYYY-MM-DD` and `Time` as `HH:MM` in 24-hour local time from the system clock at that moment. The note states what the owner did and the facts that change the next owner's situation; evidence stays in the owner's section and remaining work in the open rows. The handover goes to the next actor that follows from the logical flow of the Change. The log explains transitions; the header stays authoritative.

| Date | Time | From | To | Note |
|--|--|--|--|--|
| 2026-12-05 | 17:20 | Project Manager | Architect | Contract released by the User. Settled: I2 stays Contract text plus probe command; runs get only `migration.md` and three files, at most five runs. Open for you: OPEN 1 to 4 and 6 (you propose, the User decides). |
| 2026-12-05 | 18:43 | Project Manager | Architect | User decided OPEN 1 to 4 and 6 in chat: `check` in a new skill `syspilot.migration-check`; `status` and `mark` in `syspilot.migration-map`; five checks as proposed, the two unchecked points stay with Quality and the history and are named as the validator's limit; all three commands a duty (check before every gate request by the Project Manager, a failing check stops the request); large wave = 10 or more findings per run, or any change to a standing rule, gate row or format block; the User reviews the threshold after the first uses; the Architect checks that the small-migration profile limits the cost for very small migrations. Open for you: record the decisions in your rows, write the specification, complete the Observable Outcome with the Project Manager, who presents it for approval. |
| 2026-12-05 | 17:22 | Architect | Project Manager | Proposals for OPEN 1 to 4 and 6 are in Decisions And Evidence, each with a recommendation and reason; the Apache header question is decided (not needed). The User decides; I write the specification after that. |
| 2026-12-05 | 18:48 | Architect | Project Manager | Decisions recorded, specification written (new `SYSP_REQ_MIGRATION_CHECK`, `status` and `mark` in the map requirement, duties, profile, I1 as a development requirement), Observable Outcome completed for the User's approval. I1 does not go into `migration.md`, as the User allowed; reason in the OPEN 6 row. |
| 2026-12-05 | 18:52 | Project Manager | Developer | Spec and Observable Outcome approved by the User (re-approval after the intent change). Corrections made: I1 location is recorded as the Architect's decision with his reason, not as a User statement; the rule 5 proof-row sentence is written out. Open for you: implement `check`, `status` and `mark`, the new skill, both copies of `migration.md` and the tests as specified; then Tester. |
| 2026-12-05 | 19:10 | Developer | Tester | Implemented: skill `syspilot.migration-check` (`check`), `status` and `mark` in `syspilot.migration-map`, both copies of `migration.md` (identical), tests. Open: Tester rows. Evidence in Implementation And Unit Verification. |
| 2026-12-05 | 22:54 | Project Manager | Architect | Review of PR #8 triaged with the User; intent widened and approved again (request mode `check --request-gate N`, probe counting rule, I1 runs outside the limit of five, at most two). Open for you: specify the request mode and the probe counting rule (Gate 6 rows by time, waiver bound to its gate, redesign without Gate 3, no build step) and put the rule to the User before it is built; the I1 limit text; the open Impact query; review points 3 to 6 and 8 as they touch the specification. Then Developer and Tester reassess their rows. |
| 2026-12-05 | 22:59 | Architect | Developer | Specified: request mode, probe counting rule (confirmed by the User with two changes), `mark` and `status` details, profile boundary, I1 limit; Impact query run and dispositioned. Open for you: change `check`, `status`, `mark`, both copies of `migration.md` and the tests to the new specification, then reassess your rows; the Tester follows. |

## Intent And Outcome

**Status:** approved<br>
**Approval evidence:** The User approved the widened text in chat on 2026-12-05 (review of PR #8 at 30ba123, decisions of the User in chat on 2026-12-05, see Extension below). Earlier: the User approved the completed Observable Outcome in chat on 2026-12-05, with two corrections recorded in Decisions And Evidence and in this text. Earlier: the User stated the request in chat on 2026-12-05: two check tools for the Migration Contract, plus four improvements the User asked to bring into this Change, named I1 to I4 below: a confirmation run after large fix waves, a way to check the rule 5 blocks, a run with the real actor chain, a small-migration profile.

### Goal

The Migration Contract gets two small check tools and four process improvements (I1 to I4).

Tools (standard library only, deterministic, language and tool neutral, like the skill `syspilot.migration-map`):

- **A. Validator.** (Extended on 2026-12-05: the command also has a request mode, `check --contract FILE --request-gate N`, which checks the preconditions of the still open gate N before the Project Manager asks the User for it, for example the rule 5 probe row for Gate 3 or Gate 6. It only reads and sets nothing. A mandatory negative test: Gate 3 is `pending`, phase 2 is complete, the probe row is missing, and the request is stopped.) Reads a committed Migration Contract instance (Markdown) and reports violations. It only reads and never sets a gate. Examples of what it finds: a gate set before its phase is done, a gate set by someone other than the User, an invalid status value, `not verified` counted as passed, a missing mandatory field in the Evidence Manifest, expected divergences without User confirmation.
- **B. Status command.** Counts from `manifest.tsv` which units already have their target file on disk and lists the missing ones. It also writes the manifest lines for `target none` and `scaffold` itself, so they are no longer added by hand after the skill call.

Improvements to the Contract (the User asked for these in chat on 2026-12-05, after the Project Manager listed possible improvements):

- **I1.** A confirmation run by a fresh actor is required after a large fix wave or after a change to rule 5. A confirmation run required by I1 does not count against the limit of five runs; at most two such runs are added, and the evidence names the revision that was checked. The limit of five stays for all other runs.
- **I2.** Rule 5 becomes checkable, not only described, inside the earlier decision: Contract text plus a probe command, no enforcement technique (see Decisions And Evidence).
- **I3.** The real actor chain (separate reviewer and translator B) is tested in a run with the Syspilot actors.
- **I4.** A profile for small migrations is defined once, in one place, instead of single omission clauses.

### Value

The gates are the core of the Migration Contract, but today only a human reviewer checks them. Rule 2 ("done is a file on disk") and the burndown in phases 4 and 5 are manual work, and the manifest lines for `target none` and `scaffold` cannot be checked. Two trials showed that fix waves create new gaps, that rule 5 was waived or only name-guarded, that the single-agent shortcut hid the actor chain, and that ceremony cost more than the work on small migrations.

### Scope

Product behavior that may change: the Migration Contract text (both copies), the skill `syspilot.migration-map` and the new skill `syspilot.migration-check`, their tests, and the requirement and its verification criteria for the Migration Contract.

Rules:

- The validator replaces no gate and no User entry. It only finds errors.
- No code is copied from the Code Migration Kit. Only the idea of `queue_runner` (status from disk) is taken over. An Apache header is needed only if kit code is taken over; the Architect decides and gives the reason.
- No enforcement technique (no adapter, no sandbox, no control store). That stays left out. I2 stays inside this rule.
- Both copies of `migration.md` (`docs/Example Contracts/` and `docs/Syspilot Development Contracts/`) stay identical. The text changes only where it names the new commands or states one of I1 to I4.
- No trial and no trial file in the repository. The confirmation run and the actor-chain run live outside the repository, are never committed and are never named in any repository file or commit message; the Contract records findings in general terms only.

Extension (User decisions in chat on 2026-12-05 after a review of PR #8 at 30ba123): the request mode of `check`; the Architect specifies the counting rule for the rule 5 probe rows (point in time of each row at Gate 6, a waiver bound to its gate, a redesign without Gate 3, a target without a build step) and the User confirms it before it is built; the limit rule of I1 above. The review points on package list, negative tests, `status` limits, actor-chain evidence, the per-commit path check and the steps before merge go to their owners without a new approval.

Not in scope: anything the User did not ask for in this Change, for example a different language pair, a judge runner, an inventory checker, a sample selector, automated cross-reference tests of the Contract text.

### Observable Outcome

- The request mode `check --contract FILE --request-gate N` stops a request when a precondition of gate N is missing, and the negative test above shows it.
- The validator, the command `check` of the new skill `syspilot.migration-check`, run on a valid instance, reports no violation and exits 0; run on an instance with each of its five checks broken, it reports one line per violation and exits 1. It only reads; the two points it does not read (who set a gate, the User's confirmation of expected divergences) are named as its limit. Tests show this.
- The commands `status` and `mark` of the skill `syspilot.migration-map`, run on a `manifest.tsv`, print the count of units with and without their target file and list the missing ones, and write the `target none`, `scaffold` and `support` rows. Tests show this.
- The Contract makes the three commands a duty (`mark` in phase 2, `status` as the phase 4 queue, `check` by the Project Manager before every gate request), names both skills as prerequisite, and carries one small-migration profile (I4) and one rule for the proof row of rule 5 (I2): the procedure field of that row starts with the word `probe:`, so that the command `check` can find the row. The confirmation rule (I1) is a requirement on the Contract's own development, not text of the example, and is checked at Quality's review.
- A confirmation run and a run with the actor chain were made, and the Contract records their findings in general terms and the fixes.
- Both copies of `migration.md` are identical, the tests pass, and no trial file is in the tree or the history.

## Artifacts, Ownership And Process Gates

**Applicability:** Each artifact owner decides and updates its own row.<br>
**Scope change:** When the approved intent widens after a row reached a terminal status, `Intent and outcome` returns to `draft` until it is approved again, and each owner whose terminal row the wider intent may affect reassesses it: the owner sets the row back to `pending` or records in the row why its evidence still holds.<br>
**Ownership:** The `Owner` column of this table is the only statement of artifact and gate ownership in the Contract; section headings name no artifact owner.<br>
**Status:** pending

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Intent and outcome | yes | Project Manager | Goal, value, scope, and observable outcome are explicit and approved | approved |
| Contract release | yes | User | User authorization to start the Change; no other actor may set this gate; released by the User in chat on 2026-12-05 | approved |
| Version control | yes | Project Manager | Branch `feature/migration-checks` from `origin/development`; squash-integrated into `development` at closure | active |
| Infrastructure impact | yes | Admin | Workflow, CI and packaging artifacts that run or package the skills are confirmed by their owner or `not applicable` with a reason; the workspace outside the repository for the confirmation run and the actor-chain run is arranged | pending |
| Product specification and architecture decisions | yes | Architect | The four open points decided with the User; the four improvements and the two tools specified; Affected Artifacts dispositioned | complete |
| User-facing documentation | to be decided | Technical Writer | A guide or `doc` Need that names the skills or the Contract procedures is current; strict build passes | pending |
| Implementation and unit verification | yes | Developer | Tools, skill changes and both copies of `migration.md` (identical) written; unit tests with commands and results recorded | complete |
| Acceptance test design and results | yes | Tester | Requirement tests for both tools and for the Contract text; the confirmation run and the actor-chain run with their gaps in general terms; baseline and final check for "no trial file" | pending |
| Quality review | yes | Quality | Quality reviewed the recorded commands and results; judgment `proceed`; no open quality issue | pending |
| User validation and approval | yes | User | Observable outcome accepted or changes requested | pending |
| Closure decision | yes | Project Manager | Final outcome, validation disposition and integration state recorded | pending |

## Architecture And Specification

**Status:** complete

### Affected Artifacts

Impact query: `get_need_links.py ID --direction both --depth 2 --flat --no-build` for `SYSP_REQ_MIGRATION_CONTRACT`, `SYSP_REQ_MIGRATION_MAP` and `SYSP_REQ_MIGRATION_CHECK`, run on 2026-12-05 after the specification of the request mode. Result for the Migration needs: the three requirements, their eleven, six and two verification criteria, `SYSP_US_MIGRATION_CONTRACT`, `SYSP_AC_MIGRATION_CONTRACT_1`, and the documents `SYSP_DOC_EXAMPLE_CONTRACTS`, `SYSP_DOC_CUSTOMIZATION`, `SYSP_DOC_METHODOLOGY`, `SYSP_DOC_UPGRADE`. The Contract requirements further reach `SYSP_REQ_CONTRACT_DOCUMENTS` and the wider Contract and Release needs through `specializes`; none of them states migration behavior, so none changes. Dispositions: the four documents go to the Technical Writer, who decides whether each names the skills or the Contract procedures; `SYSP_AC_MIGRATION_CONTRACT_1` is read by the Tester for fit with the new text (no change by the Architect).

| Artifact | Change | Rationale |
|---|---|---|
| `docs/Example Contracts/migration.md` and `docs/Syspilot Development Contracts/migration.md` | change | Names the three commands as a duty, the limit of `check`, the `probe:` start of the rule 5 proof row, both skills as prerequisite, and one section for the small-migration profile with a migration fact row; no section for I1 |
| `.github/skills/syspilot.migration-map/` (`SKILL.md`, `scripts/migration_map.py`) | change | New subcommands `status` and `mark` |
| `.github/skills/syspilot.migration-check/` (`SKILL.md`, `scripts/migration_check.py`) | new | The validator `check` |
| `docs/syspilot/requirements/req_migration_contract.rst` | changed by the Architect | `SYSP_REQ_MIGRATION_CONTRACT` with VCs 9 to 11, `SYSP_REQ_MIGRATION_MAP` with VC 6, new `SYSP_REQ_MIGRATION_CHECK` with VCs 1 and 2 |
| `tests/` | new and changed | Tests of the three commands (`test_migration_map.py` extended, a new test file for `check`) and acceptance checks of the Contract text (`test_acceptance_migration_contract.py`) |
| `.github/skills/syspilot.migration-check/SKILL.md` | change after the request mode | Names `--request-gate`, the probe rules and the limits of `check` |
| `NOTICE` | unchanged | The text stays true, see the Apache header row |

### Decisions And Evidence

| Decision or check | Evidence |
|---|---|
| Trial material stays outside the repository and is not named in it | User request of 2026-12-05 |
| OPEN 1, decided by the User with the Architect: place of the validator, a new skill (for example `syspilot.migration-check`) or a command in `syspilot.migration-map` | **Decided by the User (chat 2026-12-05).** `check` is a new skill `syspilot.migration-check`; `status` and `mark` are subcommands of `syspilot.migration-map`. This changes the Architect's proposal, which put all three in one skill to keep the run inputs at three files. Consequence, also decided: the run inputs gain the new skill as a further prerequisite file set (the earlier decision of three files is widened by exactly this). Specified in `SYSP_REQ_MIGRATION_CHECK` and `SYSP_REQ_MIGRATION_MAP`. |
| OPEN 2, decided by the User with the Architect: the minimum checks of the validator (proposal: the five named in the Goal) and the output (one line per violation, exit code) | **Decided by the User (chat 2026-12-05).** Command `check --contract PATH`, five checks, one line per violation `LINE: CODE: text` on standard output, exit 0 when none, 1 when any, 2 when the file cannot be read or is not a Migration Contract instance. (1) Gate order: a gate row is `approved` only when the phase row before it is `complete` or `not applicable` and every earlier gate is `approved`. (2) Status values: each Status cell is one of the values the canonical template lists for that row. (3) Evidence: every `complete` phase has a Phase Evidence row with all five fields and one of the four result statuses; a `complete` phase with result `failed` is a violation; `not verified` or `unsupported` on a `complete` phase needs a Deviation Log entry that names the phase, else it is counted as passed and reported. (4) Probe: an `approved` Gate 3 or Gate 6 needs a Phase Evidence row whose procedure starts with `probe:`, or a waiver entry in the Deviation Log (I2: the check reads only that the line exists, not what it proves). (5) Deviation Log: every row has four fields and unique IDs. **Not checked, with reason:** who set a gate (a Markdown file does not show its author; Quality keeps this check by reading the commit history) and the User's confirmation of expected divergences (the Contract has no field for it to read; the check would invent a format). Both examples in the Goal are therefore not in the five; the Goal says "examples". The check never edits and never sets a gate. The two unchecked points are named in the Contract text as the limit of `check` (`SYSP_REQ_MIGRATION_CONTRACT`). Details the proposal left open and I fixed in the specification: the table rows are found by `Gate N` and `Phase N`; the last evidence row of a phase decides; Gate 3 needs one and Gate 6 two rows starting with `probe:`, or a `rule 5 waiver` Deviation Log row; exit 2 for an unreadable file or a missing section. |
| OPEN 3, decided by the User with the Architect: syntax of the manifest lines for `target none` and `scaffold` and the format of the status output | **Decided by the User (chat 2026-12-05).** Format first: `manifest.tsv` stays two columns `source`, `target`. `mark --manifest M --none SRC...` sets `target` to `none` for each listed source; `mark --manifest M --scaffold TARGET...` and `--support TARGET...` append rows with `scaffold` or `support` in `source` and the path in `target`, after the last row. `mark` refuses, writes nothing and exits 1 for an unknown source, a duplicate row, or a target that is not a path. `status --manifest M --root DIR` prints `done N`, `missing M`, then one line `missing<TAB>TARGET` per missing target in manifest order; a row with target `none` counts as done; a scaffold or support row counts as done when its file exists; exit 0 on any report, 1 on an input error. The Deviation Log entry for `none` rows (today by hand) stays, because the reason for each `none` row is a human decision. |
| OPEN 4, decided by the User with the Architect: how the tools appear in the Contract, a duty before gate requests or a recommended help | **Decided by the User (chat 2026-12-05).** `status` and `mark` are a duty: `mark` replaces the hand edit of phase 2 step 6, `status` is the queue of phase 4 (standing rule 2) and its count goes in the Gate 5 request. Reason: both replace a manual step that went wrong in trials, and the Contract already has the recorded hand computation as the fallback when the skill is unavailable. `check` is a duty of the Project Manager before each gate request; the result (`no violation` or the lines) goes in the request message, and a failing check stops the request. Reason: it is cheap, and only a duty catches the early error; a recommended help was skipped in the trials whenever the work was tight. Cost: one command per gate. `check` is advice about errors; the gate stays the User's row. Specified in `SYSP_REQ_MIGRATION_CONTRACT` and `SYSP_VC_MIGRATION_CONTRACT_9`. |
| OPEN 5 (decided by the User, chat 2026-12-05): form of I2 | Rule 5 stays with the earlier decision: Contract text plus a probe command, no enforcement technique. The validator may check at most that the probe line is in the Evidence Manifest. |
| OPEN 6, decided by the User; the Architect proposes the threshold: when a fix wave counts as "large" for I1 (for example a number of rows, or any change of rule 5) | **Decided by the User (chat 2026-12-05).** A fix wave is large when it fixes 10 or more findings, or when it changes any standing rule, any gate row or any format block, whatever the count. Then a fresh actor makes a confirmation run (I1). Reason: in earlier runs the waves of 11 to 28 findings each brought new gaps, and a one-line change of a rule or a format did too, because a reader that has only the Contract meets the change without its context. A count alone misses the second case; a rule alone misses the first. The wave is counted per run: findings fixed before the next run starts. **Where the rule lives (decision of the Architect; the User asked the Architect to check whether adopters need the rule and to name a better place with a reason, and accepted the result in chat on 2026-12-05):** I1 applies to the development of the Contract, not to migrations; fix waves in phases 5 and 6 are covered by the existing rules. Reason: an adopter does not edit the example text as a routine, so a section in `migration.md` would be extra reading for every user for a rule that only Syspilot's own Changes use, and both copies must stay identical, so it cannot be Syspilot-only there. Better place: the requirement `SYSP_REQ_MIGRATION_CONTRACT` and `SYSP_VC_MIGRATION_CONTRACT_11`, read by Quality at every Change that edits the text; the Change Contract's Findings table carries the per-run numbers. The User reviews the threshold after the first uses. |
| Apache header: not needed, decided by the Architect | No code of the Code Migration Kit is taken over; only the idea of `queue_runner` (status from disk), and an idea is not covered by the licence. The new code is written fresh and is MIT like the rest of Syspilot. The existing `NOTICE` text stays true (the skill still contains adapted code). If the Developer takes any kit code, the Developer stops and asks, and `NOTICE` and the file header change then. |
| Request mode of `check` (review of PR #8, point 1) | `check --contract FILE --request-gate N` runs the five checks and also treats gate N as if it were `approved` now: Gate N must be `pending`, and the gate order, evidence and probe rules apply to it, including the evidence of the phase before it. Violations carry the line of the Gate N row. Exit 0 request may go on, 1 it stops, 2 cannot judge (unreadable file, a missing section, N outside 0 to 7, no Gate N row). A missing Gate or Phase row in plain mode is a `STATUS` violation. Mandatory negative test in `SYSP_VC_MIGRATION_CHECK_1`: Gate 3 `pending`, Phase 2 `complete`, no probe row for Gate 3, exit 1 with `PROBE`. Reason for exit 2 and not 1 on a missing Gate N row: nothing can be requested then, which is an input error, not a violation of the Contract. |
| Rule 5 probe counting rule, confirmed by the User in chat on 2026-12-05 | Each probe row is bound to its gate: the procedure starts with `probe: gate 3`, `probe: gate 4` or `probe: gate 6`. The first proof belongs to Gate 3, or to Gate 4 when Gate 3 is `not applicable`; the second to Gate 6. Time is the position in the table: the first-proof row stands before any row of a later phase, the Gate 6 row after every row of Phases 0 to 5 and before any row of Phase 6, so the first proof cannot stand for the second. The last row for a gate decides: `passed` is enough; `failed` is a violation; `not verified` or `unsupported` is enough only with `rule 5 waiver gate N` for that gate in the Deviation Log; a waiver never replaces the row. No build step: the second proof stays, only the compiler lift and return fall away, and `limits` must say so; `check` requires all five fields of a probe row, so an empty `limits` is a violation, and it does not read the reason. A probe after a `failed` row names the failed row's commit in `limits`. A probe row never decides the result of a phase (the last non-probe row does). User changes to my proposal: the no-build statement in `limits`, and the retry reference. I chose the commit field as the reference because a line number moves when rows are added. |
| `status` and `mark` details (review points 3 to 6) | Duplicate in `mark`: any manifest row or earlier row of the same call with the same target, whatever its `source` value (this includes the same row twice). `scaffold` and `support` are reserved `source` values. A target is a relative path with `/`; empty, absolute or `..` paths are errors for both commands. Under `--root` a target counts only as a regular file, not a directory. `status` reads existence only: Gate 5 never rests on its exit 0 or on `done` alone; the request shows `missing 0`, the phase 4 review evidence, and a Deviation Log reason for each `none` row. Reason: an empty file on disk is `done`. |
| Small-migration profile boundary | Small is 19 units or fewer; 20 is not small. A unit row with target `none` counts as a unit (it is a source unit); scaffold and support rows do not. The end is decided at the first gate after phase 2 that is not `not applicable`: Gate 3, or Gate 4 for a redesign. Reason: the manifest exists after phase 2 and is the figure that counts from then on. |
| I1 limit | A confirmation run required by I1 does not count against the five runs of the Change; at most two such runs; the record names the revision checked. Stated in `SYSP_REQ_MIGRATION_CONTRACT` and `SYSP_VC_MIGRATION_CONTRACT_11`. Reason for the cap of two: a third would show a rule that does not settle, which the User decides, not another run. |
| Small-migration profile (I4), checked by the Architect at the request of the Project Manager | The cost for very small migrations is limited by one section that collects the existing omissions (reviewer samples, re-round, burndown, error queue, sequential reviewers) under one threshold of fewer than 20 units, chosen by the User at Gate 1 and ended at Gate 3 when the manifest holds 20 or more. The three commands stay in full: each one is a command, cheaper than the hand work it replaces, so the profile gains nothing by dropping them. It relaxes no gate, no standing rule, no probe and no judge validation, because those carry the safety of the migration, not its size. Specified in `SYSP_VC_MIGRATION_CONTRACT_10`. Open for the Developer: which of the single clauses in the text name a small size, so that they refer to the section; the clauses found are in phases 1, 3 and 5 and in standing rule 4. |
| Decided by the User (chat 2026-12-05): what the actor-chain run and the confirmation run receive | Only `migration.md` and the read-only files (skills `syspilot.migration-map` and `syspilot.migration-check`, `NOTICE`, `LICENSES/Apache-2.0.txt`); no repository. The second skill was added by the User's decision of OPEN 1 (row above), so that the runs can execute `check`. |
| Decided by the User (chat 2026-12-05): limit of runs and blocking | At most five runs; a finding is blocking only when it blocks a phase or contradicts the Contract |
| Check for "no trial file in tree and history" | The Tester records `git status --short --ignored` before the first run. Before closure: no new path against the baseline, and `git diff --name-only development...HEAD` lists only paths named in Affected Artifacts or this Contract |

## Infrastructure Impact

**Status:** pending

| Infrastructure artifact | Impact | Required action and evidence |
|---|---|---|
| Workflow, CI and packaging that run or ship the skills | to be decided | Confirmed by its owner or `not applicable` with a reason |
| Workspace outside the repository for the two runs | needed | Arranged by the Admin |

## User-Facing Documentation

**Status:** pending

### Documentation Plan And Ownership

| Documentation surface | `doc` Need | Requirements included | Status |
|---|---|---|---|
| to be decided by the Technical Writer | to be decided | to be decided | pending |

### Consultations And Factual Reviews

| Documentation surface | Consulted artifact owner | Review question | Evidence and disposition |
|---|---|---|---|
| to be decided | to be decided | Is this accurate and understandable for the intended user? | pending |

### Changed Documentation And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| to be decided | to be decided | pending |

## Implementation And Unit Verification

**Status:** complete

### Decisions And Evidence

| Decision | Chosen approach | Relevant alternatives | Rationale and evidence |
|---|---|---|---|
| `check` output line | `LINE: CODE: text`; for a gate or phase problem the line of that row, for a bad last evidence result the line of that evidence row; the spec left the line open | Reporting the section line was rejected: the reader would not find the row |
| Table reading | Rows of the three sections are found by heading text; the first table row after a heading is the header; rows whose first cell starts with `{` (template placeholders) are skipped | Parsing the whole file was rejected: the spec limits `check` to the three sections |
| Probe count | Probe rows are counted over all Phase Evidence rows, one for Gate 3 and two for Gate 6, as specified | Counting per phase was rejected: the spec says rows, not phase |
| Small-migration profile text | One section `Small-Migration Profile`; the single clauses of rule 4, phase 3, 4 and 5 refer to it; the clauses that only say fewer files than a sample needs stay as they are because they are no threshold | Removing them was rejected: they keep a small codebase workable without the profile |

### Changed Artifacts And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| Skill `syspilot.migration-check` (`SKILL.md`, `scripts/migration_check.py`) | New: `check --contract FILE`, five checks, exit 0, 1, 2 | `tests/test_migration_check.py`: 9 tests, valid instance, each check broken alone, exit 2, file unchanged |
| Skill `syspilot.migration-map` (`SKILL.md`, `scripts/migration_map.py`) | New `status` and `mark` | `tests/test_migration_map.py`: 10 tests in total, 4 new |
| Both copies of `migration.md` | Duties of the three commands, limit of `check`, `probe:` start of the proof row, both skills in the prerequisite, section Small-Migration Profile, migration fact row, Gate 1 row | `cmp` identical; 167 tests of the migration modules OK; strict docs build clean; full suite has the same 10 failures and 2 errors with and without this change (contract statistics and ontology example tests) |

## Acceptance Testing

**Status:** pending

| Scenario | Traces to | Result | Evidence |
|---|---|---|---|
| Validator on a valid and on a broken instance | Observable outcome 1 | pending | pending |
| Status command and manifest lines | Observable outcome 2 | pending | pending |
| Contract names the commands and the four improvements | Observable outcome 3 | pending | pending |
| Confirmation run and actor-chain run | Observable outcome 4 | pending | pending |
| Copies identical, tests pass, no trial file | Observable outcome 5 | pending | pending |

### Findings

| Run | Phase | Gap | Blocking | Fix |
|---|---|---|---|---|
| pending | pending | pending | pending | pending |

## Quality Review

**Status:** pending

**Current judgment:** pending

### Applied Review Methods

| Method | Selected scope | Evidence | Findings | Limits |
|---|---|---|---|---|
| pending | pending | pending | pending | pending |

Verification is fully automated. Quality reviews the commands and results that the Developer and the Tester recorded, and executes a check itself only when a recorded result cannot support its judgment, recording the reason in the table above. A Markdown process artifact whose content has no automated check is verified by Quality's review, and the table above records that review and its limits.

Quality communicates its `proceed` judgment and supporting evidence directly to the Project Manager before the Project Manager presents the verified outcome for validation. Another actor's forwarded claim does not establish Quality's decision.

### Open Quality Issues

| Artifact | Current issue | Required outcome |
|---|---|---|
| None | None | None |

## User Validation And Approval

**Recorded by:** Project Manager<br>
**Status:** pending

Quality's `proceed` judgment verifies that the change is ready for validation; it does not validate user value. The Project Manager presents the observable outcome after receiving Quality's direct judgment and evidence. The User communicates the validation decision directly to the Project Manager, who records it. Another actor's forwarded claim does not establish the User's decision. If the User requests changes, the Project Manager transfers responsibility to an included artifact owner that can produce the required outcome.

**Decision and evidence:** pending

## Closure

**Status:** pending

- [ ] Every included artifact or gate has terminal status and completion evidence.
- [ ] Intent and outcome are `approved`.
- [ ] Quality has recorded a `proceed` judgment.
- [ ] Open Quality Issues contains `None`.
- [ ] User validation is `accepted`.
- [ ] The feature branch is squash-integrated into `development`.
- [ ] Current blocker is `none`.
- [ ] The observable outcome is demonstrated.
- [ ] The Project Manager ran the `syspilot.contract-statistics` skill after validation and the record exists in `.syspilot/stats/`.

**Final outcome:** pending
