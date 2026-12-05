# Change Contract: migration-trial-rust

**Status:** approved<br>
**Process owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none<br>
**Created:** 2026-12-05<br>
- **Operation Mode**: user-guided

## Handover log

Owned by: Project Manager

The handing-over actor appends one line as the last act before handing over, in the same commit that changes `Current responsibility`, taking `Date` as `YYYY-MM-DD` and `Time` as `HH:MM` in 24-hour local time from the system clock at that moment. The note states what the owner did and the facts that change the next owner's situation; evidence stays in the owner's section and remaining work in the open rows. The handover goes to the next actor that follows from the logical flow of the Change. The log explains transitions; the header stays authoritative.

| Date | Time | From | To | Note |
|--|--|--|--|--|
| 2026-12-05 | 10:41 | Project Manager | Architect | Contract released by the User; the User installs Rust himself before the first run. Branch is on origin/development. |
| 2026-12-05 | 10:42 | Architect | Admin | Trial design recorded: source features, checkpoints, runs and triage. Open: Admin records Rust and the trial workspace; the User decides what a run actor receives besides migration.md (row in Decisions And Evidence). |
| 2026-12-05 | 10:42 | Admin | Tester | Rust is installed on the User's machine (1.100.1) and a trial folder outside the work tree exists. Open: the User's decision on what a run actor receives besides `migration.md`; no run starts before it. |
| 2026-12-05 | 12:00 | Tester | Architect | Run 1 done: all phases and gates reached, judge 279 of 282; 8 BLOCKING and 8 editorial finding groups, all six checkpoints loaded and each showed a gap (Acceptance Testing). Open: triage, Developer fixes in both copies, run 2. |
| 2026-12-05 | 11:50 | Architect | Developer | Run 1 triaged: all accepted, eight blocking settled in Decisions And Evidence; spec updated for the rule 5 refinement. Open: Developer fixes both copies, then run 2. |
| 2026-12-05 | 12:10 | Developer | Tester | All 16 groups of run 1 are fixed in both copies (identical), incl. the rule 5 refinement and the eight settlements; tests and strict build pass. Open: run 2 by a fresh actor; my row stays `active` until the last run. |
| 2026-12-05 | 13:00 | Tester | Architect | Run 2 (fresh actor, fixed Contract) reached all phases and gates, judge 189 of 191 plus 2 expected divergences; no BLOCKING gap, 39 editorial gaps in 19 rows (Trial findings). Open: triage; editorial rows are fixed in one pass and not retested. Rule 5 name-only block and the sample wording are the near-blocking cases. |
| 2026-12-05 | 13:15 | Architect | Developer | Run 2 triaged: no blocking gap, all 19 rows accepted; eight settlements in Decisions And Evidence. Open: Developer fixes both copies in one pass; then Tester decides whether run 3 is needed with the Project Manager. |
| 2026-12-05 | 13:40 | Developer | Tester | All 19 rows of run 2 are fixed in both copies (identical), with the eight settlements; tests and strict build pass. Open: Tester decides with the Project Manager whether run 3 is needed; my row stays `active`. |
| 2026-12-05 | 14:00 | Tester | Architect | Run 2 had no blocking gap, so the first outcome is met and no run 3 is needed by the Contract rule. Copies identical, tests pass, new test for the statistics checklist item. One path in the branch diff is not named in Affected Artifacts: `req_contract_statistics.rst`. Open: name it there; then Quality. |
| 2026-12-05 | 13:19 | Architect | Tester | Both spec files named in Affected Artifacts; the path check can close. Open: Tester closes the no-trial-file row, then Quality. |
| 2026-12-05 | 14:30 | Tester | Quality | Path check re-run after the Architect named both requirement files: it passes. Acceptance row complete; run 2 had no blocking gap, no run 3. Open: Quality review. |
| 2026-12-05 | 15:00 | Quality | Architect | Review of d3221af done: four open issues (Open Quality Issues). Open: Architect decides issue 3; then Tester (1), Developer (2), Technical Writer (2), Admin (4) each fix their own item; then Quality. |
| 2026-12-05 | 13:20 | Architect | Tester | Quality issue 3 fixed: requirement and VC 8 now state the by-effect block with a named bypass and the compiler lift and return. Open: issues 1, 2 and 4 with their owners, then Quality. |
| 2026-12-05 | 15:00 | Tester | Developer | Issue 1 fixed: one `Trial findings` table, five columns in every row. Added a test for the by-effect block and the lift and return in the second proof (VC 8 now states them); tests pass. Open: issue 2 (you, then Technical Writer) and issue 4 (Admin), then Quality. |
| 2026-12-05 | 13:30 | Developer | Technical Writer | Quality issue 2 done: Implementation row and section are `complete` (run 2 was the last run; fixes in 02ba24c). Open: documentation row (Technical Writer), Admin issue 4, then Quality. |
| 2026-12-05 | 13:40 | Technical Writer | Admin | Documentation row is not applicable: no guide names the Contract's procedures; no file changed. Open: Admin issue 4, then Quality. |
| 2026-12-05 | 13:21 | Admin | Quality | Issue 4 fixed: the access row states the User's decision as settled. Open: your review of all four fixes. |
| 2026-12-05 | 15:40 | Quality | Project Manager | Re-review of 8cfc6ff done: `proceed`, no open quality issue. Open: User validation (the User also confirms the rule 5 refinements, see Decisions And Evidence), closure. |

## Intent And Outcome

**Status:** approved<br>
**Approval evidence:** The User stated the request in chat on 2026-12-05: a second, larger and more realistic trial of the Migration Contract, with the constraints, the run limit and the checkpoints listed below.

### Goal

The Migration Contract is tested a second time by a larger migration, from Python to Rust, of about 40 files. The first trial (three files, a different language pair) did not reach three parts of the Contract: the sample of 20 files for the reviewers, the gap inventory for ownership and lifetimes, and package cycles. This trial loads the Contract at exactly those places, and every error or weakness it shows in the procedure is fixed in the Contract.

### Value

The User wants to migrate real code with Syspilot. A real codebase has a class hierarchy, exceptions, cycles between packages and its own test suite. A Contract that passed a three-file trial can still fail there, and the failures are found cheaper in a trial than in a real migration.

### Scope

The trial subject is a command-line program written in Python, about 40 files: a template engine with a class hierarchy, exceptions, package cycles and its own test suite. It is called from outside as a command-line program, so the judge works through stdin, stdout and exit code. A separate actor in a fresh context, who does not know the Contract, writes the source.

Checkpoints the trial must load, named by the User:

- the 20-file sample of the reviewers (half random, half targeted);
- group cycles;
- the gap inventory with ownership and lifetimes;
- the probe of the rule 5 blocks before Gate 3 and before phase 6;
- phase 5 with a real compiler;
- an inherited test suite at the end of phase 6.

Rules, as in the first trial:

- The trial, its code, its folder and its logs live outside the repository, are never committed, and are never named in any repository file or commit message.
- The Contract records only the findings, in general terms: what was unclear or missing and the fix. Both copies of `migration.md` (`docs/Example Contracts/` and `docs/Syspilot Development Contracts/`) stay identical.
- Every run is made by an actor in a fresh context that receives only `migration.md`, without the repository and without Change documents.
- At most five runs. If run 5 still shows a blocking gap, work stops and the Project Manager asks the User.
- A finding is blocking when it blocks a phase or contradicts the Contract. Purely editorial findings are noted and not retested.

Not in scope: enforcement technique, a kit pin, model or provider configuration.

Prerequisite: Rust is not installed on the User's machine. The Admin settles who installs it and records that in this Contract.

### Observable Outcome

- The Findings table lists every gap found by the runs with its fix, and a final run shows no blocking gap, or the limit of five runs was reached and the User decided how to proceed.
- All six checkpoints were loaded by at least one run, and the Contract records for each whether the run showed a gap.
- Both copies of `migration.md` are identical, and the tests pass.
- The check for "no trial file" passes: before the first run the Tester records a baseline of the work tree; before closure the work tree and the branch history differ from it only by the files named in Affected Artifacts and this Contract.

## Artifacts, Ownership And Process Gates

**Applicability:** Each artifact owner decides and updates its own row.<br>
**Scope change:** When the approved intent widens after a row reached a terminal status, `Intent and outcome` returns to `draft` until it is approved again, and each owner whose terminal row the wider intent may affect reassesses it: the owner sets the row back to `pending` or records in the row why its evidence still holds.<br>
**Ownership:** The `Owner` column of this table is the only statement of artifact and gate ownership in the Contract; section headings name no artifact owner.<br>
**Status:** pending

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Intent and outcome | yes | Project Manager | Goal, value, scope, and observable outcome are explicit and approved | approved |
| Contract release | yes | User | User authorization to start the Change; no other actor may set this gate; released by the User in chat on 2026-12-05 | approved |
| Version control | yes | Project Manager | Branch `feature/migration-trial-rust` from `origin/development`; squash-integrated into `development` at closure | active |
| Infrastructure impact | yes | Admin | Who installs Rust, on which machine and at which version, is settled and recorded; the trial workspace outside the repository and the access of the fresh-context actors are arranged; other workflow, CI and packaging artifacts are confirmed by their owner or `not applicable` with a reason | complete |
| Product specification and architecture decisions | yes | Architect | Trial design (source features, checkpoints, how a fresh-context actor writes the source and how runs are triaged) and impact on the Contract text recorded; Affected Artifacts dispositioned | complete |
| User-facing documentation | not applicable: no guide or `doc` Need names the Contract's procedures | Technical Writer | Documentation that names the Contract's procedures is current if a fix changes it; strict build passes | not applicable |
| Implementation and unit verification | yes | Developer | Both copies of `migration.md` identical with each fix; commands and results recorded | complete |
| Acceptance test design and results | yes | Tester | Runs by fresh-context actors with only `migration.md`, each with its gaps and the checkpoints it loaded, recorded here in general terms; baseline and final check for "no trial file" recorded; acceptance tests updated where a fix changes checked text | complete |
| Quality review | yes | Quality | Quality reviewed the recorded commands and results and the final run; judgment `proceed`; no open quality issue | complete |
| User validation and approval | yes | User | Observable outcome accepted or changes requested; accepted by the User in chat on 2026-12-05 | complete |
| Closure decision | yes | Project Manager | Final outcome, validation disposition and integration state recorded | complete |

## Architecture And Specification

**Status:** complete

### Affected Artifacts

Impact query: `get_need_links.py SYSP_REQ_MIGRATION_CONTRACT --direction both --depth 2` (same requirement as in the earlier trial Change, links unchanged). Only the Contract text and the checks on it change. `SYSP_REQ_MIGRATION_CONTRACT` and its VCs change only if a fix alters what the Contract promises; the Architect then updates them in the same Change.

| Artifact | Change | Rationale |
|---|---|---|
| `docs/Example Contracts/migration.md` and `docs/Syspilot Development Contracts/migration.md` | modified | Fixes the runs require |
| `tests/test_acceptance_migration_contract.py` | modified where a fix changes checked text | Keeps the checks current |
| `docs/syspilot/requirements/req_migration_contract.rst` | modified | Rule 5 refinement (build owner, batch-end commit, failed probe) in `SYSP_REQ_MIGRATION_CONTRACT` |
| `docs/syspilot/requirements/req_contract_statistics.rst` | modified | `SYSP_VC_CONTRACT_STATISTICS_CLOSURE_1` names the Migration example, because its closure has the statistics checkout item |

### Decisions And Evidence

| Decision or check | Evidence |
|---|---|
| Trial material stays outside the repository and is not named in it | User request of 2026-12-05 |
| Check for "no trial file in tree and history" | Before the first run the Tester records `git status --short --ignored` as a baseline. Before closure: the same command shows no new path against the baseline, and `git diff --name-only development...HEAD` lists only paths named in Affected Artifacts or this Contract. The trial runs in a folder outside the work tree. |
| Limit of runs | At most five. After run 5 with a blocking gap, the Project Manager asks the User. |
| Trial design: source | A command-line program of about 40 files, written by an actor in a fresh context that sees only the feature list below, never the Contract, in the trial folder outside the repository. Features: a class hierarchy of at least three levels with an abstract base; custom exceptions with chaining and non-zero exit codes; at least two packages that import each other, with no file cycle between them, and one file cycle; shared mutable state, parent and child references, callbacks that hold references and iterators over borrowed data (the ownership and lifetime classes of the gap inventory); and its own test suite, part of it calling the program as a command-line program. The writer states in its report which file holds which feature, so the Tester can check the checkpoints. |
| Trial design: checkpoints | Each of the six User checkpoints is bound to a source feature that forces it: the 20-file sample needs at least 40 files, half of the sample random and half targeted at cycle and lifetime files; group cycles need the package cycle without a file cycle; the inventory needs the ownership and lifetime features; the probe needs the Admin's disposable copy; phase 5 needs a real compiler; the inherited suite needs the source tests that call the program. The Tester records per run which checkpoints it loaded and whether a gap showed, in the Findings table. |
| Trial design: runs and triage | At most five runs, each by an actor in a fresh context. After each run the Tester records findings with the Blocking column; the Architect triages: a blocking finding is fixed, an editorial one is fixed in the same pass but not retested. A finding that returns is fixed in the Contract text itself, not by a pointer, because the earlier trial showed that a pointer leaves a reader with only the Contract without the answer. |
| Decided by the User: what the run actor receives besides `migration.md` | User decision in chat on 2026-12-05: `migration.md` plus exactly three read-only copies in the run folder, the skill `syspilot.migration-map`, `NOTICE` and `LICENSES/Apache-2.0.txt`. No Change documents and no repository. Hand computation stays an allowed way out in the Contract. The Tester copies them fresh into each run folder. |
| Triage of run 1 (16 finding groups, 8 blocking): all accepted; the blocking ones settled in the rows below | Each is a point the run met when following the text. The Developer writes the editorial ones as proposed. |
| Run 1 "intentional drop": a behavior dropped on purpose is an entry in the expected-divergence list, decided by the User at the gate that releases the policy (Gate 1); phase 7 adds entries only for fixed `BUG(port)` markers | Separates a policy choice from a bug fix; keeps the earlier phase 7 rule. |
| Run 1 "sample of 20 impossible below 20 files; categories": the sample is min(20, n) files; the adversarial categories are written for the target language and named by the Architect in phase 2 | The categories are language-bound; the size must not exceed the codebase. |
| Run 1 "group-cycle check assumes the compiler enforces the partition": the Architect chooses the group level; where the target allows cyclic modules the cycles are recorded in `group-cycles.txt` as information and the choice is logged | The check finds what a strict target would reject; where nothing is rejected the report is still a fact the rulebook needs. |
| Run 1 "support modules": `support` is a row type in the inventory and the manifest | Shims have no source unit and no rule, yet need a place. |
| Run 1 "rule 5 versus rebuild per fix and commit per phase": the build owner may rebuild in phase 6 fix loops and commits at the end of a batch are outside the loop; history rewriting, branch and worktree changes stay blocked | A fix loop is graded by a build; a commit at batch end is not mutation inside the loop. This refines the migration-enforcement decision; the User confirms it at validation. |
| Run 1 "probe shows nothing is refused": the manifest result is `failed`, the phase does not start, and the Admin installs the block and probes again, or the User chooses a waiver | A missing block must stop the phase, not pass silently. |
| Run 1 "clean first build skips the recount": the open-marker recount is required at the end of phase 5 even on a clean build | The trailer counts must not stay hand-set. |
| Run 1 "mixed inherited suite": the part portable as written must pass in the target; the part bound to internals is replaced by judge scenarios and listed with the reason; done rests on the judge plus the portable part | The Contract knew only the two pure cases. |
| Triage of run 2 (19 rows, 39 editorial gaps): no blocking gap; all accepted and fixed in one pass, not retested | Agreed with the Tester: no row blocks a phase or contradicts the Contract. Two rows came near: the name-only block and the sample wording, both fixed below. |
| Run 2 "name-only block": a block counts only if it refuses the class by its effect; the proof row names the bypass tried (an absolute path or an alias) and its refusal | The rule forbids routing around a block, so a block that a path walks around is no block. |
| Run 2 "second proof repeats the first": the second proof also shows that the compiler block lifts for the build owner in phase 5 and returns after it | Only that shows something the first proof did not; extends the enforcement decision, to be confirmed by the User at validation with the run 1 refinement. |
| Run 2 "intentional drops released before the judge exists": the list may be amended at Gate 2 with the same User confirmation | Later finds need a gate; Gate 2 is the first after the judge exists. |
| Run 2 "sample wording below 40 files": the size is min(20, floor(n/2)) | Half random and half targeted, disjoint, needs n/2 per half at most. |
| Run 2 "one agent cannot be independent; volume of mechanical rows": the single-agent substitute applies; a reviewed rule table plus override rows may replace per-row classification for mechanical categories | Keeps the independence invariant at a cost a small run can pay. |
| Run 2 "burndown and error queue cost more than the work": both may be omitted below 20 units or 20 error rows | Same scale as the first-20-rows check. |
| Run 2 "statistics skill at closure": the Migration Contract closure has the same checkout item as the Change Contract; the VC of the statistics closure names the Migration example | The Contract statistics skill records usage for any Contract; the requirement already covers examples that carry a checklist. |
| Open, for the Admin: who installs Rust | Decided by the User on 2026-12-05: the User installs Rust before the first run (`brew install rust`). The Admin records that this is settled. |

## Infrastructure Impact

**Status:** complete

Checked against the infrastructure itself. The trial changes only the text of the Contract and its checks; the location of the trial folder is not recorded here, because the Contract rules say no repository file names it. The Admin gives the location to the Tester in a message.

| Infrastructure artifact | Impact | Required action and evidence |
|---|---|---|
| Rust toolchain | Settled, no install needed | The User decided to install Rust himself; it is already installed on the User's machine (macOS, arm64): `rustc 1.100.1` and `cargo 1.100.1` from Homebrew, found at `/opt/homebrew/bin`. A scratch `cargo new` and `cargo build` in the trial folder ran and printed its output, exit 0; the scratch project was removed. The runs use this version; if it changes between runs, the Tester records the new version in the run. |
| Trial workspace | Arranged | A folder outside the work tree exists and is empty; `git status --short` in the repository shows no new path. Fresh-context actors and the source writer work only there. |
| Access of fresh-context actors | Settled by the User's decision in Decisions And Evidence | The User decided on 2026-12-05 (Decisions And Evidence): `migration.md` plus exactly three read-only copies, the skill `syspilot.migration-map`, `NOTICE` and `LICENSES/Apache-2.0.txt`; no Change documents, no repository. The trial folder holds read-only master copies of exactly these files, and the Tester copies them fresh into each run folder, so each run is a clean copy. |
| Probe of the rule 5 blocks | Prepared | The Admin makes the proof in a disposable copy inside the trial folder, before the Gate 3 request and before the first phase 6 fix loop of each run; the Tester asks for it. |
| `.github/workflows/release.yml`, `scripts/check_release_*.py`, `docs/Syspilot Contracts/setup.md`, skills, packaging | Not applicable | No file of them is edited; the Change edits both copies of `migration.md` and one test. The Contract file name and its Setup row are unchanged since the migration-contract Change. |

## User-Facing Documentation

**Status:** not applicable

### Documentation Plan And Ownership

| Documentation surface | `doc` Need | Requirements included | Status |
|---|---|---|---|

### Consultations And Factual Reviews

| Documentation surface | Consulted artifact owner | Review question | Evidence and disposition |
|---|---|---|---|

### Changed Documentation And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| none | The fixes change procedures inside both copies of `migration.md` only. The guides (methodology, customization, upgrade) describe the example at the level of phases, gates, roles and dependencies, which the fixes leave as they are (checked against the example's opening and Process Definition). `grep -ni "rule 5\|standing rule\|proof by probe"` over `docs/*.md` and the `doc` Needs finds nothing | no file changed, so no build is needed |

## Implementation And Unit Verification

**Status:** complete

### Decisions And Evidence

| Decision | Chosen approach | Relevant alternatives | Rationale and evidence |
|---|---|---|---|

### Changed Artifacts And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| Both copies of `migration.md` (run 1 fixes) | 8 blocking and 8 editorial groups as triaged: intentional drops (`divergences.tsv`, Gate 1), min(20, n) sample with language categories, group level chosen with cyclic-module case, `support` rows, rule 5 refinement (build owner rebuild, batch-end commit), failed probe record, recount on a clean build, mixed inherited suite, reference version, `hidden` class, Gate 7 request, single-agent pointer, scenario format, `from pkg import name` edge, inventory re-run, rulebook examples, insertion convention, cost unit, gate numbering. | 152 tests OK, strict docs build clean, copies identical |
| Both copies of `migration.md` (run 2 fixes) | 19 editorial rows as triaged: block by effect with bypass named, second proof shows the compiler lift and return, Gate 2 amendment of intentional drops, scenario `args`/`stdin` and `channel` divergence column, min(20, floor(n/2)) sample, `--out` meaning, inventory key with category and `rule`/`target_path` columns, scenario request path, single-agent rule table, Infrastructure Arrangements template section, Shared surface rule, omission thresholds, closure statistics item | 152 acceptance and skill tests OK; strict docs build clean; copies identical (`cmp`) |

## Acceptance Testing

**Status:** complete

Baseline: `git status --short --ignored` recorded on 2026-12-05 before the first run (16 lines, saved outside the work tree). Source: written by a separate fresh-context actor from the feature list only; 45 files, all five required feature groups present (class hierarchy, chained exceptions with exit codes, package cycle without file cycle plus one file cycle, shared state with parent references, callbacks and iterators, own test suite with command-line tests), 80 tests green. The Tester checked the cycle claims against the imports. Run actors receive `migration.md` plus the three read-only prerequisite copies (User decision).

| Scenario | Traces to | Result | Evidence |
|---|---|---|---|
| Runs through all phases and gates, at most five | Observable outcome 1 | passed | run 1: 8 blocking gaps, fixed; run 2 (last): no blocking gap, 19 editorial finding rows, fixed in one pass and not retested by the Contract rule; no run 3 needed; see Trial findings |
| The six checkpoints are loaded | Observable outcome 2 | passed | table Checkpoints: all six loaded by run 1 and run 2, each showed a gap |
| Both copies identical, tests pass | Observable outcome 3 | passed | `cmp` of both copies: identical at 02ba24c; `.venv/bin/python -m unittest tests.test_acceptance_migration_contract tests.test_migration_map tests.test_acceptance_setup_examples`: 84 tests OK before my new test, 85 after; full suite shows only the 12 known failures |
| No trial file in the work tree or the history | Observable outcome 4 | passed | `git status --short --ignored` against the baseline: no new path; no trial path in any commit; `git diff --name-only development...HEAD` lists only the two copies of `migration.md`, this Contract, the two requirement files named in Affected Artifacts and the test file |

### Trial findings

Each row is a gap found by a run and its fix. Findings are in general terms only. Run 2: all phases and gates reached, judge 189 of 191 plus 2 expected divergences, 14 of 14 mutants caught, original suite 80 of 80 on the old code, 39 gaps in 19 rows below, none blocking (the run actor named three that could be read as blocking; the Tester agrees none blocks a phase, and the rule 5 and sample wording rows are the near cases). Run 1: source of 45 files, all phases and gates reached, judge 279 of 282 with 3 listed divergences, original suite 80 of 80 on the old code, first build clean, Migration Facts filled.

| Run | Phase | Finding | Blocking | Fix |
|---|---|---|---|---|
| 1 | 1, 7 | Behaviour the port drops on purpose (not a bug fix) has no home: expected divergences are allowed in phase 1 but in phase 7 only for fixed bug markers | BLOCKING | Define an intentional-drop entry with User approval at the gate that releases the policy |
| 1 | 2 | A sample of 20 files is impossible below 20 files, and the adversarial categories do not fit every language | BLOCKING | State the size as min(20, n); make the categories language-parametrised |
| 1 | 2 | The group-cycle check assumes the target compiler enforces the partition; a target whose modules may be cyclic does not | BLOCKING | Say that the Architect chooses the group level and what to do when the target allows cycles |
| 1 | 2 | Support or shim modules (standard library replacements, I/O helpers) have no row type in inventory or manifest | BLOCKING | Add a row type |
| 1 | Rule 5 | The compiler block in fix loops conflicts with a rebuild per fix; the version control block conflicts with a commit per phase | BLOCKING | Name the build owner as the exception and say when a commit counts as inside a loop |
| 1 | Rule 5 | No record is defined when the probe shows nothing is refused and no waiver is intended | BLOCKING | Define the record and the next step |
| 1 | 5 | A clean first build skips the steps that recount open markers, so the trailer counts stay hand-set | BLOCKING | Require the recount at the end of phase 4 or 5 even on a clean build |
| 1 | 6 | The inherited suite is mixed (part portable, part bound to internals); the Contract knows only the two pure cases | BLOCKING | Handle the mixed case; state that the done condition rests on the judge plus the portable part |
| 1 | 6 | The reference language version is not fixed | EDITORIAL | Record it in the facts |
| 1 | 6, 7 | A hidden divergence found in the old code has no class | EDITORIAL | Add the class |
| 1 | 7 | When Gate 7 must be set is unclear | EDITORIAL | State it |
| 1 | 4 to 7 | Per-unit roles cannot be separated by one agent | EDITORIAL | Single-agent mode (seen before) |
| 1 | 2, 3 | Inventory not re-run after amendments; `from pkg import name` edge to the package init | EDITORIAL | Say so in both places |
| 1 | 1 | Scenario format unspecified | EDITORIAL | Name a minimal format |
| 1 | 4 | Rulebook has no guidance on view values, failure channel, borrow-splitting; recurring character-class markers point at the rulebook | EDITORIAL | Add examples; name a generated-table approach |
| 1 | Evidence | No insertion convention; a row cannot hold its own commit; per-gate commit order heavy; Gate 3/4 numbering in phase 2/3 prose confusing; cost units undefined; `no test runs` versus a baseline import | EDITORIAL | Clarify each |
| 2 | Init | Nothing says who makes the project a version-control repository when it is not one; Intent approval is not part of the User's initial confirmations | EDITORIAL | State both |
| 2 | Init, Admin | The template has no place for the Admin row content (tools, build transport, how rule 5 is enforced, added classes) | EDITORIAL | Add a template section |
| 2 | Gate 3, rule 5 | Unclear whether a block that refuses only by command name (bypassed by an absolute path) is a block; near blocking, because the rule forbids routing around a block (reported twice) | EDITORIAL | Define the minimum accepted block and require the known bypass in the proof row |
| 2 | Rule 5 | The second proof repeats the first and cannot find anything new; the lift of the compiler block in phase 5 and its return are not proven | EDITORIAL | Prove the lift and that the block returns |
| 2 | 1 | Intentional drops are released at Gate 1, before the judge exists; later finds have no gate | EDITORIAL | Allow a list amendment at Gate 2 with the same User confirmation |
| 2 | 1 | Scenario `args` and `stdin` format unspecified; a divergence excuses the whole scenario, no granularity (stdout, stderr, exit) | EDITORIAL | Name a format and divergence columns |
| 2 | 2 | The 20-file sample wording (`min(20, n)`, disjoint) reads as a violation below 40 files; the clause that resolves it is present (reported as possibly blocking by the run actor) | EDITORIAL | Say `min(20, floor(n/2))` |
| 2 | 2 | Group level: no hint whether top-level files form a group; order of naming draft, map, manifest and rest of the rulebook stated in two places that differ | EDITORIAL | One sentence on grouping; state the order once |
| 2 | 2 | `--out` is a directory, the text says the skill writes a file; hand edit of generated empty-marker rows is unverifiable | EDITORIAL | Name the option exactly; allow a pattern option or a logged edit |
| 2 | 2 | Merge key drops rows when one line holds two constructs; the sweep has no feedback from audit finds; `symbol` format and target path column missing | EDITORIAL | Add category to the key; re-run the sweep with new patterns; fix the format |
| 2 | 2, 3 | Architect cannot request judge scenarios found while reading the source; no path to the Tester | EDITORIAL | Name the request path |
| 2 | 2 to 4 | One agent cannot be independent (reviewers, translator B, volume of rows) | EDITORIAL | Single-agent substitutes; allow a reviewed rule table plus override rows for mechanical categories |
| 2 | 3 | Score-based file choice misses rule classes with few rows; `amended twice` has no unit; inventory rows carry no rule id, so an amendment's reach cannot be measured | EDITORIAL | Add one targeted file per rule class; define the unit; carry the rule id |
| 2 | 3, 4 | No separation of rulebook silences from wrong rules; no template section for shared signatures across files (the only compile error came from there); batch order of scaffold files and the pilot unspecified | EDITORIAL | Add reporting list, `Shared surface` section and batching rule |
| 2 | 4, 5 | Burndown estimate and error queue cost more than the work when the numbers are small | EDITORIAL | Allow omission below a threshold |
| 2 | 6 | Granularity for replacing tests bound to internals unspecified; old runtime version not required to match between phases 1 and 6; an expected-divergence entry that became identical has no rule | EDITORIAL | State each |
| 2 | 7 | A marker that points at a rulebook silence has no closing place; fixtures a file tool cannot write have no allowed path; no rule for gate 7 timing in single-agent mode | EDITORIAL | State each |
| 2 | Gates | Phase-end handover and gate request are two or three log rows; the per-gate commit sequence is longer than a small gate's work; parallel tool calls can break one commit per step | EDITORIAL | One row for both; allow a shared commit; state ordering |
| 2 | 0 | Phase 0 forbids tests but needs counts of tests; receipt of a static count undefined | EDITORIAL | Allow a static count and name its receipt |
| 2 | Closure | The statistics skill is not mentioned for the Migration Contract closure | EDITORIAL | Say whether it is used |

### Checkpoints

| Checkpoint | Run 1 reached it | Gap shown | Run 2 reached it | Gap shown in run 2 |
|---|---|---|---|---|
| 20-file sample of the reviewers | yes | yes | yes, with 31 files each reviewer took the whole list; the half-random split was not exercised | yes |
| Group cycles | yes | yes | yes | yes |
| Gap inventory with ownership and lifetimes | yes | yes | yes, 252 rows | yes |
| Probe of the rule 5 blocks before Gate 3 and phase 6 | yes, twice; no block exists in the run environment, the waiver form was used | yes | yes, twice, name-only guard | yes |
| Phase 5 with a real compiler | yes, first build clean | yes | yes, one error then clean | yes |
| Inherited test suite at the end of phase 6 | yes, 61 of 80 bound to internals, 19 portable | yes | yes, same mix | yes |

## Quality Review

**Status:** complete

**Current judgment:** `proceed`. Re-review of 8cfc6ff: all four issues fixed (one findings table with five columns, rows terminal, requirement and VC 8 state the by-effect block and the lift proof, access row settled). Copies identical, 85 tests pass, strict docs build clean, branch diff holds only the six named paths, no trial material.

### Applied Review Methods

| Method | Selected scope | Evidence | Findings | Limits |
|---|---|---|---|---|
| Recorded evidence | Tester and Developer results | Re-run by Quality: the three test modules (`tests.test_acceptance_migration_contract tests.test_migration_map tests.test_acceptance_setup_examples`) OK; `cmp` of both copies identical; strict docs build clean; `git log --name-only origin/development..HEAD`: the two copies, this Contract, two requirement files, the test file, all named in Affected Artifacts | none | Tests check phrases, not behavior; the trial runs are outside the repository and cannot be re-run by Quality |
| Contract text, Findings tables and artifact rows read against the Observable Outcome; `syspilot.mece` and `syspilot.trace` on `SYSP_REQ_MIGRATION_CONTRACT` | Rule 5 text, Findings, Checkpoints, artifact table | Both skills: no findings, no unresolved targets. Reading found issues 1 to 4 | Issues 1 to 4, all fixed by 8cfc6ff (re-run: tests OK, copies identical, strict build clean, both skills without findings) | Semantic review only; run 2 findings were fixed in one pass and by the Contract rule not retested |

Verification is fully automated. Quality reviews the commands and results that the Developer and the Tester recorded, and executes a check itself only when a recorded result cannot support its judgment, recording the reason in the table above. A Markdown process artifact whose content has no automated check is verified by Quality's review, and the table above records that review and its limits.

Quality communicates its `proceed` judgment and supporting evidence directly to the Project Manager before the Project Manager presents the verified outcome for validation. Another actor's forwarded claim does not establish Quality's decision.

### Open Quality Issues

| Artifact | Current issue | Required outcome |
|---|---|---|
| None | None | None |

## User Validation And Approval

**Recorded by:** Project Manager<br>
**Status:** complete

Quality's `proceed` judgment verifies that the change is ready for validation; it does not validate user value. The Project Manager presents the observable outcome after receiving Quality's direct judgment and evidence. The User communicates the validation decision directly to the Project Manager, who records it. If the User requests changes, the Project Manager transfers responsibility to an included artifact owner that can produce the required outcome.

**Decision and evidence:** `accepted` by the User in chat on 2026-12-05. The User confirmed the three rule 5 refinements (build owner may rebuild in phase 6 fix loops and a commit at batch end is outside the loop; the second proof shows the compiler block lifting in phase 5 and returning; the intentional-drops list may be amended at Gate 2 with the same User confirmation). The User knows the open limit: the fixes of run 2 were not confirmed by a further run, only by tests and Quality review. The change to `req_contract_statistics.rst` is a small follow-up: the Migration Contract example now carries the statistics checklist item.

## Closure

**Status:** complete

- [x] Every included artifact or gate has terminal status and completion evidence.
- [x] Intent and outcome are `approved`.
- [x] Quality has recorded a `proceed` judgment.
- [x] Open Quality Issues contains `None`.
- [x] User validation is `accepted`.
- [x] The feature branch is squash-integrated into `development`.
- [x] Current blocker is `none`.
- [x] The observable outcome is demonstrated.
- [x] The Project Manager ran the `syspilot.contract-statistics` skill after validation and the record exists in `.syspilot/stats/`.

**Final outcome:** Second trial of the Migration Contract (Python to Rust, about 40 files) done in two runs by fresh-context actors. Run 1 showed 8 blocking and 8 editorial finding groups, all six checkpoints showed a gap; run 2 showed no blocking gap and 39 editorial gaps. All are fixed in both identical copies of `migration.md`. Accepted by the User on 2026-12-05. Open limit: the run 2 fixes were not confirmed by a further run. Statistics record: `.syspilot/stats/migration-trial-rust-stat.md`. Integration: squash merge of PR #7.
