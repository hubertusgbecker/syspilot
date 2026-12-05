# Change Contract: migration-enforcement

**Status:** closed<br>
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
| 2026-12-05 | 10:20 | Project Manager | Architect | Contract release approved by the User; operation mode user-guided. Open: propose the reach (text only or text plus code) with reasons, and give a recommendation for each of the four open points; the User decides afterwards and nothing is decided in advance. |
| 2026-12-05 | 10:04 | Architect | Project Manager | Reach proposed with reasons and one proposal for each of the four points, in Decisions And Evidence. Open: the User decides; then Architect completes Observable Outcome and the spec. |
| 2026-12-05 | 10:30 | Project Manager | Architect | User accepted all four proposals with three additions (see Decisions And Evidence). Open: complete Observable Outcome, set the artifact rows (reach is Contract text only), then hand over. |
| 2026-12-05 | 10:10 | Architect | Project Manager | Observable Outcome completed, spec and VC 8 added, architecture row complete. Open: the User approves the changed Intent and outcome (draft per the scope-change rule); the reach is text only, so owners of the rows marked to be decided can decide them. |
| 2026-12-05 | 10:45 | Project Manager | Developer | User approved the completed Observable Outcome with two additions (floor of three classes; Tester row included, checks VC 8). Open: Developer writes the text in both copies of `migration.md` and sets its unit row; Admin sets its infrastructure row; documentation row is the Technical Writer's decision. |
| 2026-12-05 | 10:20 | Developer | Admin | Rule 5 proof written into both copies of `migration.md` (identical): classes, timing, proof by probe, validity, waiver; Gate 3 row, phase 6 step 2 and the Admin row name the proofs. No code. Open: Admin sets its infrastructure row; then Tester, Technical Writer, Quality. |
| 2026-12-05 | 10:15 | Admin | Tester | Infrastructure row set to not applicable with reasons; CI, release scripts, Setup and packaging need no change and both `migration.md` copies are identical. Open: Tester checks `SYSP_VC_MIGRATION_CONTRACT_8`. |
| 2026-12-05 | 11:00 | Tester | Technical Writer | `SYSP_VC_MIGRATION_CONTRACT_8` is checked in both copies by three tests, all pass; Acceptance row complete. Open: documentation row decision, then Quality. |
| 2026-12-05 | 11:10 | Technical Writer | Quality | No documentation names rule 5 or its enforcement, so the documentation row is not applicable and no file changed. Open: Quality review. |
| 2026-12-05 | 11:30 | Quality | Developer | Review of d58d4aa done: one open issue (second proof has no gate that confirms its waiver). Open: Developer fixes the text in both copies, then Quality re-reviews. |
| 2026-12-05 | 10:30 | Developer | Quality | Issue fixed in both copies (identical): the second proof is made before the Gate 6 request, which is the last gate before the first phase 6 fix loop; the Gate 6 row names it and the User confirms a waiver there. Spec and VC 8 keep their wording ("before the first phase 6 fix loop" still holds); the Architect may want to name Gate 6 there. 152 tests OK, strict build clean. |
| 2026-12-05 | 11:50 | Quality | Project Manager | Re-review of 7846173 done: `proceed`, no open quality issue. Open: User validation, closure. |

## Intent And Outcome

**Status:** approved<br>
**Approval evidence:** The User approved the completed Observable Outcome in chat on 2026-12-05, with two additions (the three classes as floor; the Tester row stays included and checks `SYSP_VC_MIGRATION_CONTRACT_8`). Earlier evidence: The User stated the request in chat on 2026-12-05: a new Change that makes standing rule 5 of the Migration Contract effective, with the constraints and the four open decisions listed in Scope.

### Goal

The Migration Contract makes sure that standing rule 5 (expensive operations run only in their phase) is effective before the first use of a phase in which it applies, instead of only being described.

### Value

Today rule 5 states the principle and leaves enforcement to the adopting project; the Admin row of the artifact table records "enforced or waived". Nothing in the Contract checks that a block exists before a loop starts. The Code Migration Kit blocks expensive commands (mutating version control, compilers, long test runs) with a configuration file, and its run notes record that runs without the blocks failed in two runs. A migration that spends compute in a loop that should be cheap, or mutates the repository inside a loop, is costly and hard to undo. Enforcement was left out of the Change `migration-contract` (decision 9) with the note that it can follow as its own Change; this is that Change.

### Scope

Constraints, set by the User:

- The mechanism stays neutral to tool and vendor: no settings file of one tool and no sandbox details in the Contract.
- Both copies of `migration.md` (`docs/Example Contracts/` and `docs/Syspilot Development Contracts/`) stay identical.
- The gate stays a User row in the Contract. Enforcement adds to it and does not replace it.
- No new Actor.
- The trial migration and its files stay outside the repository and are not named in any repository file or commit message.

Open decisions. They are not settled here. The Architect proposes a reach first, with reasons; the User decides together with the Architect:

1. **Reach:** Contract text only (the Admin shows before phase 3 that the blocks work, and a gate entry requires that proof), or text plus code (for example a check script that finds out whether the blocks exist).
2. **Which operations are blocked:** the kit's (mutating version control, compilers, long test runs) or a neutral list set by the adopter.
3. **When the blocks apply:** from phase 3 through phase 4, and again in phase 6 for the fix loops, as in the kit.
4. **If the adopter leaves enforcement out on purpose:** an explicit waiver with a reason in the Deviation Log, confirmed by the User, never silent.

### Observable Outcome

A reader of `migration.md` can tell from the Contract alone:

- when the blocks of standing rule 5 must be proven: before the Gate 3 request and before the first phase 6 fix loop;
- which classes are blocked: the three classes of rule 5 (compiler, long test runs, mutating version control) are the floor; the adopter may add more and records them in the Admin row;
- who proves them (the Admin, by a probe in a disposable copy or with a command without effect, one command per blocked class) and who reads the result (Quality), and where the proof is recorded (an Evidence Manifest row named by the gate evidence);
- that each proof holds only at the time of the probe, and that the gate stays the User's row;
- what a waiver needs: a Deviation Log entry with a reason, confirmed by the User at the gate, with the result `not verified`; a silent omission is an error.

Both copies of `migration.md` stay identical, and the text names no tool or settings file.

## Artifacts, Ownership And Process Gates

**Applicability:** Each artifact owner decides and updates its own row.<br>
**Scope change:** When the approved intent widens after a row reached a terminal status, `Intent and outcome` returns to `draft` until it is approved again, and each owner whose terminal row the wider intent may affect reassesses it: the owner sets the row back to `pending` or records in the row why its evidence still holds.<br>
**Ownership:** The `Owner` column of this table is the only statement of artifact and gate ownership in the Contract; section headings name no artifact owner.<br>
**Status:** pending

The rows marked `to be decided` depend on the reach the User chooses (open decision 1). Their owners set them to `yes` or `not applicable` with a reason once the reach is decided.

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Intent and outcome | yes | Project Manager | Goal, value, scope, and observable outcome are explicit and approved | approved |
| Contract release | yes | User | User authorization to start the Change; no other actor may set this gate. Given by the User in chat on 2026-12-05 | approved |
| Version control | yes | Project Manager | Branch `feature/migration-enforcement`; squash-integrated into `development` at closure | merged |
| Infrastructure impact | yes | Admin | Workflow, CI and packaging artifacts are confirmed by their owner, or `not applicable` with a reason | not applicable |
| Product specification and architecture decisions | yes | Architect | Reach proposed with reasons and decided with the User; the four open decisions settled and recorded; Affected Artifacts dispositioned | complete |
| User-facing documentation | not applicable: no guide or `doc` Need names rule 5 or its enforcement | Technical Writer | Documentation that names rule 5 or its enforcement is current; strict build passes | not applicable |
| Implementation and unit verification | yes | Developer | Both copies of `migration.md` identical with the settled text; code and unit tests only if the reach includes code; commands and results recorded | complete |
| Acceptance test design and results | yes | Tester | Acceptance test checks `SYSP_VC_MIGRATION_CONTRACT_8`: both copies require the proof before Gate 3 and before the first phase 6 fix loop, and are identical; no trial material in the repository | complete |
| Quality review | yes | Quality | Quality reviewed the recorded commands and results; judgment `proceed`; no open quality issue | complete |
| User validation and approval | yes | User | Observable outcome accepted or changes requested | accepted |
| Closure decision | yes | Project Manager | Final outcome, validation disposition and integration state recorded | complete |

## Architecture And Specification

**Status:** complete

### Affected Artifacts

Impact query: `get_need_links.py SYSP_REQ_MIGRATION_CONTRACT --direction both --depth 2` (run in the Change `migration-evidence-trial`, same requirement, unchanged links). It reaches the Contract family and documentation Needs; only the requirement text, its VCs and the documents that name rule 5 change.

| Artifact | Change | Rationale |
|---|---|---|
| `docs/Example Contracts/migration.md` and `docs/Syspilot Development Contracts/migration.md` | modified | Standing rule 5, the Admin row, the gate rows, the Deviation Log |
| `docs/syspilot/requirements/req_migration_contract.rst` | modified | `SYSP_REQ_MIGRATION_CONTRACT` requires the proof; new `SYSP_VC_MIGRATION_CONTRACT_8` |
| `tests/test_acceptance_migration_contract.py` | modified | One acceptance check of the proof text and the identity of both copies (Tester) |

### Decisions And Evidence

| Decision or check | Evidence |
|---|---|
| Reach, operations, timing and waiver (open decisions 1 to 4) | Open until the User decides. Proposal below, one row per point. |
| User decision (chat, 2026-12-05) | All four proposals accepted, with additions. (1) Contract text only; a probe command instead of a script; the probe runs only in a disposable copy or with a command that has no effect, so a missing block changes nothing. Quality reads the probe row against, so the Admin does not judge its own result alone. The Tester adds one acceptance check: `migration.md` requires the proof before Gate 3 and before the first phase 6 fix loop, and both copies stay identical. (2) The three classes are the floor; the adopter may add and records it in the Admin row. (3) Two proofs, before the Gate 3 request and before the first phase 6 fix loop; the Contract states that each proof holds only at the time of the probe. (4) A waiver is explicit only: Deviation Log entry with a reason, confirmed by the User at the gate, manifest result `not verified`, never `passed`; silent omission counts as an error. The Architect completes Observable Outcome accordingly and hands over. |
| User note (chat, 2026-12-05, intent approval) | The User asked that the Admin row and the unit-verification row become `not applicable` (text-only reach). Each row belongs to its owner (artifact table), so the Admin and the Developer set their own rows; the Developer routes the Contract through the Admin for this before the Tester. |
| Proposal 1, reach: Contract text only | A check script can only find the blocks of a known tool, which breaks the tool-neutral constraint. A neutral proof is a probe: the Admin tries one command of each blocked class and records that it is refused. That needs no code, and the existing acceptance tests already check Contract text. |
| Proposal 2, operations: the classes rule 5 already names (compiler, long test runs, mutating version control) are the floor; the adopter may add to the list and records it | The classes are neutral to tool; the kit's list is the same classes under tool names. The adopter's list lives in the Admin row. |
| Proposal 3, timing: blocks apply in phases 3 and 4 and in the phase 6 fix loops. The Admin proves them before the Gate 3 request and again before the first phase 6 fix loop, because phase 5 lifts the compiler block | The proof must precede the first use; the second proof is needed because the blocks change between phases. The proof is an Evidence Manifest row; the gate evidence names it; the gate stays the User's row. |
| Proposal 4, waiver: a Deviation Log entry with the reason, confirmed by the User at the gate; the manifest result is `not verified`, never `passed` | A waiver is a departure and the log already treats it so. `not verified` is an existing result value, so no new term is needed; silent omission is excluded because the gate evidence requires the proof or the entry. |

## Infrastructure Impact

**Status:** not applicable

Checked against the infrastructure, not only the Needs. The Change edits process text in the two copies of `migration.md` and adds no code, so no tool or workflow reads it.

| Infrastructure artifact | Impact | Required action and evidence |
|---|---|---|
| `.github/workflows/release.yml`, `scripts/check_release_*.py` | None | They name no Contract file and no rule text (unchanged since the migration-contract Change). |
| `docs/Syspilot Contracts/setup.md` | None | The selection row for `migration.md` exists; Setup copies the file as it is, so the new text installs without an edit. |
| Packaging, skills | None | No skill or script is touched; the Apache-2.0 notice in the file is outside the lines this Change edits (`git show --stat dd04a95`: only both `migration.md` copies and this Contract). |
| Seeded-copy identity | Holds | `diff` of `docs/Example Contracts/migration.md` and `docs/Syspilot Development Contracts/migration.md` shows no difference, so Setup's identity check still passes. |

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
| none | `grep -ni "rule 5\|standing rule\|proof by probe"` over `docs/*.md`, the `doc` Needs and the Example Contracts registry finds no mention; the Migration paragraphs in methodology, customization and upgrade stay at the level of phases and gates | no file changed, so no build is needed |

## Implementation And Unit Verification

**Status:** complete

### Decisions And Evidence

| Decision | Chosen approach | Relevant alternatives | Rationale and evidence |
|---|---|---|---|
| Text only, as the User decided | No code, no unit tests | Check script | `Reach` decision of the User; wording follows the Observable Outcome. |

### Changed Artifacts And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| Both copies of `migration.md` | Standing rule 5 gets the classes (floor of three, adopter may add), the timing (proofs before the Gate 3 request and before the first phase 6 fix loop), the probe proof as an Evidence Manifest row read by Quality, validity at probe time, and the waiver form (`not verified`); Gate 3 row, phase 6 step 2 and the Admin row refer to the proofs. Text only, no tool named; I kept the row included because the copies are changed, not `not applicable`. | 149 tests OK, strict docs build clean, copies identical |
| Both copies of `migration.md` (Quality issue) | Second proof before the Gate 6 request; Gate 6 row, rule 5 `When`, phase 6 step 2 and the Admin row say so. Test phrases of the Tester stay valid. | 152 tests OK, strict docs build clean, copies identical |

## Acceptance Testing

**Status:** complete

| Scenario | Traces to | Result | Evidence |
|---|---|---|---|
| Rule 5 names the three classes, timing, Admin as prover, Quality as reader, probe-time validity, waiver form; Gate 3, phase 6 and Admin rows name the proof; gate stays the User's; text names no tool | `SYSP_VC_MIGRATION_CONTRACT_8` | passed | `.venv/bin/python -m unittest tests.test_acceptance_migration_contract tests.test_migration_map tests.test_acceptance_setup_examples`: 84 tests OK (class `MigrationContractRuleFiveProofTest`, checked in both copies) |
| Both copies identical | `SYSP_VC_MIGRATION_CONTRACT_8` | passed | `cmp` of both copies: no difference; `test_both_copies_exist_and_are_identical` OK |
| No trial material in the repository | Observable outcome (constraint) | passed | `git status --short --ignored` against the baseline: no new path except the test file; no trial path in the new commits |

## Quality Review

**Status:** complete

**Current judgment:** `proceed`. Re-review of 7846173: the issue is fixed (second proof before the Gate 6 request, named in the Gate 6 row; spec and VC 8 still hold). Copies identical, 84 tests pass, strict docs build clean, only the five expected files in the branch diff, no trial material.

### Applied Review Methods

| Method | Selected scope | Evidence | Findings | Limits |
|---|---|---|---|---|
| Recorded evidence | Developer and Tester results | Re-run by Quality: `.venv/bin/python -m unittest tests.test_acceptance_migration_contract tests.test_migration_map tests.test_acceptance_setup_examples` 84 OK; `cmp` of both copies identical; strict docs build clean; `git log --name-only origin/development..HEAD`: Contract, two copies, requirement, test file | none | Tests check phrases, not whether the rule works |
| Contract text against the User decisions and `SYSP_VC_MIGRATION_CONTRACT_8`; `syspilot.mece` and `syspilot.trace` on `SYSP_REQ_MIGRATION_CONTRACT` | Rule 5, Gate 3 row, phase 6 step 2, Admin row, requirement text | Both skills: no findings, no unresolved targets, VC 8 reached. Reading found: the first proof is tied to Gate 3, but no gate names or confirms the second proof | Issue 1, fixed in 7846173 (re-run: 84 tests OK, copies identical) | Semantic review only; no migration run exercises the new text |

Verification is fully automated. Quality reviews the commands and results that the Developer and the Tester recorded, and executes a check itself only when a recorded result cannot support its judgment, recording the reason in the table above. A Markdown process artifact whose content has no automated check is verified by Quality's review, and the table above records that review and its limits.

Quality communicates its `proceed` judgment and supporting evidence directly to the Project Manager before the Project Manager presents the verified outcome for validation. Another actor's forwarded claim does not establish Quality's decision.

### Open Quality Issues

| Artifact | Current issue | Required outcome |
|---|---|---|
| None | None | None |

## User Validation And Approval

**Recorded by:** Project Manager<br>
**Status:** accepted

Quality's `proceed` judgment verifies that the change is ready for validation; it does not validate user value. The Project Manager presents the observable outcome after receiving Quality's direct judgment and evidence. The User communicates the validation decision directly to the Project Manager, who records it. If the User requests changes, the Project Manager transfers responsibility to an included artifact owner that can produce the required outcome.

**Decision and evidence:** The User accepted the outcome in chat on 2026-12-05 after Quality's `proceed` (0b5d666) and my own checks (copies identical, 55 tests pass, five changed paths, no tool named). The User knows and keeps the open limit: no trial run covered this change, only tests and Quality's review. The Gate 6 note in the specification text stays out of this Change.

## Closure

**Status:** closed

- [x] Every included artifact or gate has terminal status and completion evidence.
- [x] Intent and outcome are `approved`.
- [x] Quality has recorded a `proceed` judgment.
- [x] Open Quality Issues contains `None`.
- [x] User validation is `accepted`.
- [x] The feature branch is squash-integrated into `development`.
- [x] Current blocker is `none`.
- [x] The observable outcome is demonstrated.
- [x] The Project Manager ran the `syspilot.contract-statistics` skill after validation and the record exists in `.syspilot/stats/`.

**Final outcome:** Accepted by the User on 2026-12-05. `migration.md` requires two proofs of the standing rule 5 blocks (before Gate 3 and before the first phase 6 fix loop), by a safe probe of the Admin read by Quality, with a stated validity limit and an explicit waiver path. Open limit: no trial run covered it. Squash-integrated into `development` through PR #6.
