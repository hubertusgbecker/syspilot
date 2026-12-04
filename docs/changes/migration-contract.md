# Change Contract: migration-contract

**Status:** closed<br>
**Process owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none<br>
**Created:** 2026-12-04<br>
- **Operation Mode**: user-guided

## Handover log

Owned by: Project Manager

The handing-over actor appends one line as the last act before handing over, in the same commit that changes `Current responsibility`, taking `Date` as `YYYY-MM-DD` and `Time` as `HH:MM` in 24-hour local time from the system clock at that moment. The note states what the owner did and the facts that change the next owner's situation; evidence stays in the owner's section and remaining work in the open rows. The handover goes to the next actor that follows from the logical flow of the Change. The log explains transitions; the header stays authoritative.

| Date | Time | From | To | Note |
|--|--|--|--|--|
| 2026-12-04 | 21:20 | Project Manager | Architect | Intent approved and Contract release approved by the User; operation mode user-guided. Open: Architect selects kit parts and builds the impact query; input is the Project Manager's proposal in Scope and the skill review below. |
| 2026-12-04 | 22:17 | Architect | Admin | Kit selection, impact dispositions and decisions 1-10 recorded; User settled license, enforcement and Change relation. The new requirement and user story are not yet written (Developer). Admin: setup.md row and packaging of the Apache notice. |
| 2026-12-04 | 22:18 | Admin | Developer | Setup row for Migration added to `docs/Syspilot Contracts/setup.md`; CI, release scripts and skill installation need no change. Open: Apache-2.0 notice wording in `migration.md` and the skill files, and whether the User wants a licence copy (see Infrastructure Impact). |
| 2026-12-04 | 22:30 | Developer | Technical Writer | Migration Contract (both copies), registries, NOTICE, licence copy, `syspilot.migration-map` with tests, and the three Contract-listing tests are done; the licence copy was the User's choice. Full suite shows the same 12 failures as the base commit (contract-statistics, tracked `.syspilot` files). Open: readings listed in the Implementation section. |
| 2026-12-04 | 22:50 | Technical Writer | Tester | Migration is named in methodology, customization and upgrade; the four `doc` Needs include `SYSP_REQ_MIGRATION_CONTRACT`; the five other doc surfaces need no change. Docs build passes with `-W`. |
| 2026-12-04 | 22:55 | Tester | Quality | 47 acceptance and map tests pass, no defect found; no new failure in the full suite (12 known). One stale test expectation fixed. Check `_4` against the kit is yours. |
| 2026-12-04 | 23:10 | Quality | Architect | Review done; one open issue: the Architecture section holds an orphan sentence fragment (see Open Quality Issues). Everything else holds. |
| 2026-12-04 | 23:30 | Project Manager | Developer | User read the result and requested changes: close two gaps in both copies of `migration.md` (edge-extraction ownership; one message with two confirmations for `Contract release` and `Gate 0`). Details in User Validation And Approval. Then Quality re-reviews and the Project Manager presents again. |
| 2026-12-04 | 22:52 | Developer | Quality | Both gaps closed in both copies of `migration.md` (still identical): edge extraction has an Architect row (specification) and a Developer row (script), and Quality's two skeptical reviews cover it; the start asks `Contract release` and `Gate 0` in one message as two confirmations. Strict build clean; suite shows the same 12 base failures; Tester's `test_acceptance_migration_contract` passes (41). Open: Quality re-review. |
| 2026-12-04 | 22:35 | Architect | Quality | Orphan fragment fixed: the "Input from the User" lead-in is restored; the Open Quality Issues table is cleared. |
| 2026-12-04 | 22:45 | Quality | Project Manager | Fix confirmed in ddc675e; judgment `proceed`, no open quality issue. Open: present the outcome to the User for validation. |
| 2026-12-04 | 22:58 | Quality | Project Manager | Re-review of eeb4101 done; judgment stays `proceed`, no open quality issue. Open: present the outcome to the User again. |
| 2026-12-04 | 23:50 | Project Manager | Architect | Second User validation: changes requested. New decision: phase procedures live in the Contract itself (reason in User Validation And Approval). Open: record the decision, check the source mapping against the kit, then Developer writes the Phase Procedures section; Tester and Quality follow. |
| 2026-12-04 | 22:56 | Architect | Developer | Decisions 11 and 12 recorded; source mapping checked against the kit file, table in Decisions And Evidence. Open: Developer writes Phase Procedures and the source table in both copies of migration.md. |
| 2026-12-04 | 23:00 | Developer | Tester | Phase Procedures (phases 0 to 7) and the source mapping table are in both copies of `migration.md`; Left Out extended. Two Tester checks conflict with the table (see Implementation section); the rest of the suite shows the 12 known failures. Open: adjust those checks, verify, then Quality. |
| 2026-12-04 | 23:10 | Tester | Quality | Phase Procedures verified: 48 tests pass, strict build passes, full suite only the 12 known failures. Two checks adjusted (left-out names allowed in the source mapping; kit file names ignored by the generic-values check). |
| 2026-12-04 | 23:20 | Quality | Developer | Review of 2aae653 done: two open issues in the Phase Procedures of `migration.md` (see Open Quality Issues); the rest holds. Open: fix both in both copies, then back to Quality. |
| 2026-12-04 | 23:35 | Quality | Project Manager | Both issues fixed in 1a6d229 and re-read; judgment `proceed`, no open quality issue. Open: present the outcome to the User again. |
| 2026-12-04 | 23:12 | Developer | Quality | Both Quality issues fixed in both copies (identical): no gate inside a phase (Phase 2, 3, 4, 6 reworded to the one gate per phase), and the kit-run anecdotes are replaced by neutral statements. Tests (71) and strict docs build pass. Open: re-review. |
| 2026-12-04 | 00:10 | Project Manager | Developer | User accepted at 2e21e0c with one condition: move the loose bullet under the source table into the licence list, in both copies. Then hand back to the Project Manager for closure; no new validation. |
| 2026-12-04 | 23:10 | Developer | Project Manager | Condition of the third validation done: the loose licence bullet is now in the Source And Licence list above the table, in both copies (identical). 145 migration and setup tests and the strict docs build pass. Open: closure. |
| 2026-12-04 | 00:25 | Developer | Project Manager | Condition met in 7b62dd0, tests pass. Closure done; PR #2 is squash-merged into `development`. |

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
**Status:** complete

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Intent and outcome | yes | Project Manager | Goal, value, scope, and observable outcome are explicit and approved | approved |
| Contract release | yes | User | User authorization to start the Change; no other actor may set this gate. Approved by the User in chat on 2026-12-04 | approved |
| Version control | yes | Project Manager | Branch `feature/migration-contract`; squash-integrated into `development` through PR #2 at closure | merged |
| Infrastructure impact | yes | Admin | Check whether setup inventory, packaging, skill installation or CI must list the new Contract and skills | complete |
| Product specification and architecture decisions | yes | Architect | Selection of kit parts with reasons, Contract structure, and role of each Actor; specification artifacts linked and checked | complete |
| User-facing documentation | yes | Technical Writer | Documentation that names the Contract is coherent and user-oriented; documentation builds cleanly | complete |
| Implementation and unit verification | yes | Developer | The Migration Contract text, the taken-over skills and their unit tests, with commands and results | complete |
| Acceptance test design and results | yes | Tester | Black-box checks that trace to the observable outcome, with commands and results | complete |
| Quality review | yes | Quality | Quality reviewed the recorded commands and results; judgment is `proceed` and no open quality issue remains | proceed |
| User validation and approval | yes | User | Observable outcome is accepted or changes are requested | accepted |
| Closure decision | yes | Project Manager | Final outcome, validation disposition, and integration state are recorded | complete |

## Architecture And Specification

**Status:** complete

### Affected Artifacts

Impact query (built docs, `--no-build`, depth 1, direction both): `python .github/skills/syspilot.impact-python/scripts/get_need_links.py {ID} --direction both --depth 1 --flat --no-build` for `SYSP_REQ_EXAMPLES`, `SYSP_REQ_CHANGE_CONTRACT`, `SYSP_REQ_RELEASE_CONTRACT`, `SYSP_REQ_PROCESS_MAINTENANCE`, `SYSP_REQ_CONTRACT_HANDLING`. The query lists candidates only; the dispositions below are the Architect's reading.

| Candidate | Disposition |
|---|---|
| `SYSP_REQ_EXAMPLES` | Changes: it lists the files of `docs/Example Contracts/` by name, so `migration.md` must be added to that list. |
| `SYSP_REQ_CONTRACT_DOCUMENTS`, `SYSP_REQ_CONTRACT_HANDLING` | Unchanged: the new Contract is one more process under them. A new requirement specializes `SYSP_REQ_CONTRACT_DOCUMENTS`, as `SYSP_REQ_PROCESS_MAINTENANCE` does. |
| `SYSP_REQ_CHANGE_CONTRACT` and its children | Unchanged: the Change Contract keeps its meaning. |
| `SYSP_REQ_PROCESS_MAINTENANCE`, `SYSP_REQ_RELEASE_CONTRACT` | Peers and pattern: Process Maintenance is the nearest form (optional, example-only, gains authority when installed). Not edited. |
| `SYSP_DOC_EXAMPLE_CONTRACTS`, `SYSP_DOC_METHODOLOGY`, `SYSP_DOC_CUSTOMIZATION`, `SYSP_DOC_UPGRADE` | Technical Writer decides. Text that names Process Maintenance and may need the new Contract beside it: `docs/methodology.md` line 56, `docs/customization.md` line 26, `docs/upgrade.md` line 68. |
| `docs/Syspilot Contracts/setup.md` (selection table, line 63) | Changes, Admin and Developer: the table lists each optional Contract with its file and dependencies; without a row Setup does not install the Migration Contract. Row: Migration, `migration.md`, optional, Contract Documents and Change Process. |
| `SYSP_VC_EXAMPLES_1` to `_6` | Apply to the new file (they check inventory, links and strict build of the Example Contracts); Developer and Tester confirm each one's text against the added file. |
| Tests naming `process-maintenance` | Change, Developer and Tester: `tests/test_acceptance_setup_examples.py` (lines 21, 28: file inventory and dependency map), `tests/test_acceptance_setup_feedback_2.py` (lines 32-33: selection sets), `tests/test_acceptance_adoption_feedback.py` (line 54, 102 and others). They enumerate the Example Contracts and break when `migration.md` is added; Developer and Tester decide per test whether it is extended or stays. |
| Both registries `docs/Example Contracts/index.md` and `docs/Syspilot Development Contracts/index.md` | Both get an entry (list and toctree in the development registry); `docs/Syspilot Contracts/index.md` is Syspilot's active registry and is not an install source, so it is not changed. |
| Requirements of the nine Actors | Unchanged: no role card names Change or Release; cards say "the applicable Contract" (Admin, Quality, Technical Writer) or nothing (the other six). The Actor roles are declared in the Migration Contract's artifact table, which is the single statement of ownership. |

Every ID the five queries reported, one row each (the table above gives the reasoning for the groups):

| ID | Disposition |
|---|---|
| `SYSP_REQ_EXAMPLES` | Changed (file list). |
| `SYSP_US_EXAMPLES` | Unchanged; the new user story sits beside it. |
| `SYSP_VC_EXAMPLES_1` to `SYSP_VC_EXAMPLES_6` (six IDs) | Apply to the new file; confirmed by Developer and Tester. |
| `SYSP_REQ_CONTRACT_DOCUMENTS`, `SYSP_US_CONTRACT_DOCUMENTS` | Unchanged; parents of the new requirement. |
| `SYSP_REQ_CONTRACT_HANDLING`, `SYSP_VC_CONTRACT_HANDLING_1` to `_6` (six IDs) | Unchanged; the Migration Contract inherits the shared rules. |
| `SYSP_REQ_CHANGE_CONTRACT`, `_ARTIFACTS`, `_CLOSURE`, `_DOCUMENTATION`, `_MODE`, `_START`, `_VERIFICATION`, `_VERSION_CONTROL`, `SYSP_US_CHANGE_CONTRACT`, `SYSP_VC_CHANGE_CONTRACT_1`, `_2` | Unchanged (Change Contract keeps its meaning). |
| `SYSP_REQ_RELEASE_CONTRACT`, `_AUTHORIZATION`, `_CLOSURE`, `_INVENTORY`, `_PREFLIGHT`, `_PUBLICATION`, `_RECORD`, `_RECORD_REVIEW`, `_REVALIDATION`, `_VERSION`, `SYSP_US_RELEASE_CONTRACT`, `SYSP_VC_RELEASE_CONTRACT_1` to `_5` | Unchanged; peer, only reached through `SYSP_REQ_CONTRACT_HANDLING`. |
| `SYSP_REQ_PROCESS_MAINTENANCE`, `SYSP_US_PROCESS_MAINTENANCE`, `SYSP_VC_PROCESS_MAINTENANCE_1` to `_5` | Unchanged; pattern for the new requirement. |
| `SYSP_DOC_EXAMPLE_CONTRACTS`, `SYSP_DOC_METHODOLOGY`, `SYSP_DOC_CUSTOMIZATION`, `SYSP_DOC_UPGRADE` | Technical Writer decides (see above). |
| `SYSP_DOC_CHANGE_CONTRACT`, `SYSP_DOC_BRANCHING`, `SYSP_DOC_OPERATIONS`, `SYSP_DOC_PRODUCT_MODEL`, `SYSP_DOC_EXAMPLE_ACTORS` | Reached through Change, Release or Handling; Technical Writer checks whether they list the Contract set. Architect expects no change. |

**Input from the User (2026-12-04):** a draft Skill `syspilot.code-migration` that the User finds useful. It was written for a "Reuse Intelligence Actor" and adapts the kit to Jarvis. Only its `SKILL.md` was provided; the adapter scripts it names (`adapter/workspace.py`, `fetch_kit.py`, `approve.py`, `build_daemon.py`) were not seen. Its own status says it is not operational.

Project Manager's reading, for the Architect to confirm or reject:

- Worth taking over as Contract content: the eight-phase table with one User sign-off gate before each phase; the rule that a kit gate is User-owned and Contract release never implies it; the rule that translation needs a judge validated against the original and against defective variants; `prompts/06-post-parity.md` as a procedure after the parity gate, not a phase; the evidence manifest fields; the status values `passed`, `failed`, `unsupported`, `not verified`; the kit pinned by commit and kept outside the repository instead of copied in.
- Needs a decision, because it adds machinery: the control store `approvals.tsv` outside the worker area, the argv-only adapter with fixed commands, and the sandbox policy. They protect the gates, but they are code to build and maintain.
- Does not fit as written: the name and role "Reuse Intelligence Actor" (no new Actor is allowed), and the Claude Code and Copilot CLI sandbox specifics.
- Open: where the phase table lives (Contract text) and what becomes a Skill (pin check, dependency map, manifest, evidence export).

| Artifact | Change | Rationale |
|---|---|---|
| `docs/Example Contracts/migration.md` | New | Product example, same form as Process Maintenance: optional, installs under its own name, gains authority when installed. |
| `docs/Syspilot Development Contracts/migration.md` | New | This project's copy, seeded from the example like the other four. |
| Both `index.md` registries | Add entry | Registry lists every process. |
| New requirement under `SYSP_REQ_CONTRACT_DOCUMENTS` and its user story | New | Specifies the process and its verification criteria; `realized_by` the example and the project copy. |
| `SYSP_REQ_EXAMPLES` | Edit file list | It names the files of the Example Contracts folder. |
| Skill `syspilot.migration-map` | New (see decision 3) | Order and cycles from an edge list. |
| Role cards | None | See the Actor row of the impact table. |

### Decisions And Evidence

**Decisions 1 to 7 are the Architect's; the User checked them on 2026-12-04 and found them sound. Decisions 8 to 10 are settled by the User.** Every rule below states its reason; disagree with the reason, not only the rule.

| Decision or check | Evidence |
|---|---|
| 1. The Migration Contract is one Contract text in two copies, not a skill. The method is a sequence of gates with owners and evidence, which is what a Contract holds. A skill orchestrating the phases would duplicate Contract Handling and give one Actor a second authority. | Kit `skill/SKILL.md` (routing table) restates README steps; the User's draft `syspilot.code-migration` adds a "Reuse Intelligence Actor", which the User's settled rule excludes. |
| 2. Taken over as Contract text: eight phases, each with one User-owned sign-off gate before it (feasibility, judge, map and rules, stress test, translate, compile, run and match behavior, post-parity); the standing rules 1, 3, 4, 6, 7, 8 of kit `AGENTS.md`; rulebook and gap-inventory templates; deviation log; evidence manifest and status values `passed`, `failed`, `unsupported`, `not verified` (from the User's draft). Reason: each is tool- and language-neutral and gives a checkable artifact or a gate. | Kit `README.md` six steps; `templates/RULEBOOK.md`; `templates/inventory.tsv`; `prompts/00`-`06`. |
| 3. One new skill, `syspilot.migration-map`: reads `edges.tsv` (`from`, `to`), writes `order.txt` and `cycles.txt` (strongly connected components, dependencies first) and the `source`/`target` manifest from naming rules. Reason: this part is the same for every language and is deterministic, which the kit demands. Edge extraction (parsing imports) is not in the skill: it is per language, so each migration writes its own, checked by the two skeptic reviewers of prompt 01. | Kit `scripts/depmap_*` share the `edges.tsv`/`order.txt`/`cycles.txt` contract; `scripts/make_manifest.py` is stdlib-only and generic. Fixtures show the formats (`fixtures/python/expected_*`). |
| 4. Left out, with reasons: `templates/settings.json` and README (Claude Code permission file: tool-specific); `build_daemon.sh` (shell and tool-specific transport for Step 4); `queue_runner.mjs` (Node, and a unit is done when its target file exists, which a Contract row states without code); `cost-log.tsv` (the Contract statistics skill already records usage); the three `depmap_*` mappers (one language each); `examples/`, `fixtures/`, `RUN-NOTES.md` (examples and receipts of the kit, not method); model-tier guidance (binds to one vendor's tiers). | Kit file list. |
| 5. Gate ownership: a kit gate is User-owned, and Contract release never implies it (from the User's draft). Reason: the kit's rule 3 ends the workflow at each gate, and release only authorizes the Contract. The artifact table gives each phase one owner and one gate row. | Draft `SKILL.md` as quoted by the Project Manager; kit rule 3. |
| 6. Banned operations (kit rule 5) become a recorded rule in the Contract: the expensive referee runs only at its phase, and a block is escalated, not bypassed. The enforcement mechanism is left to the adopter. Reason: the principle is portable, the settings file is not. | Kit `AGENTS.md` rule 5. |
| 7. Roles in the artifact table (proposal): Project Manager initiates, runs gates and closure; Research feasibility report; Architect rulebook, map and gap inventory, and the decision on redesign versus structure-preserving; Developer translation and compile; Tester judge, parity referee and behavior matching; Quality the adversarial reviewers (read-only, separate from the Developer); Technical Writer user documentation of the migrated code; Admin infrastructure, tool and sandbox arrangements; Release only when the migrated product ships. | Nine existing role cards; kit rules 3, 4. |
| 8. *Settled by the User on 2026-12-04:* the kit is Apache-2.0 (script headers: Copyright 2026 Anthropic PBC) and this repository is MIT. Text and templates taken over carry the source and the Apache-2.0 notice in the Contract files (NOTICE). Developer writes the wording; Admin checks packaging keeps it. | `LICENSE` (MIT); kit `LICENSE`, script headers. |
| 9. *Settled by the User on 2026-12-04:* the draft's control store `approvals.tsv`, argv-only adapter and sandbox policy are left out of this Change. Reasons: code enforcement is its own maintenance burden; the adapter scripts were not seen, so they cannot be reviewed; the sandbox details are tool-specific. A gate is a User-owned row in the committed Contract; only the User sets a kit gate, and Contract release never replaces it. Enforcement can be added later as a separate Change. | User answer in chat; draft summary in this Contract. |
| 10. *Settled by the User on 2026-12-04:* the Migration Contract is the one process for the migration and carries the phases and their gates itself. For work on parts that are not migrated it may start a Change Contract. The relation is written in the Migration Contract: that Change Contract has its own owner and gates and changes no phase or gate of the migration. The Change Contract keeps its meaning. Reason: one owner of the migration gates, and normal work does not need to wait for or alter them. | User answer in chat. |
| 11. *Settled by the User on 2026-12-04 (second validation):* the phase procedures live in `migration.md` itself, in a section `Phase Procedures` below the phase table and gates, one heading per phase. Reason: the Contract is the one checklist the Actors read, and a procedure kept in a companion document can drift from the phase table it serves. The procedures are the kit's prompts 00 to 06 including 00b, reworded and neutral to tool and language. Architect's reading of the scope: each procedure keeps the kit's decisions and stop rules, and drops only the tool-bound mechanism, with its reason recorded under Left Out (see decision 12). The section may be long; the phase table and gates stay first. | Second validation text in User Validation And Approval; kit `prompts/00` to `06`. |
| 12. Source mapping, checked by the Architect against the kit file on 2026-12-04. Result: every kit file is accounted for in the table below; the delivered `migration.md` has no such table yet (it lists sources in prose and misses files), so the Developer adds it to the section `Source And Licence` of both copies. The table cites kit paths (for example `prompts/03-stress-test.md`), never the packed kit file. | See table below. |

**Source mapping (Architect's check, for the Developer to carry into `migration.md`).** Columns in the delivered table: kit file, status, where it lands or why it is left out.

| Kit file | Status | Lands in, or reason |
|---|---|---|
| `README.md` | Taken over | Phase table and gates; Phase Procedures; "If you're redesigning" (redesign changes the rulebook and drops the bake-off); "When you don't need this kit" (incremental adoption needs no Contract) as applicability. Left out: quick-start steps (tool installation), provenance and status notes, cost and rate-limit note (token plans are vendor-bound), contributing. |
| `CLAUDE.md` and `AGENTS.md` | Taken over | Same text for two tools; Standing Rules 1, 3, 4, 6, 7, 8; rule 5 as the recorded principle only. "Where things live" becomes the artifact paths in the Phase Procedures. Left out: the tool-specific enforcement text and model-tier guidance (vendor tiers); the documentation and branch workflow (Syspilot's own Change and Version control rows apply). |
| Standing rule 2 (queues live on disk) | Taken over | Standing Rule 2; its code (`queue_runner.mjs`) is left out. |
| Standing rule 5 (banned operations) | Taken over as principle | Standing Rule 5; the settings file that enforces it is left out. |
| `skill/SKILL.md` | Taken over | Routing becomes the phase order and gates; the judge-before-Step-1 rule; the "redesign makes the bake-off invalid" check; constant behaviors (burndown as numbers, a failure seen three times is a rule bug, "don't migrate" is a valid verdict). Left out: install path placeholders and the instruction to have the human install the tool settings file (tool-bound). |
| `prompts/00-feasibility.md` | Taken over | Phase 0 procedure: the case for leaving; the three calls (structure-preserving or redesign, cost of verification, do the tests survive), each naming the files that forced it; cost as a band, never a number; verdict migrate, later or not, with the one fact that would change it. Left out: the model plan section (vendor tiers) and the cost-log line (statistics skill). |
| `prompts/00b-judge-setup.md` | Taken over | Phase 1 procedure: categorize portable versus internal-bound tests; rewrite for portability with two adversarial reviewers checking that no assertion was weakened; validate against the original (must pass) and against deliberately broken code (must fail). |
| `prompts/01-dependency-map.md` | Taken over | Phase 2 procedure: deterministic edge extraction (Architect specifies `edges.tsv`, Developer writes, Quality reviews), order and cycles by the skill, check at the target's package level, two skeptical reviewers with half random and half adversarial samples, stop after three failed rounds, manifest by the skill. Left out: the three per-language mappers. |
| `prompts/02-gap-inventory.md` | Taken over | Phase 2 procedure: sweep by script first, first 20 rows shown before fan-out, two skeptic reviewers, UNKNOWN rows with a conservative translation and marker, shards merged with a line-count receipt, joint audit of inventory against rulebook. Left out: the three-minute stall rule's tooling (the invariant is kept: output must grow). |
| `prompts/03-stress-test.md` | Taken over | Phase 3 procedure: files chosen by score; two translators, one with the rulebook and one without ever seeing it; diff inspector; pilot run with the production pipeline; amendments queued for the Architect; stop when the same section is amended twice. Left out: the check and installation of the tool permission file, the throwaway worktree and sub-agent mechanics, and model assignment. Separation of the two translators stays as a requirement; only the mechanism is left to the adopter. |
| `prompts/04-translation-kickoff.md` | Taken over | Phase 4 procedure: queue is every manifest entry without a target file; batches; one implementer, two reviewers, a third on disagreement, fixers on confirmed findings; no compiler inside the loop; status trailer; progress must grow. Left out: permission file check, model parameters. |
| `prompts/05-survey-build.md` | Taken over | Phase 5 procedure: one survey build, errors as a queue by module leaves to root, fixers without build access, trailer-versus-marker recount, recurring pattern is a rule indictment. Left out: the build daemon transport (shell-bound; the adopter names its own transport). |
| `prompts/06-post-parity.md` | Taken over | Phase 7 procedure: collect markers by grep with counts as receipt, classify fix now or document and close, one marker one change, parity re-run proves only the marked behavior changed. Phase 6 (run, then match behavior) comes from `README.md` steps 5 and 6. |
| `templates/RULEBOOK.md`, `templates/inventory.tsv` | Taken over | Rulebook Template and Gap Inventory Template (already present). |
| `templates/settings.json`, `templates/settings.README.md` | Left out | Tool permission file. |
| `scripts/*` (`depmap_*`, `queue_runner.mjs`, `build_daemon.sh`) | Left out | One language or one runtime or shell each; `make_manifest.py` is replaced by the skill `syspilot.migration-map`. |
| `fixtures/`, `examples/`, `RUN-NOTES.md`, `LICENSE`, `.gitignore` | Left out | Receipts and test data of the kit; the licence is carried by `NOTICE` and `LICENSES/`. |

Heading rule: the procedure headings follow the phase table, phases 0 to 7, with prompt 00b under phase 1 and prompts 01 and 02 under phase 2. Reason: the Tester's check, that every phase row has a procedure heading, then needs no second list.

## Infrastructure Impact

**Status:** complete

Checked against the infrastructure itself, not only the Needs: `.github/workflows/release.yml`, `scripts/`, `docs/Syspilot Contracts/setup.md`, `.github/skills/`, `tests/`, and the repository root.

| Infrastructure artifact | Impact | Required action and evidence |
|---|---|---|
| `docs/Syspilot Contracts/setup.md`, Contract Selection table | Changed | Without a row Setup does not offer the Migration Contract. Row added: Migration, `migration.md`, optional, requires Contract Documents and Change Process (as Process Maintenance). No other place in setup.md names a Contract file: the inventory rows copy "the files named by the Contract selection", so they need no edit. |
| `.github/workflows/release.yml`, `scripts/check_release_*.py` | No impact | The release is the tagged source tree; no job or script lists Contract files or skills by name. Two jobs run `docs/test_docs_build.py` and `unittest discover -s tests`, so the new Contract is covered by the strict docs build and by the tests the Developer extends. |
| Skill installation (`.github/skills/`, Setup job "Syspilot skills") | No impact | Setup copies the whole directory additively, so `syspilot.migration-map` installs without a Setup edit. It copies files whole, so licence headers inside the skill travel with it. `tests/test_skill_configuration.py` lists skills by name; the Developer adds the new skill there. |
| Packaging of the Apache-2.0 notice | Open decision, Developer with the User | There is no package and no NOTICE file: a project receives the Contract only as one seeded copy of `migration.md` (identical to its source, verified by Setup) and the skill directory. The notice therefore travels only if it is inside those files, as decision 8 says. The kit has no NOTICE file (checked in the kit's file list), so Apache-2.0 section 4(d) adds nothing. Section 4(a) asks that a recipient gets a copy of the licence: a source line and a link in the Contract may not be enough. Admin finding, not a legal opinion: put the copyright line, the Apache-2.0 name and the licence URL in `migration.md` and in each skill file derived from the kit; the User decides whether a licence copy must be added. Repository `LICENSE` stays MIT and is not edited. |
| Setup record check of the notice | No impact | A seeded copy is verified byte-identical to its source, so a notice inside `migration.md` is kept by Setup. No Setup check or script change is needed. |

## User-Facing Documentation

**Status:** complete

### Documentation Plan And Ownership

| Documentation surface | `doc` Need | Requirements included | Status |
|---|---|---|---|
| `docs/methodology.md` | `SYSP_DOC_METHODOLOGY` | Added `SYSP_REQ_MIGRATION_CONTRACT` | complete |
| `docs/customization.md` | `SYSP_DOC_CUSTOMIZATION` | Added `SYSP_REQ_MIGRATION_CONTRACT` | complete |
| `docs/upgrade.md` | `SYSP_DOC_UPGRADE` | Added `SYSP_REQ_MIGRATION_CONTRACT` | complete |
| `docs/Example Contracts/index.md` | `SYSP_DOC_EXAMPLE_CONTRACTS` | Added `SYSP_REQ_MIGRATION_CONTRACT`; description names the migration example | complete |
| `docs/change-contract.md`, `docs/branching.md`, `docs/operations.md`, `docs/product-model.md`, `docs/Example Actors/index.md` | `SYSP_DOC_CHANGE_CONTRACT`, `SYSP_DOC_BRANCHING`, `SYSP_DOC_OPERATIONS`, `SYSP_DOC_PRODUCT_MODEL`, `SYSP_DOC_EXAMPLE_ACTORS` | Unchanged | none: none of them lists the optional Contract set (no mention of Process Maintenance either), as the Architect expected |

### Consultations And Factual Reviews

| Documentation surface | Consulted artifact owner | Review question | Evidence and disposition |
|---|---|---|---|
| Added text in methodology, customization, upgrade | none | The added text restates the example's own Process Definition (eight phases, one sign-off gate per phase, no added Actor, Change stays for other work) and its stated dependencies | Checked against `docs/Example Contracts/migration.md`; no discrepancy found |

### Changed Documentation And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| `docs/methodology.md` | Paragraph after the Process Maintenance example describes the Migration Process | `python3 docs/docs-build.py`: build succeeded with `-W`, sphinx-needs checks passed |
| `docs/customization.md` | Sentence names the Migration example as a second optional example | same build |
| `docs/upgrade.md` | Step 6 says Process Maintenance and Migration need the Change Process | same build |
| `docs/syspilot/documentation/index.rst` | `SYSP_REQ_MIGRATION_CONTRACT` added to the `includes` of the four `doc` Needs; Example Contracts description names the migration example | same build |

## Implementation And Unit Verification

**Status:** complete. The Architect delivered the specification in commit 4c2b1a5 (`SYSP_REQ_MIGRATION_CONTRACT`, `SYSP_REQ_MIGRATION_MAP`); `migration.md` and the skill follow its bullets.

Second validation (decisions 11 and 12): both copies of `migration.md` now have a section `Phase Procedures` (artifact paths, redesign note, then phases 0 to 7, with 00b under phase 1 and 01 and 02 under phase 2) below the phase table, and the section `Source And Licence` has the Architect's mapping table. `Left Out` lists each dropped tool-bound part with its reason. Copies are identical, the strict docs build is clean. Two Tester expectations now fail because the mapping table must cite kit paths: `test_left_out_parts_have_a_reason_and_are_not_part_of_the_example` forbids `settings.json`, `build_daemon`, `queue_runner`, `depmap_` outside Left Out, and `test_no_syspilot_specific_value_remains_in_the_contract_examples` finds `setup.md` inside `prompts/00b-judge-setup.md`. Both tests need a rule that fits the table (for example, ignore the Source And Licence section); this is the Tester's call.

Readings I made where the specification is open to two meanings; Architect and Tester confirm or correct:

- `SYSP_VC_MIGRATION_CONTRACT_3` says no other owner appears. I read it as no other Actor; the `User` owns gates, release and validation as in the Change Contract.
- `SYSP_VC_MIGRATION_CONTRACT_5` says the Contract files carry the Apache-2.0 text. I carry the name, copyright line and URL in `migration.md`, and the text itself in `LICENSES/Apache-2.0.txt` (User decision on 2026-12-04).
- `group-cycles.txt` takes "in the same form" as header `# strongly connected components > 1 group: N`.
- `migration_map.py` is written new, not copied from the kit's `make_manifest.py`, so it has no Apache header; the origin is stated in `migration.md`.

### Decisions And Evidence

| Decision | Chosen approach | Relevant alternatives | Rationale and evidence |
|---|---|---|---|
| Licence copy | `NOTICE` at repo root and `LICENSES/Apache-2.0.txt`, as the User decided | Notice inside the Contract only | The User decided on 2026-12-04. The copy was taken from the kit `LICENSE` (200 lines, ends with the kit's line `Copyright 2026 Anthropic, PBC`, kept as shipped). |
| Notice wording in `migration.md` | Section "Source And Licence": copyright line, Apache-2.0 name, URL, pointer to `LICENSES/Apache-2.0.txt` and `NOTICE` | none | Decision 8. The kit has no NOTICE file, so section 4(d) adds nothing; the Contract is reworded, not copied, so no per-file header. |
| Contract structure | Process Maintenance form: process definition, standing rules, canonical template; one gate row and one phase row per kit phase; Actor roles from decision 7 | none | Decisions 2, 5, 6, 7, 10. |

### Changed Artifacts And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| `docs/Example Contracts/migration.md`, `docs/Syspilot Development Contracts/migration.md` | New, identical | `.venv/bin/python -m sphinx -W --keep-going -b html .` in `docs/`: build succeeded, no warnings |
| Both `index.md` registries | Entry added | same build |
| `NOTICE`, `LICENSES/Apache-2.0.txt` | New | Read against the kit `LICENSE` |
| `tests/test_acceptance_setup_examples.py`, `tests/test_acceptance_setup_feedback_2.py`, `tests/test_acceptance_adoption_feedback.py` | `migration.md` added to file inventory, dependency map, selection sets; "Present" marker also for migration | `.venv/bin/python -m unittest discover -s tests`: 12 failures remain, all present before this Change (same 12 test names on the base commit; contract-statistics and tracked `.syspilot` files); one earlier failure, the Setup selection table check, now passes |
| `docs/Syspilot Contracts/setup.md` | Row added by Admin | Selection table test above passes |
| `docs/Example Contracts/migration.md` (both copies, byte-identical) | Added rulebook template, gap-inventory template, judge validation rule and the skill reference to match the requirement bullets | Strict build (`-W`) succeeded; Quality's reading confirms each bullet against the kit (VC_4, not automated) |
| `.github/skills/syspilot.migration-map/` (`SKILL.md`, `scripts/migration_map.py`) | New | `tests/test_migration_map.py`: 6 tests, OK, covering `SYSP_VC_MIGRATION_MAP_1` to `_5` |
## Acceptance Testing

**Status:** complete

| Scenario | Traces to | Result | Evidence |
|---|---|---|---|
| Contract files, registries, Setup row (`SYSP_VC_MIGRATION_CONTRACT_1`) | Both copies byte-identical; both registries list it; Setup row optional with dependencies; `sphinx -W` build succeeded | passed | `.venv/bin/python -m unittest tests.test_acceptance_migration_contract tests.test_migration_map`: 47 tests OK; `cd docs && ../.venv/bin/python -m sphinx -W --keep-going -b html .` |
| Eight phases, eight User gates, Contract release replaces none (`_2`) | Phase rows follow their gate rows in order; gate owner is User | passed | same tests |
| Nine Actors own rows, no tenth owner or role card (`_3`) | Owners are the nine Actors plus User only; role-card folders hold exactly nine cards | passed | same tests |
| Standing rules, judge validation, Change relation, templates, result values (`_4`) | Text checked by fragment; the reading against the kit is Quality's (not automated) | passed (text); reading open for Quality | same tests |
| Source, licence, left-out parts (`_5`) | Kit, licence name and URL in both copies; NOTICE and full Apache text present; no left-out artefact in the body or beside the Contract | passed | same tests |
| Migration map CLI (`SYSP_VC_MIGRATION_MAP_1` to `_5`) | Black-box runs: chain, cycle, self-edge, duplicates, nodes, groups, manifest, bad inputs leave no output; stdlib only | passed | same tests; no defect found |
| Phase Procedures (second User validation) | Every phase row 0 to 7 has a `### Phase N:` procedure heading in order | passed | `.venv/bin/python -m unittest tests.test_acceptance_migration_contract tests.test_migration_map`: 48 tests OK |
| Regression | After the Phase Procedures: left-out check now excludes the source mapping, which names kit paths on purpose; generic-values check ignores kit file names such as `00b-judge-setup.md`. Full suite: 12 failures, the same ones the Developer recorded as present before this Change (contract statistics, tracked `.syspilot` files); one stale expectation fixed (`SYSP_DOC_EXAMPLE_CONTRACTS` now includes `SYSP_REQ_MIGRATION_CONTRACT`) | passed (no new failure) | `.venv/bin/python -m unittest discover -s tests` |

Limits: the Developer's reading of `_3` (User also owns rows) is accepted. `_4` against the kit and the User's confirmation that the Contract can start a migration are not tested here.

## Quality Review

**Status:** proceed

**Current judgment:** `proceed` for 1a6d229. Contract text, Phase Procedures, skill, licence files and tests hold up against the recorded evidence; defects found in review (orphan fragment, in-phase gate wording, unsourced anecdotes) were fixed and re-read by Quality.

### Applied Review Methods

| Method | Selected scope | Evidence | Findings | Limits |
|---|---|---|---|---|
| Recorded evidence | Tester and Developer results | 47 migration tests re-run by Quality: OK; builds and full-suite counts taken from the recorded results | none | The 12 known full-suite failures were not re-run |
| Reading of `_4` against the kit | Standing rules 1-8, templates, result values vs `AGENTS.md` of the kit | Rules 1, 3, 4, 6, 7, 8 match the kit's meaning; rule 5 and rule 2 are reworded without tool parts as decided; the kit's "slow-but-passing goes in a ledger" part of rule 7 is not carried (acceptable, no ledger artifact in the Contract) | none | Only the rule text was read, not the prompts `00`-`06` |
| `syspilot.mece`, `all-type` | `SYSP_REQ_MIGRATION_CONTRACT`, `SYSP_REQ_MIGRATION_MAP` | Script findings empty; the two requirements divide the work cleanly (Contract text vs skill), no overlap or contradiction | none | `semantic-content-review-required`, `structured-coverage-data-unavailable` |
| `syspilot.trace`, depth 2, both | same two requirements | No unresolved targets; user story, acceptance criterion, ten verification criteria and four `doc` Needs resolve | none | `semantic-content-review-required` |
| Re-review after User changes (eeb4101) | Edge extraction rows, Gate 0 start in both copies of `migration.md` | Copies identical; phase table, artifact rows, first handoff and initialization step agree; two confirmations stay two User rows; 47 migration tests re-run: OK | none | Strict docs build taken from the Developer's record |
| Review of Phase Procedures (2aae653) | Added sections in both copies of `migration.md`, source mapping, test adjustments | Copies identical; 48 tests re-run: OK. Phase 0 wording checked against kit prompt 00 (faithful). Procedures read against the phase table and gate rows | Two issues, below | Procedures of phases 5 to 7 and the kit prompts read for consistency, not line by line against each prompt |
| Re-review of fixes (1a6d229) | Phase 2, 3, 4, 6, 7 wording in both copies | Copies identical; no in-phase gate left, only Gate 3 named at the end of phase 2; anecdotes removed; 48 tests re-run: OK | none | Strict docs build taken from the Developer's record |
| Coding guidelines | Changed code and tests | Rule 1: each requirement has VCs and tests; the skill names its requirement. Rule 3: the two Contract copies are byte-identical by test, not by competing text | none | |

Verification is fully automated. Quality reviews the commands and results that the Developer and the Tester recorded, and executes a check itself only when a recorded result cannot support its judgment, recording the reason in the table above. A Markdown process artifact whose content has no automated check is verified by Quality's review, and the table above records that review and its limits.

Quality communicates its `proceed` judgment and supporting evidence directly to the Project Manager before the Project Manager presents the verified outcome for validation. Another actor's forwarded claim does not establish Quality's decision.

### Open Quality Issues

Keep this table synchronized with currently open issues. A missing automation is an open issue whose row names the task that closes it, the owner of that task, and the completion evidence. For each issue, Quality transfers current responsibility to the owner of the affected artifact. When Quality confirms the required outcome, update the affected artifact or evidence and remove the resolved row. At closure this table contains `None`.

| Artifact | Current issue | Required outcome |
|---|---|---|
| None | | |

## User Validation And Approval

**Recorded by:** Project Manager<br>
**Status:** accepted

Quality's `proceed` judgment verifies that the change is ready for validation; it does not validate user value. For an included validation, the Project Manager presents the observable outcome after receiving Quality's direct judgment and evidence. The User communicates the validation decision directly to the Project Manager, who records the decision and evidence. Another actor's forwarded claim does not establish the User's decision. If the user requests changes, the Project Manager transfers responsibility to an included artifact owner that can produce the required outcome.

Current responsibility remains with the User from Quality's handoff until the validation decision is recorded. The Project Manager's presentation and recording duties support that User-owned artifact; they do not make the Project Manager the validation owner or an intermediate responsibility relay.

**Decision and evidence:** Changes requested by the User on 2026-12-04, after the Project Manager read `migration.md` and found two gaps. Both are to be fixed in both copies of `migration.md`, which stay identical:

1. Edge extraction: the Architect specifies it in phase 2 (format `edges.tsv`, rules); the Developer writes the script; Quality reviews it as one of the two skeptical reviews. This becomes a row in the artifact table with owner and evidence.
2. Start: `Contract release` and `Gate 0` stay two separate User rows. Both are asked in one message, in this order, as two separate confirmations, and both are recorded as rows. The text says so.

Everything else is accepted. The Project Manager presents the outcome again after the fix and Quality's re-review.

**Second validation, 2026-12-04, changes requested again.** Points 1 to 3 above are accepted and stay as they are. New User decision, with reason: the procedures belong in the Contract itself and not in a companion document, because the Contract is the one checklist the Actors read, and a procedure kept elsewhere can drift from the phase table it serves. To be done in one pass, in both copies of `migration.md`, which stay identical:

1. **Phase Procedures:** a section in `migration.md`, below the phase table and gates, with one heading per phase. It holds the tool- and language-neutral procedure of kit prompts 00 to 06 including 00b, reworded. At least: feasibility with three decisions (structure-preserving or redesign, cost of verification, do the tests survive), a cost band instead of a number, and a verdict of migrate, later or not; judge setup; dependency map with two skeptical reviewers; gap inventory; stress test with two translators (one with, one without the rulebook), a diff inspector, a pilot run, and a stop rule when the same section is amended twice; translation kickoff; survey build; post-parity. Tool-bound parts (`.claude/settings.json`, worktrees, sub-agent calls, model tiers) stay out, each with its reason. The section may be long; the Contract stays readable as a checklist (phase table and gates first, procedures below).
2. **Source mapping:** every kit file (`README.md`, `CLAUDE.md`/`AGENTS.md`, `skill/SKILL.md`, all prompts, standing rules 2 and 5) appears in the source table, either taken over with its kit source or under Left Out with a reason. The Architect checks this against the kit file. The delivered documents do not reference that file.
3. The sentence in Relation To Change and the leaving out of the enforcement adapter stay unchanged.
4. The Tester checks that every phase of the table has a procedure heading.

Order of work: Architect (decision and mapping check), Developer (text), Technical Writer if needed, Tester, Quality, then the Project Manager presents again.

## Closure

**Status:** closed

- [x] Every included artifact or gate has terminal status and completion evidence.
- [x] Intent and outcome are `approved`.
- [x] Quality has recorded a `proceed` judgment.
- [x] Open Quality Issues contains `None`.
- [x] User validation is `accepted`, or its `not applicable` status and explicit User delegation are recorded in the artifact row.
- [x] The feature branch is squash-integrated into `development`.
- [x] Current blocker is `none`.
- [x] The observable outcome is demonstrated.
- [x] The Project Manager ran the `syspilot.contract-statistics` skill after validation and the record exists in `.syspilot/stats/`.

**Final outcome:** Accepted by the User on 2026-12-04 (third validation, at commit 2e21e0c, with one condition). The condition is met: in commit 7b62dd0 the loose licence bullet is inside the Source And Licence list in both copies of `migration.md`; the Project Manager read both copies, they are byte-identical, and the 48 migration tests pass. The branch is squash-integrated into `development` through PR #2. The statistics record is `.syspilot/stats/migration-contract-stat.md` (local, ignored by Git).

## Third User Validation

**Decision, 2026-12-04:** accepted at commit 2e21e0c, with one condition before closure: move the loose bullet below the source table of `migration.md` (the licence text and notice sentence) into the Source And Licence list above the table, in both copies, which stay identical. No further validation gate follows; the Project Manager confirms the correction in the closure record. Basis: the Project Manager's reading of both copies and Quality's `proceed` at 2e21e0c.
