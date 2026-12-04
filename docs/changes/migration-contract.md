# Change Contract: migration-contract

**Status:** active<br>
**Process owner:** Project Manager<br>
**Current responsibility:** Architect<br>
**Current blocker:** none<br>
**Created:** 2026-12-04<br>
- **Operation Mode**: user-guided

## Handover log

Owned by: Project Manager

The handing-over actor appends one line as the last act before handing over, in the same commit that changes `Current responsibility`, taking `Date` as `YYYY-MM-DD` and `Time` as `HH:MM` in 24-hour local time from the system clock at that moment. The note states what the owner did and the facts that change the next owner's situation; evidence stays in the owner's section and remaining work in the open rows. The handover goes to the next actor that follows from the logical flow of the Change. The log explains transitions; the header stays authoritative.

| Date | Time | From | To | Note |
|--|--|--|--|--|
| 2026-12-04 | 21:20 | Project Manager | Architect | Intent approved and Contract release approved by the User; operation mode user-guided. Open: Architect selects kit parts and builds the impact query; input is the Project Manager's proposal in Scope and the skill review below. |

## Intent And Outcome

**Status:** approved<br>
**Approval evidence:** The User stated the request in chat on 2026-12-04 and chose the role of the new Contract (an alternative next to the Change Contract, which stays for normal work) and, in a second message, that no new Actor is created and all existing Actors know and use it.

### Goal

Syspilot has a Migration Contract, a process checklist for moving a codebase from one language to another. It is an alternative to the Change Contract and sits next to it in `docs/Example Contracts/` and in `docs/Syspilot Development Contracts/`. No new Actor is added: the nine existing Actors stay as they are, and each of them knows the Migration Contract and uses it when a migration is started.

The method comes from the Code Migration Kit (`repomix-output-code-migration-kit.xml`). Only the parts that fit Syspilot are taken over: the phase order with sign-off gates, the rulebook, the dependency map and the gap inventory, the adversarial review, and behavior matching against the old code as the specification. Tool-specific parts of the kit are left out.

### Value

The User wants to migrate code with Syspilot. A Migration Contract gives the Actors one checkable way to do it, with owned artifacts and evidence, instead of improvised steps.

### Scope

- Add the Migration Contract to `docs/Example Contracts/` (product example) and to `docs/Syspilot Development Contracts/` (this project's own copy), and list it in both Contract registries.
- Bring over the skills and methods from the kit that Syspilot needs. The Architect selects them, and the selection is strict: a part is taken over only when the Contract needs it and it is not specific to one tool or one language.
- Give each of the nine existing Actors its role in the Migration Contract, in the Contract's artifact table and in the Actor role cards where they must name it. No Actor for migration or for handover is added.
- The Change Contract does not change in meaning. This Change itself runs as a Change Contract, because the Migration Contract does not exist yet.

**Open decision, owner Architect with the User:** which kit parts become skills and which stay inside the Contract text. The Project Manager's first proposal, to be checked and not settled: take over the phases and gates, the rulebook and inventory templates, and a language-neutral dependency-map skill. Leave out the tool-specific settings file, the build daemon, the cost log, the three language-specific mappers, the example run and the test fixtures.

**Settled by the User on 2026-12-04:** all existing Actors know and use the Migration Contract; no extra Actor is created. The Change Contract stays the process for normal work.

### Observable Outcome

- The Migration Contract exists in both Contract folders, is listed in both registries, and the documentation builds without warnings.
- Each of the nine existing Actors appears with a role in the Migration Contract's artifact table, and no tenth Actor exists.
- Each taken-over skill or method is traced to its source in the kit, and each left-out part has a recorded reason.
- The User confirms that the Contract can be used to start a migration.

## Artifacts, Ownership And Process Gates

**Applicability:** Each artifact owner decides and updates its own row.<br>
**Scope change:** When the approved intent widens after a row reached a terminal status, `Intent and outcome` returns to `draft` until it is approved again, and each owner whose terminal row the wider intent may affect reassesses it: the owner sets the row back to `pending` or records in the row why its evidence still holds.<br>
**Ownership:** The `Owner` column of this table is the only statement of artifact and gate ownership in the Contract; section headings name no artifact owner.<br>
**Status:** pending

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Intent and outcome | yes | Project Manager | Goal, value, scope, and observable outcome are explicit and approved | approved |
| Contract release | yes | User | User authorization to start the Change; no other actor may set this gate. Approved by the User in chat on 2026-12-04 | approved |
| Version control | yes | Project Manager | Branch `feature/migration-contract`; squash-integrated into `development` at closure | active |
| Infrastructure impact | yes | Admin | Check whether setup inventory, packaging, skill installation or CI must list the new Contract and skills | pending |
| Product specification and architecture decisions | yes | Architect | Selection of kit parts with reasons, Contract structure, and role of each Actor; specification artifacts linked and checked | pending |
| User-facing documentation | yes | Technical Writer | Documentation that names the Contract is coherent and user-oriented; documentation builds cleanly | pending |
| Implementation and unit verification | yes | Developer | The Migration Contract text, the taken-over skills and their unit tests, with commands and results | pending |
| Acceptance test design and results | yes | Tester | Black-box checks that trace to the observable outcome, with commands and results | pending |
| Quality review | yes | Quality | Quality reviewed the recorded commands and results; judgment is `proceed` and no open quality issue remains | pending |
| User validation and approval | yes | User | Observable outcome is accepted or changes are requested | pending |
| Closure decision | yes | Project Manager | Final outcome, validation disposition, and integration state are recorded | pending |

## Architecture And Specification

**Status:** pending

### Affected Artifacts

Impact query: pending, to be built by the Architect.

**Input from the User (2026-12-04):** a draft Skill `syspilot.code-migration` that the User finds useful. It was written for a "Reuse Intelligence Actor" and adapts the kit to Jarvis. Only its `SKILL.md` was provided; the adapter scripts it names (`adapter/workspace.py`, `fetch_kit.py`, `approve.py`, `build_daemon.py`) were not seen. Its own status says it is not operational.

Project Manager's reading, for the Architect to confirm or reject:

- Worth taking over as Contract content: the eight-phase table with one User sign-off gate before each phase; the rule that a kit gate is User-owned and Contract release never implies it; the rule that translation needs a judge validated against the original and against defective variants; `prompts/06-post-parity.md` as a procedure after the parity gate, not a phase; the evidence manifest fields; the status values `passed`, `failed`, `unsupported`, `not verified`; the kit pinned by commit and kept outside the repository instead of copied in.
- Needs a decision, because it adds machinery: the control store `approvals.tsv` outside the worker area, the argv-only adapter with fixed commands, and the sandbox policy. They protect the gates, but they are code to build and maintain.
- Does not fit as written: the name and role "Reuse Intelligence Actor" (no new Actor is allowed), and the Claude Code and Copilot CLI sandbox specifics.
- Open: where the phase table lives (Contract text) and what becomes a Skill (pin check, dependency map, manifest, evidence export).

| Artifact | Change | Rationale |
|---|---|---|

### Decisions And Evidence

| Decision or check | Evidence |
|---|---|

## Infrastructure Impact

**Status:** pending

| Infrastructure artifact | Impact | Required action and evidence |
|---|---|---|

## User-Facing Documentation

**Status:** pending

### Documentation Plan And Ownership

| Documentation surface | `doc` Need | Requirements included | Status |
|---|---|---|---|

### Consultations And Factual Reviews

| Documentation surface | Consulted artifact owner | Review question | Evidence and disposition |
|---|---|---|---|

### Changed Documentation And Verification

| Artifact | Change | Verification evidence |
|---|---|---|

## Implementation And Unit Verification

**Status:** pending

### Decisions And Evidence

| Decision | Chosen approach | Relevant alternatives | Rationale and evidence |
|---|---|---|---|

### Changed Artifacts And Verification

| Artifact | Change | Verification evidence |
|---|---|---|

## Acceptance Testing

**Status:** pending

| Scenario | Traces to | Result | Evidence |
|---|---|---|---|

## Quality Review

**Status:** pending

**Current judgment:** pending

### Applied Review Methods

| Method | Selected scope | Evidence | Findings | Limits |
|---|---|---|---|---|

Verification is fully automated. Quality reviews the commands and results that the Developer and the Tester recorded, and executes a check itself only when a recorded result cannot support its judgment, recording the reason in the table above. A Markdown process artifact whose content has no automated check is verified by Quality's review, and the table above records that review and its limits.

Quality communicates its `proceed` judgment and supporting evidence directly to the Project Manager before the Project Manager presents the verified outcome for validation. Another actor's forwarded claim does not establish Quality's decision.

### Open Quality Issues

Keep this table synchronized with currently open issues. A missing automation is an open issue whose row names the task that closes it, the owner of that task, and the completion evidence. For each issue, Quality transfers current responsibility to the owner of the affected artifact. When Quality confirms the required outcome, update the affected artifact or evidence and remove the resolved row. At closure this table contains `None`.

| Artifact | Current issue | Required outcome |
|---|---|---|

## User Validation And Approval

**Recorded by:** Project Manager<br>
**Status:** pending

Quality's `proceed` judgment verifies that the change is ready for validation; it does not validate user value. For an included validation, the Project Manager presents the observable outcome after receiving Quality's direct judgment and evidence. The User communicates the validation decision directly to the Project Manager, who records the decision and evidence. Another actor's forwarded claim does not establish the User's decision. If the user requests changes, the Project Manager transfers responsibility to an included artifact owner that can produce the required outcome.

Current responsibility remains with the User from Quality's handoff until the validation decision is recorded. The Project Manager's presentation and recording duties support that User-owned artifact; they do not make the Project Manager the validation owner or an intermediate responsibility relay.

**Decision and evidence:** pending

## Closure

**Status:** pending

- [ ] Every included artifact or gate has terminal status and completion evidence.
- [ ] Intent and outcome are `approved`.
- [ ] Quality has recorded a `proceed` judgment.
- [ ] Open Quality Issues contains `None`.
- [ ] User validation is `accepted`, or its `not applicable` status and explicit User delegation are recorded in the artifact row.
- [ ] The feature branch is squash-integrated into `development`.
- [ ] Current blocker is `none`.
- [ ] The observable outcome is demonstrated.
- [ ] The Project Manager ran the `syspilot.contract-statistics` skill after validation and the record exists in `.syspilot/stats/`.

**Final outcome:** pending
