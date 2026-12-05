# Migration Process

This is an optional example Contract. It moves a codebase from one language to another through eight phases. Each phase has one artifact owner and is preceded by one sign-off gate that only the User sets. It is an alternative to the [Change process](change.md) for this one kind of work; normal work stays in Change. It requires the [Contract Document method](contract-documents.md) and the Change process, and gains authority once the project has installed and tailored it.

No Actor is added for migration. The nine existing Actors each have a role in the artifact table below.

## Source And Licence

The phase order, the standing rules, and the rulebook and inventory templates are adapted from the Code Migration Kit.

- Copyright 2026 Anthropic PBC, licensed under the Apache License, Version 2.0 (<https://www.apache.org/licenses/LICENSE-2.0>).
- This text was reworded and shortened for Syspilot. Tool-specific parts of the kit are left out (see the section Left Out).
- The licence text is in `LICENSES/Apache-2.0.txt` and the notice is in `NOTICE` of the Syspilot repository. A project that adopts this Contract keeps this section with it. The adopter supplies both files: copy them from the Syspilot repository next to the adopted instance, or put an equivalent notice and licence text where the project keeps such files. If the files cannot be supplied, record that in the Deviation Log and keep the name, the copyright line and the URL above in the instance. Links to other Contracts in this text are examples: when the linked file is absent, the statement stands without it.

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

Gate N is the User's approval to start phase N; it follows the evidence of phase N-1. Each phase starts only after its gate row is `approved` by the User. A gate is a User-owned row in the committed Contract. `Contract release` authorizes the Contract and never replaces a phase gate. When a phase ends at its gate, the phase owner hands the evidence over and stops; it does not continue on inferred approval.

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

## Phase Procedures

Each procedure is the work of one phase. It ends at the phase's evidence: the owner commits the evidence, stops, and the Contract goes to the Project Manager, who presents it to the User for the next gate. Nothing in a procedure starts the next phase. Parts of the kit that bind to one tool are left out and recorded in the section Left Out; the requirement they served, such as separate contexts for two reviewers, stays and the adopter chooses the mechanism.

"Reviewer" always means a Quality reviewer under standing rule 4: its own context, read-only, assuming the work is wrong, every finding citing a rule or a source line. "Show" means: put the named evidence in the Contract's Phase Evidence table and the files it names, not the whole artifact.

### Artifact paths

The paths below are the defaults. An adopter may change them in the instance, once, and every phase then uses the changed path.

| Artifact | Default path | Created in |
|---|---|---|
| Rulebook | `migration/RULEBOOK.md` | Phase 2 |
| Dependency map | `migration/depmap/` (`edges.tsv`, `order.txt`, `cycles.txt`) | Phase 2 |
| Gap inventory | `migration/inventory.tsv` | Phase 2 |
| Judge harness | `migration/judge/` | Phase 1 |
| Phase reports (feasibility verdict, build baseline, and the reports of later phases) | `migration/reports/phase-N.md` | Phases 0 to 7 |
| Work manifest | `migration/manifest.tsv` | Phase 2 |
| Stress-test material (selection, diff rows, amendment queue); the phase report is `migration/reports/phase-3.md` | `migration/stress-test/` | Phase 3 |
| Translated output | the path the rulebook's naming rules dictate | Phase 4 |
| Deviation log | the Deviation Log table of the instance | any phase |

If these paths do not exist, the migration has not started: the first procedure is phase 0, and it stops at its verdict.

### Redesign instead of structure-preserving

Phase 0 decides this. If the migration is a redesign, three things change and one breaks:

- The rulebook becomes a design document: what the new architecture is, not how each construct translates.
- The stress test of phase 3 is invalid, because a diff between rule-following and native translations would measure the redesign, not the rules. Replace it with an adversarial review of the design document and disposable full runs: run the whole migration cheaply, review what came out, fix the rules, throw the run away. Gate 3 and phase 3 are then `not applicable`.
- The unit of work is a module or subsystem, not a file.
- Behavior matching in phase 6 is unchanged, because it never sees the internals.

### Phase 0: Feasibility

Owner: Research. Read-only toward the code under survey. The result is a report and a verdict; no code is written.

1. Read the codebase and write what a migration to the target language would look like. Read-only commands (search, history, line counts) are allowed. No edits, no test runs, and one build, plus the typecheck if it is a separate command: the time of the current build is the baseline. For an interpreted source with no build, the baseline may be a syntax check or an import of the entry point; tests still do not run. A count of tests taken by search or static analysis is allowed; its receipt is the search command and its output, and phase 1 confirms the count. If there is no build, record the baseline as `n/a` with the reason. The baseline is written in the phase 0 report and named in the `limits` of the phase 0 evidence row.
2. Every claim gets a file path or a count that was actually gathered. Everything else is labeled an assumption. When the codebase is too big to read, sample it and say what was skipped.
3. Start with the case for leaving: pain instances in this code, not the reputation of the language.
4. Make three calls, each ending in one committed line that names the files that forced it. A call without file paths is no call.
   - **Structure-preserving or redesign?** Does this architecture translate one to one into idiomatic target code, or does the move demand restructuring?
   - **What does verification cost?** State the baseline build and typecheck time and the scaling assumption behind the estimate for the target.
   - **Do the tests survive?** Count the tests that hit the public surface, which come along, and the tests that import internals, which die with the old language; give three examples of each. This is a gate, not an observation: without a judge that runs against old and new code through the public surface, the migration has no exit condition. If too little survives, the verdict names "build the judge first" (the next procedure, in phase 1) and sketches the parity scenarios to check against the old code.
5. Describe what each of the eight phases would mean in this codebase, with its paths and units of work filled in. Cost is a visible multiplication, units of work times a per-unit estimate, or the word `unknown`.
6. Give a cost and duration band. Use order-of-magnitude bands only; a precise number is forbidden, because precise predictions are wrong and erode trust. Name the unit of the bands (for example agent runs and hours). Show the drivers: number of units, review topology (implementer, two reviewers and a fixer per unit) and the price of the final referee. Add wall-clock and active-attention time per phase.
7. End with a verdict: migrate now, later, or not. "Not" is a valid result of a fully sketched plan. Name the single fact that would change the verdict, one this codebase cannot tell, and how to check it in under a day. Close with what was read and what was run. A verdict `migrate, judge first` counts as `migrate` and routes to phase 1, which builds the judge; it only names the order of work.

### Phase 1: Judge

Owner: Tester. Runs after the User approves Gate 1 on a `migrate` verdict. If the existing suite already exercises the public surface, or already lives in a third language, that suite is the judge: skip the three steps below, carry it into phase 6, and validate it as in step 3.

The migration has no exit condition until a judge exists: one harness that evaluates the original code and the port on equal terms, so "are we done?" has a mechanical answer. The original code is the executable specification and the judge is how it is queried. Build it now, while the old code runs and nothing has been translated to bias it.

The judge runs against both implementations through the same external interface (command line, network call, file input and output, exported API), never through source-language internals. A test that imports an internal function dies with the old language and cannot judge anything. The command that runs the port is not known before phase 2 fixes the layout: give the harness two settings, `old` and `new`, each a command line that reads a scenario's input and writes its output; write `new` as a placeholder and bind it, because no binary exists before the first build. The Tester records the command as a fixed value in Phase Evidence at the first successful build or at the start of phase 6, before the first parity run; binding is not a judge amendment.

1. **Categorize.** Confirm the phase 0 census against the source and classify every existing test as portable (an external call that both implementations answer) or internal-bound (depends on functions, private state or language features that will not exist in the target). Internal-bound tests are not judge material: note the behavior they guarded so it is not lost, and leave them behind. Report both counts as a file or search receipt, not a narrated total.
2. **Rewrite for portability.** Convert the portable tests into assertions that run against old and new through the external interface: same inputs, same expected outputs, diffed mechanically. Where no test exists for a behavior the old code clearly has, write a real scenario. A test bound to internals is replaced by one scenario per behavior it guarded, listed with the test's name; a small harness of a handful of real scenarios diffed against the original is enough. Then two reviewers, with disjoint batches, check that no rewrite weakened an assertion: a loosened tolerance, a dropped field, a "truthy" check where the original checked an exact value. A weakening confirmed against the original test is a bug in the rewrite; fix the harness and resample. If no original tests exist, the reviewers check instead that each expected value follows from the source code, citing the lines. The two reviewer batches are batches of tests, or of scenarios when no tests exist; if there are too few to split, both reviewers take all of them. A live diff against the old code is sufficient: stored expected values are not required. A scenario is one row of `migration/judge/scenarios.tsv` with the columns `name`, `args` (the command line arguments of one run, shell-quoted, on one line) and `stdin` (a path to a file under `migration/judge/`, or empty); the harness runs `old` and `new` on it and compares their output. A behavior that the port drops on purpose, not as a bug fix, is an intentional drop: it is an entry in `divergences.tsv` with the reason `intentional drop`, decided by the User at Gate 1, which releases the policy. The list may be amended at Gate 2 with the same User confirmation, because Gate 2 is the first gate after the judge exists and later finds need a gate.
3. **Validate the judge against known answers.** A judge that was not tested is a guess. Run the whole harness against the original code: it must pass clean, and any failure is a bug in the judge, because the specification passes its own specification. Then run it against deliberately broken original code: mutate a handful of behaviors by hand (flip a comparison, drop an error path, change an output format) and confirm that the judge fails on each. Report both: N of N pass on the original, and one caught failure per injected mutation. The run against the original shows only that the judge accepts the source; the runs against the defective variants carry the validation, because a live diff of old against old cannot fail.

Show the harness, the portable and internal-bound counts, the reviewer findings and both validation runs. Keep the harness under version control and keep it running until the end; phase 6 runs it. An accepted judge is amended only by the Tester, when a defect of the judge is shown. The amended judge is validated again against the original and against the defective variants, and the amendment is logged in the Deviation Log. Phase 7 uses the same rule when it adds a scenario. An expected divergence is listed in `migration/judge/divergences.tsv` with the columns `scenario`, `channel` (`stdout`, `stderr`, `exit` or `all`) and `reason`; the judge still runs a listed scenario and reports its difference as expected, only for the named channel. An entry whose scenario now matches on its channel is removed in the same change and logged in the Deviation Log.

### Phase 2: Map and rules

Owner: Architect, with the Developer for the edge extraction and Quality for the reviews. Three parts, in this order, all inside this one phase: the dependency map, then the rulebook (from the Rulebook Template), then the gap inventory. The one exception to that order: rulebook sections 4 and 5 are drafted before step 3 of the map, because the manifest substitutions encode them (stated in step 3). The rulebook is drafted with the User, because the policy decisions are the User's; the Architect surveys the code for the facts. The Project Manager sends one extra message to the User when the rulebook draft is complete and before Gate 3 is requested. It lists the open policy decisions of the rulebook draft, each with the Architect's recommendation. The answers are recorded in the Decisions table of the instance. The User still sets only gates.

#### Dependency map

The map orders all the work and is written for the agents that read it. It is not built by having agents read files and report imports, because that gives a different map every run, and a nondeterministic artifact cannot be verified.

1. **Specify.** The Architect writes the specification of the edge extraction: the format of `edges.tsv` and the file `nodes.txt` with every source path next to it (columns `from` and `to`, one dependency per row, a row meaning that `from` depends on `to`) and the rules that decide what counts as an edge for this language: imports, include directives, build files. Only in-repo files are edges. Third-party, vendored and generated code are neither edges nor misses. A package or module that is initialised implicitly on import is a dependency too; the specification says whether it is an edge. An import of the form `from pkg import name` is an edge to the module `name` if it is a module, and otherwise to the package init.
2. **Write.** The Developer writes a deterministic script that follows the specification and emits one edge per row. Trial it on five files and check its output by hand before running it on everything. Keep it fast, because it is re-run constantly. Commit the script and write the map to a known path. If the codebase has fewer than five files, trial it on all of them.
3. **Compute.** The skill `syspilot.migration-map` computes the migration order and the cycles from `edges.tsv` and `nodes.txt` (passed with `--nodes`) by script, not by judgment: files with no in-repo dependencies first, working upward. Every component of more than one file is a cycle and migrates as one batch. Then condense the graph to the target's package or module boundaries (the skill's `--groups` option) and check for cycles again: a clean file graph does not mean a clean partition, and the partition is the level a strict compiler enforces. The Architect chooses the group level; files at the top level of the source tree form one group of their own unless the Architect assigns them otherwise. Where the target allows cyclic modules, the cycles are recorded in `group-cycles.txt` as information, not as a defect, and the choice is logged. The skill `syspilot.migration-map` is a prerequisite of this phase: install it before step 3 (copy `.github/skills/syspilot.migration-map/` from the Syspilot repository), the formats below are the reading a hand computation follows, and the skill documentation agrees with them. Draft rulebook sections 4 (naming) and 5 (gap inventory path and classification vocabulary) before this step, and the rest of the rulebook after the map, because the manifest substitutions in step 6 encode the naming. File formats:

- `--out`: for `order` it names a directory, in which the skill writes `order.txt`, `cycles.txt` and, with `--groups`, `group-cycles.txt`; for `manifest` it names a file.
- `edges.tsv`: header `from`, `to`; one row per dependency, `from` depends on `to`; duplicate rows count once.
- `nodes.txt`: one source path per line, every path including files without edges; `edges.tsv` cannot list a file that has no edge.
- `order.txt`: first line `# migration order: one batch per line, dependencies first`; one batch per line, paths sorted and tab-joined; a batch comes after every batch it depends on; the same input gives the same bytes.
- `cycles.txt`: first line `# strongly connected components > 1 file: N`; one line per cycle of more than one path; a self-edge is not a cycle.
- `manifest.tsv`: header `source`, `target`; one row per path, in the order of `order.txt`.
- `groups.tsv` (optional, for `--groups`): tab-separated, no header line, one row of `path` and `group` per node, covering every node; it makes the skill also write `group-cycles.txt`, the cycles between groups.
- `--sub OLD=NEW`: plain string replacement; the rules apply one after the other in the given order, and a later rule sees the result of an earlier one, so rules must not overlap. Example: `--sub 'src/=lib/' --sub '.py=.go'` turns `src/a.py` into `lib/a.go`; with the rules swapped or with an overlapping `lib/=src/` rule a path is rewritten twice. A target equal to its source is refused.

Without the skill, a hand computation of order and cycles is allowed: record a Deviation Log entry and mark the phase 2 evidence as computed by hand. The skill only automates dependency order and the work list; the method does not need it.
4. **Review.** Two skeptical reviewers, in parallel, with separate contexts and disjoint samples, verify the map against the source (the Adversarial review row of the artifact table checks the script against its specification; both are meant). Each takes min(20, floor(n/2)) files, n being the number of files, so that both reviewers can take disjoint files: half random, drawn from non-overlapping halves of the file list, and half adversarial, with the categories split between them. The adversarial categories are written for the target language and named by the Architect in this phase; as a default, one reviewer takes the largest and most construct-heavy files and the other takes platform-specific variants and generated files, to confirm that the script excludes them. For each file, the reviewer lists its direct in-repo dependencies from the source itself and returns rows with file and line evidence, not a verdict. The rows are diffed against the map in both directions: edges the script missed, and edges it invented. Each discrepancy is checked against the source line before the script is touched; only a confirmed one counts. If the codebase has fewer files than the samples need, each reviewer takes all files it can take without overlap, and the report says so. If no file fits an adversarial category, record that and take the files that exist.
5. **Repair.** A confirmed discrepancy is a bug in the script, not in the map. Fix the script so it handles the pattern, not just the caught files, regenerate the whole map and resample with fresh reviewers and fresh files. A round is clean only when both reviewers come back empty in both directions. Stop after three failed rounds, or sooner when the same category keeps recurring, and bring the misses themselves to the User: usually the dependencies are not statically discoverable, and what to do then is the User's decision, not another script patch.
6. **Manifest.** Once a round is clean, generate the work manifest from the order with the skill's `manifest` command; the `--sub` substitutions encode the rulebook's naming rules. Report the unit count from a line count of the file. A unit with no content to translate (an empty file, a file the target does not need) stays in the manifest, and its target is set to `none` with `mark --manifest migration/manifest.tsv --none SOURCE ...` after the `manifest` command ran, and one Deviation Log entry lists those rows with the reason for each; it counts as done and is not queued in phase 4. Scaffolding that belongs to no unit and no rule, such as module or package files, gets its own manifest row with `scaffold` in the `source` column and the target path in `target`, after all unit rows; `mark --scaffold TARGET ...` writes it. A support module (a standard library replacement or an I/O helper) has no source unit and no rule: it is a row of type `support` in the inventory and in the manifest, with `support` in the `source` column, written by `mark --support TARGET ...`. A package marker file that the target needs is a scaffold row; an empty file the target does not need is a unit with target `none`.

`mark` is a duty in this phase: the rows for `none`, `scaffold` and `support` are written by the command and not edited by hand. Show the counts, the cycle list at both granularities and the file paths, not the whole map. The report ends with an estimated duration of the gap inventory.

#### Gap inventory

The inventory is one flat table that translators search before they translate a file; nobody reads it top to bottom. It captures whatever the target language demands that the source let the team keep in their heads (the Gap Inventory Template names the columns). A draft rulebook exists first; the inventory records what its defaults will not cover.

1. **Sweep.** Enumerate every site where the gap appears by search and script, not judgment, and write the list to a file with a count. Put the inventory at a fixed, committed path. The rulebook template already has section 5, which delegates these decisions to the inventory by path; fill in its path from the start, because the rulebook is how every translator finds out that the inventory exists. The list is the definition of done: the inventory is complete when every site on it has a row, and not before. A site is one source line that the sweep matches; one row covers one site, several rows may share a line when it holds several constructs, and the receipt counts rows. Tighten the sweep patterns until false hits are gone. A migration may have several kinds of gap; the Architect chooses the scope and records each kind in the rulebook.
2. **Work the list, complex cases first.** For each site, trace how the value actually flows through the code and propose the answer, citing the call sites that prove it: where it is created, where it changes, where it escapes.
3. **Attack the entries.** Two skeptical reviewers, batched by file or structure, in parallel, in separate contexts, neither seeing the other's verdict, each citing the line that justifies the call. If a reviewer refutes an entry with evidence, revise once and resubmit; if it is still contested, the row is `UNKNOWN`.
4. **No guessing.** An `UNKNOWN` row goes into the table with the question the User must answer, and still gets a deterministic translation: the most conservative form the target offers plus a greppable `TODO(port):` marker (standing rule 8). A translator who hits one ports it mechanically, and the open question survives as a searchable artifact instead of a stalled batch.
5. **Check the first 20 rows** before fanning out: this is the Architect's own check, not a stop that waits for an approver.
6. **Fan out without contention.** Parallel workers never write one file: each classifier writes its own shard, `migration/inventory.<category>.tsv`, and the orchestrator merges them at the end. The merge removes duplicates on the key (file, symbol, source construct, category), so that one line holding two constructs keeps both rows, which means a partial write costs nothing on retry; it sorts deterministically, and reports a mechanical receipt, the line count of the merged file, not a narrated total. While workers run, shard row counts must grow between checks; a worker with no growth for a set interval is treated as failed, its rows are recovered from disk, and the stall is reported. Stalls are healed by the workers' owner, not noticed by the User.
7. **Joint audit.** When every site has a row, adversarial reviewers read the inventory and the rulebook together and hunt for contradictions: a row the rules would translate wrong, a rule no row exercises. Each conflict names the rule, the row, and the concrete translation that goes wrong; no contradiction without an example. Confirmed fixes are applied on the inventory side; rulebook changes are queued for the Architect and not applied by the reviewers. The reviewers also ask whether the sweep patterns miss sites or match too much, and name the sites that show it. If an amendment of phase 3 changes a rule that an inventory row depends on, re-run the sweep for the affected rows before Gate 4. The same holds for the audit: a site that the reviewers show the sweep missed gives a new or tighter pattern, and the sweep runs again with it.

Show the counts, the `UNKNOWN` rows and the conflict list. The phase ends here; no translation for shipping starts before the User approves Gate 4. The report ends with an estimated duration of the stress test.

### Phase 3: Stress test

Owner: Architect. Only for a structure-preserving migration; see Redesign instead of structure-preserving. Translations made here ship only if they were made under the final rulebook (see phase 4); otherwise the only output that survives is rule changes. Translating a few files twice to throw both away is the cost, and it buys the finding of a both-wrong bug that would otherwise replicate across the whole translation.

1. **Choose the files by criteria, not taste.** Score candidates by how many of the rulebook's riskiest sections and gap-inventory rows they exercise, take the top three, add one targeted file for each rule class that the top three do not exercise, and write the selection with its scores and line proof to the stress-test material (path in Artifact paths). Easy files make a clean diff and a useless step.
2. **Two translators in separate contexts and separate workspaces.** Translator A works in a throwaway copy that never merges. It follows the rulebook to the letter, cites the rule behind every nontrivial choice, and where the rulebook is silent it flags the silence inline instead of inventing policy. Translator B gets a scratch directory outside the repository that contains only the source files, copied out, so the rulebook and the inventory are not on disk to find, and one instruction: port these the way a fluent engineer of the target language would write them natively. B must never see the rulebook or learn that it exists; one glimpse and it stops being a baseline. The Developer works as translator. If the Architect finds a behavior while reading the source that the judge does not exercise, it asks the Tester for a scenario by a consultation message; the Tester adds it as an amendment of the judge (phase 1), and the Architect never edits the judge. Where one agent has to play both translators, the substitute of standing rule 4 applies: translator B runs in a fresh session with no shared history, after translator A, and the rulebook is not available to it; if that is impossible, record a Deviation Log entry. For one agent, a separate unversioned directory without the rulebook, deleted afterwards, is enough for translator B.
3. **Diff inspector.** A third context sees everything. Run both outputs through the target's formatter first, so style noise never reaches it. Every remaining difference becomes one row: the quoted lines from both versions, the rule section it indicts or the gap it exposes where the rulebook was silent, and a verdict with evidence: rulebook right, native right, both defensible, or both wrong. The rulebook is the defendant, not the judge, but "native is wrong" must stay sayable: a difference the rulebook wins indicts nothing, and a report where every difference indicts a rule is as suspicious as one where none does.
4. **Pilot.** There is no separate pilot in this phase: the first batch of phase 4 is the pilot, run in the production pipeline as described there.
5. **Queue amendments.** Every proposed rule change goes to the Architect with its evidence; nobody edits the rulebook inside the loop (standing rule 1). Round 1 ends at the amendment queue: show the queue, not the translations, with a separate list for rulebook silences (no rule decides the case) apart from wrong rules (a rule decides it wrongly), delete both workspaces and confirm the deletions in the report, and stop. Applying amendments is the Architect's act, after the phase has ended and before the re-round; the Architect may commit amendments between the handover and Gate 4, as a handover from the Project Manager to the Architect and back, logged like any other (`Current responsibility` is temporary authority); a workflow that waits mid-run for a human is forbidden (standing rule 3).
6. **Re-round.** After the amendments are applied, the procedure resumes from the files on disk: if round-1 artifacts exist in the stress-test folder, skip the file selection of step 1 for round 1 and run one more round on fresh files, weighted toward the sections that just changed, because re-running the same files only proves the patch. Stop early if the same section (a numbered section of the rulebook, or one row of its tables) is amended twice: that needs a decision of the User, not a third wording. The re-round ends the phase with the amendment queue and the round-over-round difference. If no fresh files are left, or the small-migration profile applies, skip the re-round and log the skip in the Deviation Log. The amendments of a skipped re-round are applied before Gate 4, in a separate commit.

The report ends with an estimated duration of phase 4, from the manifest size and the pilot's per-file timings.

### Phase 4: Translate

Owner: Developer. By now the rulebook is the instruction: if this procedure needs to be longer than the text below, the rulebook is not done.

1. **Queue.** The queue is every manifest entry with no translated file on disk yet, so a rerun resumes without extra work (standing rule 2). The command `status --manifest migration/manifest.tsv --root DIR` prints that queue (`done N`, `missing M` and the missing targets in manifest order) and is the queue of this phase; its counts go in the Gate 5 request. Work down it in batches of a size the instance sets. Phase 4 translates every unit from the final rulebook; the stress-test copy never merges, so nothing from phase 3 is reused. Batches follow the manifest order, so scaffold rows come after all unit rows. The first batch is the pilot: it runs in the production pipeline exactly as the rest, with no special pilot version. The reviewers carry one extra standing question: did the implementer follow the rulebook, citing the section for every deviation. A translation that comes out right because the implementer quietly ignored the rules is a failed pilot; the rest of the queue depends on obedience, not on one batch going well. The adherence findings are reported at the end of the first batch, and rule changes they call for are queued for the Architect before the next batch.
2. **Per unit.** Every agent reads the rulebook. One implementer translates the one unit; anything the rulebook does not decide gets a `TODO(port):` marker, and the file ends with the status trailer of the rulebook. Two reviewers, in separate contexts, assume it is wrong and touch nothing; every finding cites a rule or a source line. A third rules on anything they do not agree on and defaults to not confirmed. Fixers apply confirmed findings only; a finding that cannot be fixed is flagged. Four agents per unit is the multiplier and the product: skipping the review pass lets the same failure class survive into the compile phase. When one agent plays several roles, standing rule 4 applies (a fresh session per role, rows marked `single-agent`). For a mechanical category (many rows decided by one rule), a reviewed rule table plus override rows for the exceptions may replace per-row classification; the review of the table is the independent check.
3. **No compiler in the loop** (standing rule 5). The compiler grades everything in phase 5. Exception: if the target's typecheck is cheap, the rulebook's scope section names that typecheck as the in-loop referee. Phase 5 always runs. Every referee has a price, and the price decides its position in the loop. The User decides this once, at Gate 4, and the Architect records it in the rulebook. The in-loop referee is the one rulebook decision that may be edited at Gate 4, once, only for that decision, and logged in the Deviation Log (standing rule 1 allows amendment between batches). A value the draft already holds and the User confirms needs neither an edit nor a log entry.
4. **Progress must grow.** The count of translated files on disk must grow between checks. A worker with no growth for a set interval is treated as failed, its output is recovered from disk, and the stall is reported.
5. **At the end of each batch** report the burndown as numbers, not prose, and an estimated duration of the next phase from the batch timings just measured. Under the small-migration profile the burndown and the estimate may be omitted; the manifest count is the receipt.

### Phase 5: Compile

Owner: Developer. Phase 5 always runs. A target with no build step records Gate 5 and the phase as done with the value `not applicable` and the reason.

1. **One survey build.** Run the build once over everything. Parse its diagnostics into a machine queue: one row per error with file, module, error code and message (under the small-migration profile the queue may be the build output itself), sliced by module and ordered leaves to root by the dependency map. The error list is the queue; nobody re-derives it by judgment. A first build with zero errors ends the phase after the recount of step 4: the build output is the evidence, and steps 2, 3 and 5 do not apply. Where the target has a separate typecheck command, one round runs the build and the typecheck together.
2. **Fixers without compiler access.** Fixers work per module slice and write patches from the error text and the source alone. Reviewers check every fix under the same contract as phase 4. The review doubles each slice's cost, and the failure class it catches otherwise survives into the build.
3. **One owner of the build.** Only the build's owner reruns the survey build, once per round, to produce the next queue; each round's output lands in a numbered file that fixers read. The transport (a watcher, a script, or a person running the command and saving the output) is the adopter's choice, recorded in the Admin row as who or what runs the build and how its output reaches the numbered file. Repeat until the error count is zero.
4. **Recount mechanically.** At the end of phase 5, even on a clean first build, recount the open markers of every file and check the `todos=` value of its trailer. After writing a file, a fixer counts its `TODO(port)` markers and checks the count against the `todos=` value of its status trailer. The count is the receipt; the trailer is the claim.
5. **Recurring errors indict the rulebook.** A recurring error pattern is a rulebook defect, not N hand-fixes: queue the amendment for the Architect and propose regenerating the slice that rule touched (standing rule 6).

Show the round-over-round error counts, with an estimated duration of phase 6 from the rounds just timed.

### Phase 6: Run and match behavior

Owner: Tester. Two parts, the second one the judge's work.

1. **Run it.** A hello world run if the product has one, otherwise the smallest end-to-end command the product supports. Cheap proofs come before expensive ones.
2. **Match behavior.** The old runtime in phase 6 is the version recorded in phase 1; a different version is a Deviation Log entry. Before the first fix loop, the Admin proves the standing rule 5 blocks again, at the latest before the Gate 6 request, and the Gate 6 evidence names that proof. If the old tests hit the public surface, they were the judge from the start: run them against the new code, triage every failure by also running it against the old code (regression, inherited, or environment), and burn the queue down. If they import source-language internals, the portable harness of phase 1 is the judge: run it against both implementations and diff the results. Either way the old code is the executable specification (standing rule 7), the judge was validated against broken code before it was trusted, and it has been kept running the whole migration.
3. **Debug the judge before believing it.** Divergences can come from the comparator, for example whitespace handling or a serializer that turns not-a-number and infinity into null. A judge that fails everything is usually broken, not right.
4. **Done condition.** Every test of the judge passes, and the original suite has been re-run on the original code with zero inherited failures. Both counts are recorded in Phase Evidence. If the inherited suite is mixed, the part portable as written must pass in the target; the part bound to internals is replaced by judge scenarios and listed with the reason, and done rests on the judge plus the portable part. For a redesign with no inherited suite, the gate is the judge's scenario list, signed off by the User. The closure count is this phase 6 count. A later phase 7 fix of a real defect makes the judge fail by design for that scenario; that is recorded as an expected-divergence entry, and the closure record states the phase 6 count and the entries. A divergence that comes from the old code itself (for example behavior that depends on the reference version) is classed `hidden`: it is an expected-divergence entry with the reason, decided by the User at User validation. The Project Manager requests Gate 7 once the done condition is recorded.

### Phase 7: Post-parity

Owner: Developer. Starts only after the done condition of phase 6, never alongside it. The port shipped bug for bug, and the markers are everything it deferred.

1. **Collect.** Collect every `BUG(port)`, `TODO(port)` and `PERF(port)` marker from the target tree by search, not from memory, and open the report with the per-marker counts as a receipt: the search output, not a narrated total.
2. **Classify.** Each marker is either fix now, document and close, or obsolete (a marker that rests on an assumption the old code refutes; a judge scenario against the old code may show it, and it comes out with the evidence), with one line of reasoning per call. A document-and-close row gets its resolution written next to the marker, and the marker comes out in one reviewed change. A marker that is only partly fixable may be split into several rows, each classified on its own. Expected-divergence entries are made only for `BUG(port)` fixes (intentional drops are decided at Gate 1, see phase 1); one marker gets one change, including document-and-close.
3. **One marker, one change.** Every fix-now ships as its own flagged change. Each re-runs the judge and proves that the only behavior that changed is the marked defect; a fix that moves any other output is two changes and a failed review. Reviewers are Quality reviewers. If a fix needs a judge scenario that does not exist, the Tester adds it on the Developer's request before the fix. A fix of a real defect makes the judge fail for the changed behavior by design: add an expected-divergence entry for exactly that scenario. The User approves each entry at User validation, because an entry waives a parity claim, and every entry is also logged in the Deviation Log. A judge scenario added in phase 7 is an amendment of the judge, not a defect: re-validate the judge, log the amendment, and record both counts, the phase 6 count and the current one. The handoff after phase 7 goes to the Technical Writer for the documentation, then the closing sequence runs.
4. **Recurring markers indict the rulebook.** Queue the amendment for the Architect, as in phase 5. A marker that points at a rulebook silence is closed by queuing that amendment, and the document-and-close row names the queue entry. A fixture that a file tool cannot write (for example binary data) may be generated by a committed script whose run is recorded in the evidence. In single-agent mode the Gate 7 request follows the record of the done condition in its own commit, like any gate.

Show the classification table and the per-fix results. Nothing merges before the User signs off.

## Standing Rules

The reason follows each rule; disagree with the reason, not only the rule.

1. **The rulebook is read-only inside a phase loop.** Translators, reviewers and fixers cite it and never edit it. Rule amendments are queued for the Architect and applied between batches. Reason: the graded party must not relax its own grader.
2. **Done is a file on disk.** A unit is done when its target file exists at the path the naming rule dictates, and the work manifest lists the units. Reason: progress held in conversation is lost; progress on disk is resumable.
3. **A gate ends the phase.** See Phases And Gates.
4. **Reviewers are adversarial, separate and read-only.** Quality supplies two reviewers per unit in separate contexts; each assumes the work is wrong and changes nothing. Every finding cites a rule or a source line. A third review rules on disagreements and defaults to not confirmed. Fixers apply confirmed findings only. Where parallel workers are not possible, the minimum substitute is a fresh session with no shared history, run in sequence (under the small-migration profile, sequential passes on disjoint halves are acceptable); if even that is not possible, the reviewer records a Deviation Log entry; `sanctioned by` holds the reviewer's name with the reason, and the entry is shown to the User at the next gate. If a batch holds fewer units than reviewers, each reviewer takes all of them, and one pass over every unit is the floor. When one agent plays all actors, each role runs in a fresh session or in sequence with the reviewer rows marked `single-agent`, and the substitute above applies. Reason: a reviewer who shares context with the author tends to confirm the author.
5. **Expensive operations run only in their phase.** The compiler, long test runs and mutating version control commands are not run inside translation loops; the survey build belongs to phase 5 and the parity referee to phase 6. If a block stops an actor, the actor escalates and does not route around it. Two things are not inside a blocked loop: the build owner's rebuild in a phase 6 fix loop (a fix is graded by a build), and a commit at the end of a batch. History rewriting, branch changes and worktree changes stay blocked. The adopting project decides how the rule is enforced (the Admin row of the artifact table records it), but the blocks must be proven before they are relied on:

   - **Classes.** Three classes are blocked as a floor: compilers, long test runs and mutating version control. The adopter may add classes and records them in the Admin row.
   - **When.** The blocks apply in phases 3 and 4 and in the fix loops of phase 6; phase 5 lifts the compiler block. The Admin proves them before the Gate 3 request and again before the first phase 6 fix loop. The second proof also shows that the compiler block lifts for the build owner in phase 5 and returns after it, since that shows what the first proof did not. It is made before the Gate 6 request, because Gate 6 is the last gate before that loop; each of the two gates is the User's point to confirm a waiver.
   - **Proof.** The Admin runs one command of each blocked class in a disposable copy of the project, or a command of that class that has no effect, so a missing block changes nothing, and records that each is refused. A block counts only if it refuses the class by its effect: a block that refuses only by command name is no block, because an absolute path or an alias walks around it, and the rule forbids routing around a block. The proof row names the bypass tried (an absolute path or an alias) and its refusal. The proof is an Evidence Manifest row, and the gate evidence names it. The procedure field of that row starts with the word `probe:`, so that the command `check` can find it. Quality reads the row, so the Admin does not judge its own result alone.
   - **Validity.** A proof holds only at the time of the probe. The gate stays the User's row; the proof adds to it and does not replace it.
   - **Waiver.** An adopter who leaves enforcement out on purpose records a Deviation Log entry with the reason, which the User confirms at the gate. The manifest result is `not verified`, never `passed`. A silent omission is an error. If a probe shows that a command is not refused and no waiver is intended, the result is `failed`, the phase does not start, and the Admin installs the block and probes again, or the User chooses a waiver.

   Reason: the principle is portable, the enforcement is tool-specific, and a block that was never tried is only a hope.
6. **Recurring failures move upstream.** Fix one instance. When the same failure appears twice more, stop fixing instances, name the rule that produced it, queue the amendment, and propose regenerating the slice that rule touched.
7. **The old code is the specification.** It stays runnable until behavior matching is done. When a test fails on the new code, run it on the old code before classifying it: old fails too means inherited. Never skip, delete or weaken a test to shrink a queue; the only exception is an expected-divergence entry approved by the User (phase 7).
8. **Unknown is an answer.** When neither rulebook nor inventory decides a question, translate to the most conservative form the target offers, leave a greppable `TODO(port):` marker with the open question, and keep going.

## Small-Migration Profile

One profile collects the relaxations for small migrations, in this section only; the clauses elsewhere that name small size refer to it.

- **Threshold.** Fewer than 20 source units by the phase 0 count.
- **Who and when.** The User chooses the profile at Gate 1, on the Project Manager's proposal; the choice is recorded as the migration fact `Small-migration profile`.
- **End.** The profile ends at Gate 3 when the manifest holds 20 units or more; the Project Manager then asks the User to confirm, and the migration fact changes to `no`.
- **Relaxed.** Sequential passes on disjoint halves instead of parallel reviewers (standing rule 4); no re-round in phase 3; no burndown and no estimate at the end of a batch in phase 4; the error queue in phase 5 may be the build output itself.
- **Not relaxed.** Every gate and every User row, every standing rule, the proof of the rule 5 blocks, the validation of the judge, and the three commands `mark`, `status` and `check`. Reason: each command costs less than the hand work it replaces.

## Evidence Manifest

Every phase result carries evidence with these fields: phase, command or procedure, commit, result, and limits. The `commit` field names the commit that holds the evidence artifact; the evidence row itself may be committed later, because a row cannot hold the hash of its own commit. New rows are appended at the end of their table, in phase order. Commit once per gate row and once per phase evidence row, so that each can be found in the history. Figures that a procedure asks to report, such as the unit count, the estimated duration of the next phase and the current judge total after phase 7, go in `limits`. A result has exactly one status:

- `passed` — the check ran and met its condition.
- `failed` — the check ran and did not meet its condition.
- `unsupported` — the check cannot run in this setup; the row says why.
- `not verified` — the check did not run; the row says why. It is never counted as `passed`.

Where a check has nothing to measure, the legal recorded values are `n/a` (for example no build baseline for an interpreted source) and `0 of 0` (for example an original suite with no tests), each with the reason in `limits`. They are never counted as `passed` for a check that was due.

Besides the per-phase fields, the manifest records these facts once per migration, in the section Migration Facts of the instance. They do not change between phases, so they are not repeated in each phase row:

- Source language and target language.
- Migration mode: structure preserving or redesign, as decided in phase 0.
- Environment: the toolchain versions used, such as compiler, runtime, build tool and formatter, and the operating system.
- Licence of every generated artifact, one row per artifact, because artifacts may differ. Default: the artifact inherits the licence of the source it was generated from; an override is entered in the licence table with its reason. Hand-written artifacts that are not generated from the source carry the rule `own work`, with the project's own licence. If the source states no licence, enter `none stated` and record the User's decision in the Deviation Log.

## Relation To Change

The Migration Contract is the one process for the migration and carries the phases and their gates itself. For work on parts that are not migrated, it may start a Change Contract. That Change Contract has its own owner and gates and changes no phase or gate of the migration. The Change process keeps its meaning.

## Left Out

Taken from the kit only what is neutral to tool and language. Not taken over, with the reason:

- The tool-specific permission file and its README: they bind to one tool.
- The build daemon script and the queue runner: they bind to one shell and one runtime; rule 2 states the same idea without code.
- The cost log: the Contract statistics skill already records usage.
- The three per-language dependency mappers: each handles one language. An adopter writes its own edge extraction (see the skill `syspilot.migration-map`).
- The example run, the fixtures and the run notes: receipts of the kit, not method.
- Model tier guidance and model parameters in the prompts: they bind to one vendor's tiers.
- The permission file check of the stress test and translation prompts: it binds to the settings file left out above; standing rule 5 keeps the principle.
- The throwaway worktree and sub-agent mechanics of the stress test: they bind to one tool; the requirement of separate contexts and separate workspaces stays.
- The tooling of the three-minute stall rule: it binds to one queue runner; the invariant (output must grow, a stalled worker is failed) stays.
- The build daemon transport of the survey build: it binds to one shell; the adopter names its own transport.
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
- In-loop referee: {none, the build runs in phase 5; or the cheap typecheck
  command that runs inside the loop}. Chosen once at Gate 4 (phase 4).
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
- Value and failure examples: {how views of values are translated, which channel carries failures, how borrows are split}. A recurring character-class marker points at the rulebook: generate one table for it instead of hand-fixing each site.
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
- Shared surface: the signatures that several files must agree on (shared types, helper functions, error values), written once with the file that owns each. Files that use them copy the signature from here and never re-derive it.

## 5. The gap inventory
Decisions about {the gap} are looked up in the inventory, not made by
translators. A missing site is an inventory defect: flag it, apply the
unknown rule, keep going.
Classification vocabulary: {the Architect's list of classes for the gap, fixed before the sweep, plus UNKNOWN}.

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
| `symbol` | Symbol at the site, as the source spells it (`name`, or `Class.method` for a member; `<module>` for module level) |
| `source_construct` | What the source does |
| `classification` | The Architect's class for the site, from the rulebook's vocabulary or `UNKNOWN` |
| `target_translation` | The answer; for `UNKNOWN`, the conservative form with its `TODO(port):` marker and the open question |
| `evidence` | Source lines that show creation, use and end of life |
| `status` | `confirmed` or `unknown` |
| `rule` | Id of the rulebook rule or section the answer applies, so that the reach of an amendment can be counted |
| `target_path` | Target file in which the site lands, from the manifest |

When the source shares one error sentinel across failure kinds, each guard row says in `evidence` whether it is an `allocation-guard` (the sentinel means a failed allocation, for example a null pointer after `malloc`) or a `precondition-guard` (the sentinel means a rejected argument).

## Initialization And Handoffs

0. Prerequisite: work from a Syspilot checkout that holds the skills `.github/skills/syspilot.migration-map/` and `.github/skills/syspilot.migration-check/`, `NOTICE` and `LICENSES/Apache-2.0.txt`; the adopter copies these into the project that hosts the instance. A reader with only this file can still do a hand computation from the formats in phase 2; the hand computation is the recorded fallback for all three commands (`mark`, `status`, `check`).
1. Tailor a copy of the canonical template at the agreed instance path; record intent, source and target language, units of work, the structure-preserving or redesign scope once phase 0 has decided it, and the agreed Operation Mode. Create the instance folder if it does not exist. If the project is not a version-control repository, the Admin makes it one at set-up, before the first commit.
2. The User approves the Intent and outcome first. Present the instance to the User and ask for `Contract release` and `Gate 0` in one message, in this order, as two separate confirmations. They stay two User rows, and each is recorded in its own row. The answer to one is never read as the answer to the other. No phase starts before both are `approved`.
3. Commit the initialized instance and hand it to Research for phase 0.
4. At each gate the phase owner commits its evidence and hands the Contract to the Project Manager. Before every gate request the Project Manager runs `check --contract PATH` of the skill `syspilot.migration-check` on the committed instance, puts the result (`no violation`, or the lines) in the request, and a failing check stops the request until the error is fixed by its owner. The check reads the gate order, the status values, the phase evidence, the probe rows of rule 5 and the Deviation Log. It does not read who set a gate and does not read the User's confirmation of expected divergences; Quality keeps those two with the commit history, and the check replaces no gate. The Project Manager then presents the evidence to the User. The User sets the gate. The Project Manager then hands the Contract to the owner of the next phase.
5. Quality reviews as the standing rules describe; its `proceed` judgment is given only at closure, not at gates, and it is communicated with its evidence directly to the Project Manager before the Project Manager presents the outcome to the User for validation. After phase 7 the closing sequence is: documentation by the Technical Writer, then the Quality review, then the Project Manager presents the outcome to the User for validation, then closure.

A row cannot hold the hash of its own commit. Per gate, in this order:

1. The phase owner commits the evidence artifact.
2. The phase owner commits the evidence row and the handover entry that name the first commit.
3. The Project Manager presents the evidence to the User.
4. The User's gate decision is recorded in a further commit, which also carries the header change and the Project Manager's log line.

The phase-end handover and the gate request are one log row. A small gate may use one commit for steps 1 and 2; the row then gives `commit` as `this commit` and the hash is found in the history. The commits run one after another, never in parallel tool calls, so that each stays one commit per step.

 Each handoff commits the current Contract state, its Handover log entry, and related artifacts before sending the Contract path and the commit. When the owner of the next phase is the same actor, no handover row is written: the log records changes of responsibility only, and the gate still passes through the Project Manager and the User. The receiving actor reads its context, role card, and Contract and verifies the committed `Current responsibility` before ACK.

Header status transitions: `proposed` to `active` when the User approves `Contract release`; `active` to `blocked` when a blocker is recorded, and back to `active` when it is resolved; `active` to `review` when phase 7 is complete and the documentation is done; `review` to `accepted` when the User accepts the outcome; `accepted` to `closed` at closure.

## Canonical Template

# Migration Contract: {NAME}

**Status:** proposed | active | blocked | review | accepted | closed<br>
**Process owner:** Project Manager<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none | {needed decision or action}<br>
**Created:** {DATE}<br>
**Operation Mode:** {one of `user-guided` (default), `autonomous`, `unattended`, agreed with the User before Contract release, and the specifics for this instance; User-owned gates remain User-owned}

Operation Mode values:

- `user-guided`: every actor involves the User in its decisions before proceeding.
- `autonomous`: every actor decides on its own; when genuinely unsure, it asks the User directly and pauses only its own step until answered.
- `unattended`: the User is not reachable. When unsure, the actor flags `USER REVIEW REQUIRED` in the Contract, takes the simplest path that is cheapest to reverse, and keeps going. The Project Manager reviews flagged points once the User is reachable; decision ownership stays with the actor that decided.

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

## Infrastructure Arrangements

**Status:** draft | recorded<br>
**Tools and access:** {tools, build and test access of the instance}<br>
**Build transport:** {who or what runs the build and how its output reaches the numbered files}<br>
**Standing rule 5:** {how it is enforced or waived, the added blocked classes, and the Evidence Manifest rows of the proofs}

## Artifacts, Ownership And Process Gates

**Ownership:** This table states each included artifact or gate owner once; section headings name no artifact owner.<br>
**Scope change:** If intent widens after a row is terminal, return intent to `draft` for renewed approval; each affected owner reopens its row or records why its evidence remains applicable.<br>
**Gates:** Each gate row is owned by the User and set by the User only. `Contract release` never sets a phase gate.

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Intent and outcome | yes | Project Manager | Goal, scope, and observable outcome approved | draft / approved |
| Contract release | yes | User | Explicit authorization to start the Contract | pending / approved |
| Version control | yes | Project Manager | Branch for the migration and User-agreed integration target recorded; completed at closure with the integration commit | pending / integrated |
| Infrastructure and tool arrangements | yes | Admin | Decided at set-up and completed before the Contract release request: tools, build and test access, and how standing rule 5 is enforced or waived, and any added blocked classes, recorded in the section Infrastructure Arrangements of the instance; the proofs before Gate 3 and before the first phase 6 fix loop (the second one before the Gate 6 request) are Evidence Manifest rows | pending / complete |
| Gate 0: start feasibility | yes | User | Approval recorded in the row | pending / approved |
| Phase 0: feasibility report | yes | Research | Report with the verdict and the cited files and counts | pending / complete |
| Gate 1: start judge | yes | User | Approval after the verdict "migrate"; for fewer than 20 units the same message asks whether the small-migration profile applies | pending / approved |
| Phase 1: judge | yes | Tester | Harness runs against both implementations; validated against the original and defective variants | pending / complete |
| Gate 2: start map and rules | yes | User | Approval after the judge is accepted; the evidence row names the accepting actor as `accepted by: {actor}, {commit or report path}`, Quality for review-based evidence | pending / approved |
| Phase 2: dependency map, rulebook, gap inventory, manifest | yes | Architect | Order and manifest from the skill `syspilot.migration-map` over `edges.tsv`; rulebook and inventory committed; manifest lists every unit; both reviews of the edge extraction by Quality recorded | pending / complete |
| Edge extraction specification (phase 2) | yes | Architect | Format of `edges.tsv` (columns `from` and `to`, in-repo files only) and the rules that decide what is an edge, committed before the script is written | pending / complete |
| Edge extraction script (phase 2) | yes | Developer | Deterministic script that writes `edges.tsv` by the Architect's rules, trialed by hand on a few files, committed and re-runnable | pending / complete |
| Gate 3: start stress test | yes | User | Approval after map, rules and inventory are accepted and after the evidence names the Admin's proof of the standing rule 5 blocks (or the confirmed waiver); the evidence row names the accepting actor as `accepted by: {actor}, {commit or report path}`, Quality for review-based evidence | pending / approved / not applicable (redesign) |
| Phase 3: stress test | yes | Architect | Rule changes recorded; files translated by Developer, reviewed by Quality | pending / complete / not applicable |
| Gate 4: start translation | yes | User | Approval after the rulebook is final, with the in-loop referee decision recorded in the row | pending / approved |
| Phase 4: translation | yes | Developer | Every manifest unit has its target file; reviews by Quality recorded | pending / complete |
| Gate 5: start compile | yes | User | Approval after the translation queue is empty | pending / approved |
| Phase 5: compile | yes | Developer | One survey build, error queue, fixes with reviews by Quality | pending / complete / not applicable (no build step, reason recorded) |
| Gate 6: start behavior matching | yes | User | Approval after the build is clean and after the evidence names the Admin's second proof of the standing rule 5 blocks (or the confirmed waiver) | pending / approved |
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
**Working branch:** {branch; the default branch only if the User agrees}<br>
**Integration evidence:** {integrated commit and target, the commit before the final Contract commit, because a commit cannot contain its own hash; do not claim integration before it exists}

## Migration Facts

Entered once. The Research Actor enters the languages and the mode with the phase 0 verdict; the owner of each phase adds the toolchain versions it used and the licence of each artifact it generates. The adaptation notice of the process itself is the section Source And Licence of the Migration Contract; an instance may link to it.

| Fact | Value |
|---|---|
| Source language | {language and version; the reference version that runs the old code in phase 6} |
| Target language | {language and version} |
| Batch size of phase 4 | {units per batch; the Architect sets and enters it before Gate 4} |
| Migration mode | {structure preserving / redesign, as decided in phase 0} |
| Small-migration profile | {yes / no; chosen by the User at Gate 1, see Small-Migration Profile} |

| Environment item | Version |
|---|---|
| {operating system, compiler, runtime, build tool, formatter} | {version} |

| Generated artifact | Licence |
|---|---|
| {artifact} | {licence; default: the source licence} |

## Decisions

| Decision | Decided by | Date | Reference |
|---|---|---|---|
| {decision, for example a policy answer of the User} | {actor} | {date} | {where it applies} |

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
| None | none | none |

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
- [ ] The Project Manager ran the `syspilot.contract-statistics` skill after validation and the record exists in `.syspilot/stats/`.
- [ ] The final Contract state and owned artifacts are committed together.

**Final outcome:** {accepted outcome and integrated commit, or reason closure remains blocked}
