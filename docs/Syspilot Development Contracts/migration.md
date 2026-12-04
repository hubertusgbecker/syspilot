# Migration Process

This is an optional example Contract. It moves a codebase from one language to another through eight phases. Each phase has one artifact owner and is preceded by one sign-off gate that only the User sets. It is an alternative to the [Change process](change.md) for this one kind of work; normal work stays in Change. It requires the [Contract Document method](contract-documents.md) and the Change process, and gains authority once the project has installed and tailored it.

No Actor is added for migration. The nine existing Actors each have a role in the artifact table below.

## Source And Licence

The phase order, the standing rules, and the rulebook and inventory templates are adapted from the Code Migration Kit.

- Copyright 2026 Anthropic PBC, licensed under the Apache License, Version 2.0 (<https://www.apache.org/licenses/LICENSE-2.0>).
- This text was reworded and shortened for Syspilot. Tool-specific parts of the kit are left out (see the section Left Out).
- The licence text is in `LICENSES/Apache-2.0.txt` and the notice is in `NOTICE` of the Syspilot repository. A project that adopts this Contract keeps this section with it.

## Process Definition

- **Applicability:** Moving a codebase from a source language to a target language, where the old code stays runnable until behavior matching is done. Work on parts that are not migrated does not belong here (see Relation To Change).
- **Process owner:** Project Manager.
- **Canonical template:** The `Migration Contract: {NAME}` section below, at the project-approved location of this example's adopted copy.
- **Concrete instances:** `docs/changes/migration-{name}.md`, unless the adopting project explicitly selects another location.
- **Initial responsibility:** Project Manager, who settles the intent, the source and target language, and the approval arrangements with the User.
- **First handoff:** Research, after the User approves `Contract release` and `Gate 0`.
- **Closure responsibility:** Project Manager.
- **Closure conditions:** The template's Closure checklist.

## Phases And Gates

Each phase starts only after its gate row is `approved` by the User. A gate is a User-owned row in the committed Contract. `Contract release` authorizes the Contract and never replaces a phase gate. When a phase ends at its gate, the phase owner hands the evidence over and stops; it does not continue on inferred approval.

| Phase | Name | Artifact owner | Output |
|---|---|---|---|
| 0 | Feasibility | Research | Report with a verdict: migrate or not; structure-preserving or redesign; verification cost; which tests survive through the public surface |
| 1 | Judge | Tester | A harness that runs the old and the new code through the same external interface, validated against the original and against defective variants |
| 2 | Map and rules | Architect, Developer | Edge extraction specified by the Architect and written by the Developer, reviewed by Quality; order and manifest by the skill `syspilot.migration-map`; rulebook; gap inventory; work manifest |
| 3 | Stress test | Architect | Rule changes found by translating a few real files twice; nothing translated here ships |
| 4 | Translate | Developer | Every unit translated to the path its naming rule dictates |
| 5 | Compile | Developer | One survey build, its errors as a queue, fixes applied by module |
| 6 | Run and match behavior | Tester | Every parity test passing, and the original suite re-run clean on the original code, both counts recorded |
| 7 | Post-parity | Developer | Every `BUG(port)`, `TODO(port)` and `PERF(port)` marker classified and resolved, one marker per change |

The judge of phase 1 must be accepted before translation starts. It is validated twice: against the original code, where it passes, and against deliberately defective variants of it, where it fails. A judge that cannot fail proves nothing.

Phase 3 applies only to a structure-preserving migration. For a redesign, replace the rulebook's scope section with the Architect's design document and delete phase 3; the bake-off would measure the redesign, not the rules.

## Standing Rules

The reason follows each rule; disagree with the reason, not only the rule.

1. **The rulebook is read-only inside a phase loop.** Translators, reviewers and fixers cite it and never edit it. Rule amendments are queued for the Architect and applied between batches. Reason: the graded party must not relax its own grader.
2. **Done is a file on disk.** A unit is done when its target file exists at the path the naming rule dictates, and the work manifest lists the units. Reason: progress held in conversation is lost; progress on disk is resumable.
3. **A gate ends the phase.** See Phases And Gates.
4. **Reviewers are adversarial, separate and read-only.** Quality supplies two reviewers per unit in separate contexts; each assumes the work is wrong and changes nothing. Every finding cites a rule or a source line. A third review rules on disagreements and defaults to not confirmed. Fixers apply confirmed findings only. Reason: a reviewer who shares context with the author tends to confirm the author.
5. **Expensive operations run only in their phase.** The compiler, long test runs and mutating version control commands are not run inside translation loops; the survey build belongs to phase 5 and the parity referee to phase 6. If a block stops an actor, the actor escalates and does not route around it. The adopting project decides how the rule is enforced (the Admin row of the artifact table records it). Reason: the principle is portable, the enforcement is tool-specific.
6. **Recurring failures move upstream.** Fix one instance. When the same failure appears twice more, stop fixing instances, name the rule that produced it, queue the amendment, and propose regenerating the slice that rule touched.
7. **The old code is the specification.** It stays runnable until behavior matching is done. When a test fails on the new code, run it on the old code before classifying it: old fails too means inherited. Never skip, delete or weaken a test to shrink a queue.
8. **Unknown is an answer.** When neither rulebook nor inventory decides a question, translate to the most conservative form the target offers, leave a greppable `TODO(port):` marker with the open question, and keep going.

## Evidence Manifest

Every phase result carries evidence with these fields: phase, command or procedure, commit, result, and limits. A result has exactly one status:

- `passed` — the check ran and met its condition.
- `failed` — the check ran and did not meet its condition.
- `unsupported` — the check cannot run in this setup; the row says why.
- `not verified` — the check did not run; the row says why. It is never counted as `passed`.

## Relation To Change

The Migration Contract is the one process for the migration and carries the phases and their gates itself. For work on parts that are not migrated, it may start a Change Contract. That Change Contract has its own owner and gates and changes no phase or gate of the migration. The Change process keeps its meaning.

## Left Out

Taken from the kit only what is neutral to tool and language. Not taken over, with the reason:

- The tool-specific permission file and its README: they bind to one tool.
- The build daemon script and the queue runner: they bind to one shell and one runtime; rule 2 states the same idea without code.
- The cost log: the Contract statistics skill already records usage.
- The three per-language dependency mappers: each handles one language. An adopter writes its own edge extraction (see the skill `syspilot.migration-map`).
- The example run, the fixtures and the run notes: receipts of the kit, not method.
- Model tier guidance: it binds to one vendor's tiers.
- A control store for approvals, an argv-only adapter and a sandbox policy: left out of this process by the User's decision; enforcement may be added later as a separate Change.

## Rulebook Template

Phase 2 creates the rulebook from this template. The meta-rule: if two agents could answer a question differently, the answer goes in the rulebook. Every translator, reviewer and fixer reads it before touching code.

```
# Translation Rulebook: {source language} to {target language}

## 0. Scope and posture
- Structure-preserving: same architecture, data structures and file boundaries
  unless a rule says otherwise. Translating, not improving.
  (For a redesign, replace this section with the design document.)
- Drafts need not compile; the compiler runs in phase 5 only.
- First pass optimizes for correct translation. Known slow but faithful code
  is marked PERF(port): with one line on the faster version.

## 1. Ecosystem adoption
| Area | Decision | Reason |
| Async model | {adopted or banned} | {why} |
| Standard library I/O | {what to use, what never} | {why} |
| String and bytes policy | {rule} | {why} |
| Third-party dependencies | none, unless a rule here names the package | {why} |
| Error model | see section 2 | |

## 2. Constructs with no equivalent
One canonical target translation per source construct. An unlisted construct
found by a reviewer is flagged for this table.
| Source construct | Canonical target translation | Notes and evidence |
- Bug rule: a defect of the source is reproduced bug for bug, marked
  BUG(port): with a repro. Fixes belong to phase 7.
- Error recovery rule: a failure that aborts and a failure that records an
  error and returns a partial result must not share one target construct.
- Unknown rule: standing rule 8.

## 3. The sanctioned escape hatch
{The one pressure valve, used visibly, each use with a justification comment.}
Markers, format fixed: TODO(port):, PERF(port):, BUG(port):.

## 4. Naming and output paths
Done is a file on disk, so these rules make the run resumable.
- Source {path pattern} maps to target {path pattern}; one source file, one
  target file unless a rule says otherwise.
- {Module, package and test file naming.}
- {Import convention of the target's module system.}
- {Home module of every shared type and helper.}

## 5. The gap inventory
Decisions about {the gap} are looked up in the inventory, not made by
translators. A missing site is an inventory defect: flag it, apply the
unknown rule, keep going.

## 6. Per-file obligations
Each translated file ends with a status trailer
`PORT STATUS: confidence={high|medium|low} todos={N}`. A trailer that
undercounts the file's TODO(port) markers is a review finding.
```

## Gap Inventory Template

Phase 2 builds the inventory as one flat table that translators search before they translate a file. The columns are fixed. It records the sites where the target language demands what the source let the team keep in their heads (for example ownership, nullability, or error propagation). Each row is one site.

| Column | Content |
|---|---|
| `file` | Source file |
| `symbol` | Symbol at the site |
| `source_construct` | What the source does |
| `classification` | The Architect's class for the site, from the rulebook's vocabulary or `UNKNOWN` |
| `target_translation` | The answer; for `UNKNOWN`, the conservative form with its `TODO(port):` marker and the open question |
| `evidence` | Source lines that show creation, use and end of life |
| `status` | `confirmed` or `unknown` |

When the source shares one error sentinel across failure kinds, each guard row says in `evidence` whether it is an `allocation-guard` or a `precondition-guard`.

## Initialization And Handoffs

1. Tailor a copy of the canonical template at the agreed instance path; record intent, source and target language, units of work, the structure-preserving or redesign scope once phase 0 has decided it, and the agreed Operation Mode.
2. Present the instance to the User and ask for `Contract release` and `Gate 0` in one message, in this order, as two separate confirmations. They stay two User rows, and each is recorded in its own row. The answer to one is never read as the answer to the other. No phase starts before both are `approved`.
3. Commit the initialized instance and hand it to Research for phase 0.
4. At each gate the phase owner commits its evidence and hands the Contract to the Project Manager, who presents it to the User. The User sets the gate. The Project Manager then hands the Contract to the owner of the next phase.
5. Quality reviews as the standing rules describe and communicates its `proceed` judgment and evidence directly to the Project Manager before the Project Manager presents the outcome to the User for validation.

Each handoff commits the current Contract state, its Handover log entry, and related artifacts before sending the Contract path and the commit. The receiving actor reads its context, role card, and Contract and verifies the committed `Current responsibility` before ACK.

## Canonical Template

# Migration Contract: {NAME}

**Status:** proposed | active | blocked | review | accepted | closed<br>
**Process owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none | {needed decision or action}<br>
**Created:** {DATE}<br>
**Operation Mode:** {User-agreed mode as defined in the project's adopted [Change template](change.md), and the specifics for this instance; User-owned gates remain User-owned}

## Handover log

Format owned by: Project Manager

The handing-over actor appends one line as the last act before handing over, in the same commit that changes `Current responsibility`, taking `Date` as `YYYY-MM-DD` and `Time` as `HH:MM` in 24-hour local time from the system clock at that moment. The note states what the owner did and the facts that change the next owner's situation; evidence stays in the owner's section and remaining work in the open rows. The handover goes to the next actor that follows from the logical flow of the Contract. The log explains transitions; the header stays authoritative.

| Date | Time | From | To | Note |
|--|--|--|--|--|

## Intent And Outcome

**Status:** draft | approved<br>
**Approval evidence:** {User decision and reference}

**Goal and value:** {What is migrated from which source language to which target language, and why?}

**Scope:** {Source tree, target tree, units of work, and what stays out. Record structure-preserving or redesign after phase 0.}

**Observable outcome:** {Inspectable evidence that the migrated code behaves as the old code does, through the judge.}

## Artifacts, Ownership And Process Gates

**Ownership:** This table states each included artifact or gate owner once; section headings name no artifact owner.<br>
**Scope change:** If intent widens after a row is terminal, return intent to `draft` for renewed approval; each affected owner reopens its row or records why its evidence remains applicable.<br>
**Gates:** Each gate row is owned by the User and set by the User only. `Contract release` never sets a phase gate.

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Intent and outcome | yes | Project Manager | Goal, scope, and observable outcome approved | draft / approved |
| Contract release | yes | User | Explicit authorization to start the Contract | pending / approved |
| Version control | yes | Project Manager | Branch for the migration and User-agreed integration target recorded; integration commit at closure | pending / integrated |
| Infrastructure and tool arrangements | yes | Admin | Tools, build and test access, and how standing rule 5 is enforced or waived, recorded | pending / complete |
| Gate 0: start feasibility | yes | User | Approval recorded in the row | pending / approved |
| Phase 0: feasibility report | yes | Research | Report with the verdict and the cited files and counts | pending / complete |
| Gate 1: start judge | yes | User | Approval after the verdict "migrate" | pending / approved |
| Phase 1: judge | yes | Tester | Harness runs against both implementations; validated against the original and defective variants | pending / complete |
| Gate 2: start map and rules | yes | User | Approval after the judge is accepted | pending / approved |
| Phase 2: dependency map, rulebook, gap inventory, manifest | yes | Architect | Order and manifest from the skill `syspilot.migration-map` over `edges.tsv`; rulebook and inventory committed; manifest lists every unit; both reviews of the edge extraction by Quality recorded | pending / complete |
| Edge extraction specification (phase 2) | yes | Architect | Format of `edges.tsv` (columns `from` and `to`, in-repo files only) and the rules that decide what is an edge, committed before the script is written | pending / complete |
| Edge extraction script (phase 2) | yes | Developer | Deterministic script that writes `edges.tsv` by the Architect's rules, trialed by hand on a few files, committed and re-runnable | pending / complete |
| Gate 3: start stress test | yes | User | Approval after map, rules and inventory are accepted | pending / approved / not applicable (redesign) |
| Phase 3: stress test | yes | Architect | Rule changes recorded; files translated by Developer, reviewed by Quality | pending / complete / not applicable |
| Gate 4: start translation | yes | User | Approval after the rulebook is final | pending / approved |
| Phase 4: translation | yes | Developer | Every manifest unit has its target file; reviews by Quality recorded | pending / complete |
| Gate 5: start compile | yes | User | Approval after the translation queue is empty | pending / approved |
| Phase 5: compile | yes | Developer | One survey build, error queue, fixes with reviews by Quality | pending / complete |
| Gate 6: start behavior matching | yes | User | Approval after the build is clean | pending / approved |
| Phase 6: run and match behavior | yes | Tester | Parity count and original-suite count on the original code, both recorded | pending / complete |
| Gate 7: start post-parity | yes | User | Approval after the done condition of phase 6 | pending / approved |
| Phase 7: post-parity | yes | Developer | Marker classification and one change per fix, each re-running the referee | pending / complete |
| Adversarial review | yes | Quality | Two separate read-only reviews per unit and a third on disagreement; for phase 2, the two skeptical reviews of the edge extraction script against its specification; findings resolved or dismissed with reason | pending / complete |
| User-facing documentation | yes | Technical Writer | Documentation of the migrated code is coherent and builds cleanly | pending / complete |
| Release | no | Release | Only when the migrated product ships: release per the project's Release Contract | not applicable |
| Quality review | yes | Quality | Recorded commands and results reviewed; judgment `proceed` | pending / proceed / blocked |
| User validation | yes | User | Observable outcome accepted or changes requested | pending / accepted / changes requested |
| Closure | yes | Project Manager | Closure checklist satisfied | pending / complete |

## Version Control

**Status:** pending | integrated<br>
**Integration target:** {User-agreed repository and branch or other integration arrangement}<br>
**Working branch:** {branch}<br>
**Integration evidence:** {integrated commit and target; do not claim integration before it exists}

## Phase Evidence

One row per phase, using the fields of the Evidence Manifest.

| Phase | Command or procedure | Commit | Status | Limits |
|---|---|---|---|---|
| {0-7} | {command or procedure} | {commit} | passed / failed / unsupported / not verified | {what the result does not establish} |

## Deviation Log

Every departure from this process gets one line: ID, date, what was skipped or waived, and who sanctioned it. A deviation nobody logged is a deviation nobody approved.

| ID | Date | Deviation | Sanctioned by |
|---|---|---|---|

## Quality Review

**Status:** pending | in progress | proceed | blocked<br>
**Current judgment:** {reasoned assessment of the currently valid evidence}

### Open Quality Issues

Keep only current issues; resolve each through its artifact owner. At closure this table contains `None`.

| Artifact | Current issue | Required outcome |
|---|---|---|

## User Validation

**Status:** pending | accepted | changes requested<br>
**Decision and evidence:** {User's decision on the observable outcome and its reference}

## Closure

**Status:** pending | complete

- [ ] Intent is approved and Contract release is approved.
- [ ] Every included gate is `approved` by the User and every included phase row has completion evidence.
- [ ] Phase 6 records both counts: parity tests passing, and the original suite clean on the original code.
- [ ] The Deviation Log lists every departure.
- [ ] Quality's current judgment is `proceed` and Open Quality Issues contains `None`.
- [ ] The User accepted the observable outcome.
- [ ] The integration commit and User-agreed integration target are recorded.
- [ ] The current blocker is `none`.
- [ ] The final Contract state and owned artifacts are committed together.

**Final outcome:** {accepted outcome and integrated commit, or reason closure remains blocked}
