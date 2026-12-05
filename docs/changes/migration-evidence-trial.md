# Change Contract: migration-evidence-trial

**Status:** approved<br>
**Process owner:** Project Manager<br>
**Current responsibility:** Quality<br>
**Current blocker:** none<br>
**Created:** 2026-12-04<br>
- **Operation Mode**: user-guided

## Handover log

Owned by: Project Manager

The handing-over actor appends one line as the last act before handing over, in the same commit that changes `Current responsibility`, taking `Date` as `YYYY-MM-DD` and `Time` as `HH:MM` in 24-hour local time from the system clock at that moment. The note states what the owner did and the facts that change the next owner's situation; evidence stays in the owner's section and remaining work in the open rows. The handover goes to the next actor that follows from the logical flow of the Change. The log explains transitions; the header stays authoritative.

| Date | Time | From | To | Note |
|--|--|--|--|--|
| 2026-12-04 | 23:37 | Project Manager | Architect | Contract release approved by the User; operation mode user-guided. Open: impact query and Affected Artifacts; the open row about an actor that knows only the Contract is still the User's decision. |
| 2026-12-04 | 23:36 | Architect | Developer | Spec and VC 6 name the new manifest fields; Affected Artifacts dispositioned. Open: Developer adds the fields to both copies; trial fixes will need a spec check by the Architect. |
| 2026-12-04 | 23:45 | Developer | Technical Writer | Manifest fields are in both copies (identical) with a new template section `Migration Facts`; tests and strict build pass. Open: documentation surfaces that name the manifest fields; trial fixes come later. |
| 2026-12-04 | 23:55 | Technical Writer | Tester | No documentation surface names the manifest fields, so no documentation changed. Open: acceptance tests and trial runs. |
| 2026-12-04 | 23:59 | Tester | Architect | Manifest-field tests pass. Trial run 1 (Python to Go, small library, User gates stood in for) reached the end but showed 22 gaps, listed under Trial findings. Open: Architect triage (some may be environment limits of the trial), then Developer fixes, then run 2. Final run by a fresh agent with only `migration.md`, as the User decided. |
| 2026-12-04 | 23:48 | Architect | Developer | Run 1 triaged: all 22 accepted; decisions for licence files, skill formats, phase 3/4 reuse, Gate 4 edit, reviewer substitute and mode values are in Decisions And Evidence. Open: Developer applies fixes to both copies. |
| 2026-12-04 | 23:58 | Developer | Tester | All 22 run-1 findings are fixed in both copies (identical); tests and strict build pass. Open: run 2 by a fresh agent with only `migration.md`; the Fix column of Trial findings is yours. |
| 2026-12-04 | 23:58 | Tester | Architect | Run 2 (fresh agent, only `migration.md`) reached the end, parity 18 of 18, but 28 gaps; added under Trial findings. Open: triage (some are minor wording or environment), Developer fixes, run 3. |
| 2026-12-05 | 00:20 | Tester | Architect | Run 3 (fresh agent, only `migration.md`) reached the end, judge 14 of 14, 14 gaps; added under Trial findings. Open: triage, Developer fixes, run 4. Runs used: 3 of 5. |
| 2026-12-05 | 00:08 | Architect | Developer | Run 2 triaged: all 28 accepted; five rows in Decisions And Evidence settle the ones that needed a choice. Open: Developer applies fixes to both copies. |
| 2026-12-05 | 00:25 | Developer | Tester | All 28 run-2 findings are fixed in both copies (identical); tests and strict build pass. Open: run 3 by a new fresh agent with only `migration.md`. |
| 2026-12-05 | 00:16 | Architect | Developer | Run 3 triaged: 14 findings accepted or settled; rows in Decisions And Evidence. Open: Developer applies fixes to both copies. |
| 2026-12-05 | 00:40 | Developer | Tester | Run-3 findings are fixed in both copies (identical); tests and strict build pass. Open: run 4 by a new fresh agent with only `migration.md`. |
| 2026-12-05 | 00:40 | Tester | Architect | Run 4 (fresh agent, only `migration.md`) reached the end, judge 17 of 17, 15 gaps; added under Trial findings. Open: triage, Developer fixes, run 5. Runs used: 4 of 5; after run 5 with a gap the Project Manager asks the User. |
| 2026-12-05 | 00:26 | Architect | Developer | Run 4 triaged: 15 accepted; five settled in Decisions And Evidence. Open: Developer applies fixes to both copies and checks that earlier fixes landed. |
| 2026-12-05 | 00:28 | Developer | Tester | Run-4 findings are fixed in both copies (identical); earlier fixes (skill fallback sentence added, Gate 4 referee edit and judge amendment already present) checked; tests and strict build pass. Open: run 5 by a new fresh agent with only `migration.md`. |
| 2026-12-05 | 01:00 | Tester | Project Manager | Run 5 of 5 (fresh agent, only `migration.md`) reached the end, judge 18 of 18, but 11 gaps remain under Trial findings. The limit of five is reached: please ask the User how to proceed. Gaps per run: 22, 28, 14, 15, 11. |
| 2026-12-05 | 01:15 | Project Manager | Architect | User decided: fix all 11 run-5 gaps, put the skill file formats into the Contract, then one confirmation run 6 by a fresh subagent with only `migration.md` (see Decisions And Evidence). Open: triage of run 5, including the reason the format finding came back five times, as a row in Trial findings; then Developer fixes. |
| 2026-12-05 | 06:11 | Architect | Developer | Run 5 triaged, formats decided for the Contract, spec and VC 7 updated, recurrence row added. Open: Developer fixes all 11 gaps in both copies, then run 6. |
| 2026-12-05 | 06:14 | Developer | Tester | All 11 run-5 findings are fixed in both copies (identical), with the file formats in phase 2 and no reuse of phase 3 output; tests and strict build pass. Open: confirmation run 6 by a fresh subagent with only `migration.md`. |
| 2026-12-05 | 06:40 | Tester | Project Manager | Confirmation run 6 (fresh agent, only `migration.md`) reached the end, judge 28 of 28, but 4 BLOCKING and 8 editorial gaps (Trial findings, run 6). By the User's decision the Project Manager asks the User again before anything else happens. |
| 2026-12-05 | 06:40 | Project Manager | Architect | User decided after run 6: fix all 12 gaps with the settlements in Decisions And Evidence, then run 7 as the last run. Open: triage of run 6, Developer fixes in both copies, run 7. |
| 2026-12-05 | 06:42 | Architect | Developer | Run 6 triaged: all 12 accepted, four settled by the User, nodes.txt added to the formats. Open: Developer fixes both copies, then run 7. |
| 2026-12-05 | 06:50 | Developer | Tester | All 12 run-6 findings are fixed in both copies (identical), with `nodes.txt` and the four User settlements; tests and strict build pass. Open: run 7, the last run, by a fresh subagent with only `migration.md`. |
| 2026-12-05 | 07:20 | Tester | Project Manager | Run 7 (last) reached the end, judge 34 of 34, but shows 3 BLOCKING and 12 editorial gaps (Trial findings, run 7). By the User decision no run 8: stop and report to the User. |
| 2026-12-05 | 08:00 | Project Manager | Architect | User approved the changed Intent and outcome after run 7. Open: triage of run 7 (the Findings row on the test-setup boundary), Developer fixes in both copies, Tester tests for `--groups` and `--sub`, Quality review. No run 8. Each owner reassesses terminal rows against the new wording. |
| 2026-12-05 | 07:02 | Architect | Developer | Run 7 triaged: all 15 accepted; groups format, sub rules and the checkout prerequisite settled; test-setup row added; spec and VC 7 updated. Open: Developer fixes both copies; then Tester tests and Quality. |
| 2026-12-05 | 07:10 | Developer | Tester | All 15 run-7 findings are fixed in both copies (identical); tests and strict build pass. Open: your tests for `--groups` and `--sub`, then Quality. Where the triage left a format open (divergence file, `old`/`new` settings, `accepted by` row text, scaffold position), I wrote a minimal wording; the Architect and Quality should check it. |
| 2026-12-05 | 07:50 | Tester | Quality | Verified both copies identical; added `--groups` and `--sub` tests (52 pass); the full suite shows only the 12 known failures; no trial file in tree or history. Run 7 was not clean and the limit was reached; the User decides on that. Note: the Contract says `groups.tsv` has a header `path`/`group`, but the skill and SKILL.md read it without one; a header row passes only because it is read as a node. Please check. |
| 2026-12-05 | 07:45 | Quality | Developer | Review of 2f0888d done: three open issues (see Open Quality Issues): groups.tsv header, stale row statuses, test name. Open: fix, then Tester for its row and the test, then Quality. |
| 2026-12-05 | 07:40 | Developer | Tester | Issue 1 fixed (no header in `groups.tsv`, both copies identical); my Implementation row and status are `complete`. Open: your issues 2 and 3, then Quality; the Architect decision row still names a header. |
| 2026-12-05 | 08:00 | Tester | Quality | Issues 2 and 3 done: my Acceptance row is `complete`; the `--groups` test now checks the headerless format only and is renamed. Copies identical, 52 tests pass. |

## Intent And Outcome

**Status:** approved<br>
**Approval evidence:** The User approved the new wording of Goal and Observable Outcome 2 in chat on 2026-12-05, after two corrections (what the tests prove; the open limit). Earlier evidence:  The User asked in chat on 2026-12-04 for this Change: add the missing evidence fields to the Migration Contract, and prove the Migration Contract by applying it to a small trial migration that is never committed, until the Contract holds.

### Goal

The Evidence Manifest of `migration.md` names the facts a later reader needs: source and target language, the migration mode, the environment with toolchain versions, and the licence of every generated artifact. The Migration Contract is also proven by use: a small trial migration from one language to another is run through every phase and gate of the Contract, and every gap it shows is fixed in the Contract. The trial ran seven times. Run 1 was made by the Tester; runs 2 to 7 were each made by a fresh agent (runs 2 and 6 record that it had only `migration.md`). The User raised the limit twice (run 6, run 7) and then stopped further runs. Every gap shown by run 7 is fixed. Tests prove only the two fixes about the `--groups` format and the `--sub` rules; Quality's review alone proves the other text fixes. Open limit: no further run has confirmed any fix of run 7.

### Value

The User wants to migrate real code with Syspilot. A Contract that was only read can hide gaps that appear only when someone follows it step by step. A reader of the evidence can reproduce a result only when language, environment and licence are recorded.

### Scope

- Both copies of `migration.md` (`docs/Example Contracts/` and `docs/Syspilot Development Contracts/`) stay identical: Evidence Manifest fields, and every fix the trial requires.
- Documentation and tests change only where a fix requires it.
- The trial migration (its code, its run folder and its logs) lives outside the repository, is never committed and is never named or linked in any repository file or commit message. The Contract records only the findings in general terms: what was unclear or missing in the Contract, and the fix.
- Not in scope: enforcement machinery (control store, argv adapter, sandbox policy), a kit pin, and model or provider configuration. The User left these out earlier.

### Observable Outcome

- The Evidence Manifest in both copies lists language, mode, environment and generated-artifact licences, and the acceptance test checks them.
- The trial migration ran seven times. Every gap of run 7 (3 blocking, 12 editorial) is fixed in both copies of `migration.md`, which stay identical. Tests prove only two fixes: the Tester adds one small test for the `--groups` format and one for the `--sub` rules. Quality's review alone proves the other text fixes and checks that the two copies are identical. The Findings table lists each gap with its fix, including the boundary of the test setup (a run that has only `migration.md`). Open limit, stated here on purpose: no further run has confirmed the fixes of run 7.
- The check for "no trial file" passes (see the Decisions table): before the first run the Tester records a baseline of the work tree, and after the last run neither the work tree nor the branch history differs from it except for the files named in Affected Artifacts and this Contract.

## Artifacts, Ownership And Process Gates

**Applicability:** Each artifact owner decides and updates its own row.<br>
**Scope change:** When the approved intent widens after a row reached a terminal status, `Intent and outcome` returns to `draft` until it is approved again, and each owner whose terminal row the wider intent may affect reassesses it: the owner sets the row back to `pending` or records in the row why its evidence still holds.<br>
**Ownership:** The `Owner` column of this table is the only statement of artifact and gate ownership in the Contract; section headings name no artifact owner.<br>
**Status:** pending

| Artifact or gate | Included | Owner | Completion evidence | Status |
|---|---|---|---|---|
| Intent and outcome | yes | Project Manager | Goal, value, scope, and observable outcome are explicit and approved | approved |
| Contract release | yes | User | User authorization to start the Change; no other actor may set this gate. Given by the User in chat on 2026-12-04, after PR #4 merged and the branch was rebased onto `origin/development` as one commit | approved |
| Version control | yes | Project Manager | Branch `feature/migration-evidence-trial`, one commit on `origin/development` (b4a9d16); squash-integrated into `development` at closure | active |
| Infrastructure impact | not applicable: no workflow, CI or packaging artifact changes | Admin | none | not applicable |
| Product specification and architecture decisions | yes | Architect | Evidence fields and trial fixes are consistent with `SYSP_REQ_MIGRATION_CONTRACT`; Affected Artifacts dispositioned | complete |
| User-facing documentation | yes | Technical Writer | Documentation that names the manifest fields is current; strict build passes | complete |
| Implementation and unit verification | yes | Developer | Both copies of `migration.md` identical with the new fields and each trial fix; commands and results recorded | complete |
| Acceptance test design and results | yes | Tester | Acceptance tests cover the new fields; the trial runs outside the repository through all phases, repeated until a run shows no gap, at most five runs plus one confirmation run decided by the User after run 5; findings and fixes recorded here, no trial material in the repository; run 7 added by the User decision after run 6 | complete |
| Quality review | yes | Quality | Quality reviewed the recorded commands and results, and the final trial run; judgment `proceed`; no open quality issue | in progress |
| User validation and approval | yes | User | Observable outcome accepted or changes requested | pending |
| Closure decision | yes | Project Manager | Final outcome, validation disposition and integration state recorded | pending |

## Architecture And Specification

**Status:** complete

### Affected Artifacts

Impact query: `get_need_links.py SYSP_REQ_MIGRATION_CONTRACT --direction both --depth 2` on built docs. Depth 2 reaches the Contract family, the Examples and Release requirements and the documentation Needs. Only `SYSP_REQ_MIGRATION_CONTRACT`, its VCs and the documents that name the manifest fields change; the rest stay as they are because the manifest is not part of any shared rule.

| Artifact | Change | Rationale |
|---|---|---|
| `docs/Example Contracts/migration.md` and `docs/Syspilot Development Contracts/migration.md` | modified | Evidence Manifest fields and trial fixes |
| `tests/test_acceptance_migration_contract.py` | modified | Checks for the new fields |
| `docs/syspilot/requirements/req_migration_contract.rst` | modified | `SYSP_REQ_MIGRATION_CONTRACT` names the new manifest fields; new `SYSP_VC_MIGRATION_CONTRACT_6` checks them |
| `SYSP_DOC_*` pages that list the manifest fields | to be determined by the Technical Writer | Only if a page names the manifest content |

### Decisions And Evidence

| Decision or check | Evidence |
|---|---|
| Trial material stays outside the repository and is not named in it | User request of 2026-12-04 |
| Check for "no trial file in tree and history" | Before the first run the Tester records `git status --short --ignored` as a baseline. After the last run, and again before closure: the same command shows no new path against the baseline, and `git diff --name-only development...HEAD` lists only paths named in Affected Artifacts or this Contract. The trial runs in a folder outside the work tree. The check names no trial path, so it needs none. |
| Limit of trial runs | At most five. After a fifth run with a gap, the Project Manager asks the User. Run 5 showed 11 gaps (22, 28, 14, 15, 11). |
| User decision after run 5 (chat, 2026-12-05) | The limit grows by exactly one run: a confirmation run 6. First fix all 11 run-5 gaps in both copies of `migration.md`; the three skill file formats and `--sub` move into the Contract itself. The Findings table records why that format finding came back five times. Run 6 is made by a subagent in a fresh context that receives only `migration.md`. It passes when it shows no gap that blocks a phase or contradicts the Contract; purely editorial findings are noted and not retested. If it shows a blocking gap, the Project Manager asks the User again before anything else happens. This also settles the open row below: a Contract-only actor makes the run. |
| Decided by the User in chat on 2026-12-04: the last run is executed by a fresh agent that receives only `migration.md`, no repository and no Change documents. An unclean run is fixed and repeated with a new fresh agent; the trial ends only with such a clean run, within five runs. | Without it the run may only confirm what its authors already know. |
| Manifest fields are recorded once per migration, not per phase row | Language, mode, environment and licences do not change between phases; the per-phase row keeps its five fields. Licence is one row per generated artifact, because artifacts may differ. |
| Reading of "migration mode": structure preserving or redesign, as decided in phase 0 | It is the only mode the Contract defines for a migration; the Operation Mode of the Contract is a different field. To be confirmed by the Project Manager or the User. |
| Triage of trial run 1 (22 findings): all accepted with the proposed fix, except the rows below | Each fix closes a gap the run met when following the text; none widens scope. The Developer writes them in both copies. |
| Finding "licence files do not exist in an adopting project": the adopter supplies the notice and licence text | The Contract names Syspilot's `NOTICE` and `LICENSES/Apache-2.0.txt` as the source to copy. Inline text would duplicate the licence in every Contract; the spec (VC 5) keeps name and URL in the Contract and the full text in the repository. |
| Finding "skill output formats only referenced": the skill `syspilot.migration-map` is a named prerequisite of phase 2 and its formats stay in the skill | The formats are specified once in the skill; a second definition in the Contract would drift. Phase 2 says to install the skill first; the Developer checks that its documentation states the formats. |
| Finding "phase 3 translations reused in phase 4": phase 4 translates again from the final rulebook; a phase 3 translation is reused only if no rule changed since | Phase 3 tests the rules and Gate 3 may amend them, so a translation made under older rules proves nothing for the final ones. |
| Finding "Gate 4 rulebook decision conflicts with final rulebook at Gate 3": one edit at Gate 4, for that decision only, logged | Standing rule 1 already allows amendment between batches; the edit follows it and stays logged. |
| Finding "separate reviewer contexts impossible for one agent": minimum substitute is a fresh session with no shared history, run in sequence; if even that is impossible, a Deviation Log entry | It keeps the invariant (the reviewer has not seen the implementer's reasoning) without needing parallel workers. |
| Finding "Operation Mode values refer to an absent template": list the allowed values inline | The values come from the Change process; the Developer copies them from `change.md` of this repository. |
| Triage of trial run 2 (28 findings): all accepted with the proposed fix, except the rows below | Each fix closes a gap the run met when following the text. The Developer writes them in both copies. |
| Run 2 "skill formats not readable without the skill": no change; the run 1 decision stands | The skill is a named prerequisite; the same gap was settled once and a second definition would drift. |
| Run 2 "translator B blind to the rulebook impossible for one agent": the run 1 substitute applies (fresh session, no shared history, in sequence; else a Deviation Log entry) | One rule for both separation cases keeps the text short. |
| Run 2 "pilot run versus translator A": pilot output is not reused as translator A output | The pilot tests the process; translator A must work under the stress test conditions. |
| Run 2 "expected-divergence entry": the User approves it at the phase gate, not the Architect | An entry waives a parity claim; waivers are User decisions, and every entry is also logged in the Deviation Log. |
| Run 2 "branch in a fresh repository": the Version control row names the branch; the default branch only if the User agrees | The branch is a gate-level fact of the instance, not a Contract default. |
| Triage of trial run 3 (14 findings): 11 accepted with the proposed fix, 3 settled below | Real gaps are the text conflicts and missing points in time or fields; simulation limits are findings 1, 2 and the separateness part of 4. |
| Run 3 "skill output formats have no fallback": no change; the run 1 decision stands | Third report of the same gap. The skill is a named prerequisite; a bare project without it records the missing prerequisite in the Deviation Log (run 2 fix). |
| Run 3 "translator B directory outside the repository": a separate unversioned directory without the rulebook, deleted afterwards, is enough | It keeps the blindness invariant; it is a single-agent limit, not a Contract gap. |
| Run 3 "nothing translated here ships" against reuse: phase 3 output ships only if it was translated under the final rulebook | One rule instead of two; it matches the run 1 reuse decision and removes the contradiction. |
| Run 3 "pilot": the first unit of phase 4 serves as the pilot | A separate pilot cannot be separate for one agent and adds no evidence the first unit does not give. |
| Run 3 "validation against the original is old against old": the defective-variant runs carry the validation; the original run only shows the judge accepts the source | A live diff of old against old cannot fail, so only the mutants can show the judge catches defects. |
| Run 3 "same owner in consecutive phases": no owner-to-owner log row; the log records changes of responsibility only | The Contract Handling rule logs handovers; no handover happens. |
| Triage of trial run 4 (15 findings): all accepted with the proposed fix, except the rows below | Repeats of earlier fixes are checked by the Developer against both copies; a fix that did not land is applied now. |
| Run 4 "skill formats have no fallback" (third report): without the skill a recorded hand computation is allowed, with a Deviation Log entry and the phase 2 evidence marked as computed by hand | The skill only automates dependency order and the work list; the method does not need it, and a stated fallback ends the repeat. |
| Run 4 "stop after the first 20 inventory rows": it is the Architect's own check, not a stop awaiting an approver | A stop without an approver blocks the phase for no gain. |
| Run 4 "site is one line but rows merge lines": one row per site; the receipt counts rows | Without one counting unit the receipt cannot be checked. |
| Run 4 "rulebook referee field at Gate 4": the Architect edits it on the User's decision | The Architect owns the rulebook; the decision is the User's. |
| Run 4 "Sanctioned by for a reviewer's own substitute": the reviewer's name, the reason, and the entry is shown to the User at the next gate | A self-sanction alone leaves nobody else who approved it. |
| Triage of trial run 5 (11 findings): all accepted, as decided by the User | Each is a gap the run met when following the text; the rows below settle the ones that needed a choice. |
| User decision: the file formats move into the Contract. Phase 2 defines, in one short block, `edges.tsv` (header `from`, `to`; one row per dependency, `from` depends on `to`; duplicates count once), `order.txt` (first line `# migration order: one batch per line, dependencies first`; one batch per line, paths sorted and tab-joined; a batch comes after every batch it depends on; same input gives same bytes), `cycles.txt` (first line `# strongly connected components > 1 file: N`; one line per cycle of more than one path; a self-edge is not a cycle), `manifest.tsv` (header `source`, `target`; one row per path in order) and `--sub OLD=NEW` (plain string replacement, applied in the given order; a target equal to its source is refused). The skill stays the tool; the Contract is the reading a hand computation follows. | A reader who has only the Contract cannot follow the fallback without the formats. The wording matches `SYSP_REQ_MIGRATION_MAP`; a new VC checks the two agree. |
| Run 5 "phase 3 reuse contradicts a throwaway copy": no reuse. Phase 4 translates from the final rulebook; the stress-test copy never merges | This replaces the run 3 decision. The stress test runs in a throwaway copy, so reuse had no valid path; the earlier rule only fitted a case the Contract does not allow. |
| Run 5 "build the judge first verdict": a `migrate, judge first` verdict counts as `migrate` and routes to phase 1 | Phase 1 builds the judge; the verdict only names the order of work. |
| Run 5 "Accepted at Gates 2 and 3": the evidence row names the accepting actor, Quality for review-based evidence. Quality's `proceed` judgment is given only at closure | A gate row without an accepting actor cannot be checked; a `proceed` at every gate would turn Quality into a gate owner. |
| Run 5 "judge placeholder in phase 4": the command is bound after the first successful build | There is no binary before the build. |
| Run 5 "TODO fixes versus divergence entries": divergence entries only for `BUG(port)` fixes; one change per marker, including document-and-close | Keeps `one marker, one change` and limits waivers to real defects. |
| Run 5 "commit that carries header change and log line": the gate decision commit carries both | One commit gives one consistent state at the gate. |
| User decision after run 6 (chat, 2026-12-05) | Run 6 showed 4 blocking and 8 editorial gaps. Fix all 12 in both copies of `migration.md` (identical), tests green. Settled: (1) the Tester records the judge command as a fixed value in the phase evidence at the first successful build or at the start of phase 6, before the first parity run; this is no judge amendment. (2) The edge-extraction specification requires `nodes.txt` with every source path next to `edges.tsv`; the skill already supports `--nodes`, no code changes. (3) Phase 5 always runs; a target without a build step records it `not applicable` with a reason; the wording `reduced to the final survey build` is removed. (4) The User approves expected divergences at User validation; no new gate. Then exactly one run 7 by a fresh subagent with only `migration.md`. If run 7 shows a blocking gap, stop and report to the User; no run 8. |
| Triage of trial run 6 (12 findings): all accepted; the four blocking ones are settled by the User decision above | The editorial ones close small gaps the run met; the Developer writes each as proposed. |
| Run 6 "nodes list": the format block adds `nodes.txt` (one source path per line, every path, including files without edges) next to `edges.tsv`, and the compute step passes it with `--nodes` | `edges.tsv` cannot list a file without edges; the skill already supports `--nodes`, so the Contract only states it. |
| Run 6 "several constructs on one line": one row per site is kept; several rows may share a line, and the sweep patterns are tightened | A site is one construct; the line is only where it sits. |
| Run 6 "licence of hand-written artifacts": the rule `own work` applies, with the project's own licence | Without it the licence field has no value for artifacts not generated from the source. |
| User decision after run 7 (chat, 2026-12-05) | No run 8. Fix all 15 gaps of run 7 in both copies of `migration.md`. Blocking: (1) Initialization names as prerequisite a Syspilot checkout with the skill `syspilot.migration-map`, `NOTICE` and `LICENSES`; the boundary of the test setup (only `migration.md`) is recorded in the findings. (2) The `--groups` file format is described in one sentence in the Contract. (3) `--sub` rules apply one after the other, order counts, rules must not overlap, with an example; no code change to the skill. The Tester writes one small test each for `--groups` and `--sub`; Quality reviews the text changes and the identity of both copies. Goal and Observable Outcome 2 change (the trial ran seven times and the fixes are shown by tests and review, not by a further run), so Intent and outcome returns to `draft` until the User approves the new wording. |
| Triage of trial run 7 (15 findings): all accepted; the three blocking ones are settled by the User decision above, the editorial ones as proposed | Every gap is a point the run met when following the text. |
| Run 7 "`--groups` format": one sentence in the Contract: a tab-separated file with the header `path` and `group`, one row per node, covering every node; it is optional and makes the skill also write `group-cycles.txt` | Wording follows `SYSP_REQ_MIGRATION_MAP`; VC 7 now covers it. |
| Run 7 "`--sub` hits rewritten paths": the Contract states that rules apply one after the other in the given order, that a later rule sees the result of an earlier one, and that rules must not overlap, with one example | The skill's behavior is the tested one and stays; the Contract only states it so a hand computation matches. |
| Run 7 "skill and licence text only named": Initialization names a Syspilot checkout with the skill, `NOTICE` and `LICENSES/Apache-2.0.txt` as a prerequisite | This is the case for a real adopter; the trial setup gave the agent no checkout. |
| Model or provider configuration is not an evidence field | Model tiers are outside the Contract; User agreed to the PM recommendation on 2026-12-04 |

## User-Facing Documentation

**Status:** complete

### Documentation Plan And Ownership

| Documentation surface | `doc` Need | Requirements included | Status |
|---|---|---|---|
| none: no guide or `doc` Need names the manifest fields | none | `SYSP_REQ_MIGRATION_CONTRACT` | complete |

### Consultations And Factual Reviews

| Documentation surface | Consulted artifact owner | Review question | Evidence and disposition |
|---|---|---|---|

### Changed Documentation And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| none | `grep -rni manifest` over `docs/*.md`, the Example Contracts registry and `docs/syspilot/documentation` finds no mention of the manifest fields (only unrelated release-note lines); the Migration text added to methodology, customization and upgrade in the earlier Contract names no field | no file changed, so the strict build result of the Developer stays valid |

## Implementation And Unit Verification

**Status:** complete; manifest fields and the fixes of runs 1 to 7 done, no further run

### Decisions And Evidence

| Decision | Chosen approach | Relevant alternatives | Rationale and evidence |
|---|---|---|---|
| Where the facts are entered | New template section `Migration Facts` (three small tables: languages and mode, environment, artifact licences); the Evidence Manifest text names the fields | Add columns to each Phase Evidence row | Decision on once-per-migration in this Contract; the licence table has one row per artifact. Mode is read as structure preserving or redesign (open reading, see Decisions And Evidence). |

### Changed Artifacts And Verification

| Artifact | Change | Verification evidence |
|---|---|---|
| Both copies of `migration.md` (run 3 fixes) | 13 findings applied as triaged; the skill-format finding stays unchanged by decision. Phase 3 output ships only if made under the final rulebook; the first batch of phase 4 is the pilot; translator B substitute directory; mutants carry the judge validation; User message timing; reviewer question on sweep patterns; no translation for shipping before Gate 4; in-loop referee recorded in the Gate 4 row; no log row for the same owner; Version control completes at closure and Infrastructure is decided at set-up; judge total in `limits`; markers may be split; adversarial categories may be empty | Copies identical (`cmp`); 147 tests pass; strict docs build clean |
| Both copies of `migration.md` (run 4 fixes) | 15 findings applied as triaged: licence `none stated`, batch size setter, hand-computation fallback, Decisions table, gap kinds, one row per site, single stress-test path, Gate 4 referee edit, `not applicable` rows, smallest command, judge amendment, commit order, reviewer substitute, Admin completion. | 147 tests OK, strict build clean, copies identical |
| Both copies of `migration.md` (run 5 fixes) | 11 findings applied as triaged: `migrate, judge first` verdict, file formats and `--sub` in phase 2, rulebook sections 4 and 5 drafted first, no reuse of phase 3 output, accepting actor in Gates 2 and 3 rows, judge command bound after the first build, scaffold manifest rows, divergence entries for `BUG(port)` only, gate decision commit carries header and log line, `proceed` only at closure, sequential passes for few files, pointer to Source And Licence. | 147 tests OK, strict build clean, copies identical |
| Both copies of `migration.md` (run 6 fixes) | 12 findings applied as triaged and settled by the User: judge command recorded as a fixed value at the first build or start of phase 6, `nodes.txt` in formats and specification, phase 5 always runs (`not applicable` only for no build step), divergences approved at User validation, handoff after phase 7 to the Technical Writer, scaffold row columns, several rows per line, implicit initialisation edge, one stress-test path and Architect amendments before Gate 4, no edit for a confirmed referee, `own work` licence, Architect enters batch size, obsolete shown by a scenario. | 147 tests OK, strict build clean, copies identical |
| Both copies of `migration.md` (run 7 fixes) | 15 findings applied: checkout prerequisite in Initialization, `groups.tsv` format, `--sub` order rules with example, scaffold position and empty marker files, numbered gate commit recipe, same-owner gate, Architect amendments as logged handover, small-codebase skip, interpreted-source baseline, Admin transport wording, guard example, reviewer floor and single-agent mode, judge `old`/`new` settings, `divergences.tsv`, `accepted by` format. | 147 tests OK, strict build clean, copies identical |
| Both copies of `migration.md` (Quality issue 1) | `groups.tsv` has no header line, as the skill and `SYSP_REQ_MIGRATION_MAP` say; both copies identical. The Architect's run 7 decision row still says `header`; the Architect should correct it. | 147 tests OK, copies identical |
| Both copies of `migration.md` (run 2 fixes) | All 28 findings applied as triaged: instance folder, licence fallback, phase report paths and baseline place, rulebook naming section before the compute step, trial on all files when fewer than five, section 5 present from the start with a classification vocabulary, defined User message before Gate 3, unit count and duration in `limits`, translator B substitute and pilot not reused, amendments of a skipped re-round before Gate 4, batch size in Migration Facts, in-loop referee row in rulebook section 0, build plus typecheck as one round, closure count and the User-approved expected-divergence entry, two-commit pattern, integration commit before the final Contract commit, branch rule, header transitions, closing sequence, `None` row, manifest punctuation, scenarios for the assertion review, live diff sufficient. The finding on skill formats stays unchanged by decision | Copies identical (`cmp`); 147 tests pass; strict docs build clean |
| Both copies of `migration.md` (run 1 fixes) | All 22 findings applied as triaged: adopter supplies the licence files; Operation Mode values inline; `commit` names the evidence commit, one commit per gate row and per phase evidence; `n/a` and `0 of 0` legal; judge placeholder command, judge path, no-original-tests review, judge amendment by the Tester only; skill is a prerequisite of phase 2; manifest target `none`; samples shrink for small codebases; rulebook consultation as an extra User message; site defined; re-round skipped and logged when no fresh files; phase 3 translations reused only if no rule changed; one logged edit at Gate 4; fresh-session reviewer substitute; default licence of generated artifacts; zero-error first build ends phase 5; Tester adds the scenario for a fix; marker class `obsolete` | Copies identical (`cmp`); 147 migration, setup, adoption and map tests pass; strict docs build clean |
| Both copies of `migration.md` | Evidence Manifest names the fields; template section `Migration Facts` | Copies identical (`cmp`); 139 tests of migration, setup and adoption pass; strict docs build clean |

## Acceptance Testing

**Status:** complete

| Scenario | Traces to | Result | Evidence |
|---|---|---|---|
| Evidence Manifest lists language, mode, environment and generated-artifact licences | Observable outcome 1 | passed | `.venv/bin/python -m unittest tests.test_acceptance_migration_contract tests.test_migration_map`: 52 tests with the migration map tests OK (`SYSP_VC_MIGRATION_CONTRACT_6`, `--groups` and `--sub` checks added after run 7) |
| Trial migration run through all phases and gates, repeated until no gap | Observable outcome 2 | limit reached, not clean: run 1: 22 gaps, fixed; run 2 by a fresh agent with only `migration.md`: all phases and gates reached, parity 18 of 18, 28 gaps, fixed; run 3 by a fresh agent: all phases and gates reached, judge 14 of 14, 14 gaps, fixed; run 4 by a fresh agent: all phases and gates reached, judge 17 of 17, 15 gaps, fixed; run 5 by a fresh agent: all phases and gates reached, judge 18 of 18, 11 gaps found, fixed. confirmation run 6 (User decision) by a fresh agent: all phases and gates reached, judge 28 of 28, 4 blocking and 8 editorial gaps; run 7 (last) by a fresh agent: all phases and gates reached, judge 34 of 34, 3 blocking and 12 editorial gaps; no run 8, the Project Manager reports to the User | Findings table below; baseline of the work tree recorded before run 1 |
| No trial file in the working tree or the history | Observable outcome 3 | passed | `git status --short --ignored` against the baseline: no new path; `git diff --name-only development...HEAD` lists only the two copies of `migration.md`, this Contract, `req_migration_contract.rst` and the test file; no trial path in any commit |

### Trial findings

Each row is a gap found by a trial run and its fix. Write findings in general terms only.

| Run | Phase | Gap found in the Contract | Fix |
|---|---|---|---|
| 1 | Init | Licence files named in the Contract do not exist in an adopting project | Proposed: Say who supplies them, or carry the notice text inline. Environment gap or real: Architect decides |
| 1 | Init | Operation Mode values refer to a template that is absent | Proposed: List the allowed values inline |
| 1 | Template | Evidence `Commit` column cannot name the commit that contains the row | Proposed: Allow the commit of the evidence artifact |
| 1 | Template | No commit granularity per phase and gate | Proposed: State one commit per gate row and one per phase evidence |
| 1 | 0, 6 | Build baseline and original suite may not exist | Proposed: State that `n/a` and `0 of 0` are legal recorded values |
| 1 | 1 | Judge needs the new command before phase 2 fixes the layout | Proposed: Let the judge take a placeholder bound at phase 2 or 4 |
| 1 | 1 | Reviewer steps assume original tests exist | Proposed: If none exist, reviewers check that expected values follow from the source |
| 1 | 1, 7 | No rule to amend an accepted judge when it is wrong | Proposed: Tester only, re-validated against the original and the defective variants, logged |
| 1 | 1 | Judge location missing in the artifact-path table | Proposed: Add a judge harness path |
| 1 | 2 | Formats of the skill output files are only referenced; skill may be absent | Proposed: Architect decides: define inline or state the skill is a prerequisite. Possibly an environment gap |
| 1 | 2 | Unit with no content has no manifest status | Proposed: Allow a `none` target |
| 1 | 2 | Edge review sample of 20 files exceeds a small codebase | Proposed: All files if fewer than the sample |
| 1 | 2 | Rulebook is drafted with the User, but the User only owns gates | Proposed: State the consultation happens before the next gate as an extra User message |
| 1 | 2 | Inventory `site` is undefined | Proposed: Define a site as one source line matched by the sweep |
| 1 | 3 | Small codebase leaves no fresh files for the re-round | Proposed: Skip and log when none remain |
| 1 | 3, 4 | Unclear whether phase 3 translations are reused in phase 4 | Proposed: State reuse or rewrite |
| 1 | 4 | Rulebook decision at Gate 4 conflicts with a final rulebook at Gate 3 | Proposed: Allow one edit at Gate 4 for that decision only |
| 1 | Rules | Separate reviewer contexts and parallel workers are not possible for one agent | Proposed: Define a minimum valid substitute or require a deviation entry |
| 1 | Template | No rule for the licence of generated artifacts | Proposed: Add a default (for example inherits the source licence) and a place to override |
| 1 | 5 | A clean first build leaves the error queue steps without meaning | Proposed: A zero-error first build ends the phase with the build output as evidence |
| 1 | 7 | `Fix now` needs a judge scenario but the Developer owns the phase | Proposed: The Tester adds the scenario on the Developer's request |
| 1 | 7 | A marker can rest on an assumption the old code refutes | Proposed: Add the class `obsolete` |
| 2 | Init | Instance folder may not exist | Proposed: Create it if absent |
| 2 | Source and Licence | Licence files and linked Contracts absent in a bare project; fallback missing (possibly environment) | Proposed: State a fallback, for example record in the Deviation Log |
| 2 | 0 | Artifact paths table has no path for the feasibility report and phase 4 to 7 reports | Proposed: Add default paths |
| 2 | 0 | No place for the baseline build time | Proposed: Name where it is recorded |
| 2 | 2 | Skill formats not readable without the skill (possibly environment, same as run 1 finding 10) | Proposed: Architect decides: inline formats or prerequisite |
| 2 | 2 | Manifest substitutions need naming rules that are drafted after the map step | Proposed: Draft rulebook naming section before the compute step |
| 2 | 2 | Five-file trial impossible for fewer files | Proposed: All files if fewer |
| 2 | 2 | Section 5 rule delegating to the inventory is queued but already in the template; owner of the first amendment batch unclear when phase 3 is skipped | Proposed: Include section 5 from the start; drop the queuing |
| 2 | 2 | Inventory classification vocabulary undefined | Proposed: Add a vocabulary to the Rulebook Template |
| 2 | 2 | Extra User message before Gate 3 has no recipient or format | Proposed: Define the message and where answers go |
| 2 | 2 | No field for unit count and duration estimate | Proposed: Add a field to Phase Evidence |
| 2 | 3 | Translator B blind to the rulebook impossible for one agent | Proposed: Define a substitute logged in the Deviation Log |
| 2 | 3 | Pilot run versus translator A indistinguishable | Proposed: Say whether output may be reused |
| 2 | 3 | Amendments have no place when the re-round is skipped | Proposed: Apply before Gate 4 in a separate commit |
| 2 | 4 | No field for batch size | Proposed: Add to the instance template |
| 2 | 4 | In-loop referee decision has no rulebook field and looks like a rule 1 breach | Proposed: Add a row to Rulebook section 0 |
| 2 | 5 | Separate typecheck command: one build or two | Proposed: Define build for such targets |
| 2 | 6, Closure | Final parity count undefined after a phase 7 fix of a real defect | Proposed: Closure count is the phase 6 count, or record an expected-divergence list |
| 2 | 7 | Judge must fail by design on a fixed defect; rule 7 conflicts with judge amendment rule | Proposed: Allow an Architect-approved expected-divergence entry |
| 2 | Handoff | Commit granularity conflicts with one consistent state; a row cannot hold its own commit | Proposed: State the two-commit pattern |
| 2 | Closure | Integration commit cannot contain its own hash | Proposed: Integration commit is the commit before the final Contract commit |
| 2 | Template | Branch for the migration in a fresh repository | Proposed: Say whether the default branch is acceptable |
| 2 | Template | Status transitions of the header undefined | Proposed: Add a transition table |
| 2 | After 7 | Order of documentation, Quality and User validation not stated | Proposed: Add a closing sequence |
| 2 | Template | Row format for `None` in Open Quality Issues | Proposed: Give the row |
| 2 | Evidence Manifest | Sentence before the status list is punctuated as if the list were missing | Proposed: Fix punctuation |
| 2 | 1 | Batch rule for assertion review has no unit when no tests exist; limit of a handful | Proposed: Apply the rule to scenarios |
| 2 | 1, 6 | Live diff against the old code versus stored expected values | Proposed: Say a live diff is sufficient |
| 3 | 2 | Skill output formats have no fallback when the skill is absent | Proposed: State minimal formats inline or a fallback |
| 3 | 3 | Translator B needs a directory outside the repository when the repository is the whole working area | Proposed: A separate unversioned directory without the rulebook, deleted afterwards, is enough |
| 3 | 3, 4 | `Nothing translated here ships` contradicts reuse of phase 3 translations in phase 4 | Proposed: Remove the reuse sentence or relax the rule |
| 3 | 3 | Pilot has no stated purpose and cannot be separate for one agent | Proposed: Define a minimal pilot, or let the first unit of phase 4 serve |
| 3 | 2 | Adversarial sample categories do not exist in a small codebase | Proposed: Record that no file fits and take what exists |
| 3 | 1 | Validation against the original is old against old with a live diff and proves nothing | Proposed: State that the mutant runs carry the validation, or require stored values for them |
| 3 | 2, Gate 3 | User message before Gate 3 and the draft with the User have no point in time or place for answers | Proposed: Name when it is sent and where answers are recorded |
| 3 | 2 | Sweep patterns can miss or over-match; reviews check rows only | Proposed: Add a reviewer question about the sweep patterns |
| 3 | 2, 3 | `No translator starts before Gate 3` is loose | Proposed: Say no translation for shipping starts before Gate 4 |
| 3 | 4 | In-loop referee decision at Gate 4 is easy to miss | Proposed: Make it a row in the Gate 4 completion evidence |
| 3 | Handoff | Same owner in consecutive phases forces an owner-to-owner log row | Proposed: State whether the row is required |
| 3 | Template | Version Control and Infrastructure rows have no completion point | Proposed: Say when they are completed |
| 3 | 6, 7 | Final judge total after phase 7 has no field | Proposed: Add a Phase Evidence field for the current judge total |
| 3 | 7 | A marker partly fixable has no rule | Proposed: A marker may be split into several rows |
| 4 | Facts | Licence entry when the source states none | Proposed: Record `none stated` and the User's decision in the Deviation Log |
| 4 | Facts, 4 | Batch size has no named setter or moment | Proposed: Architect sets it before Gate 4, Project Manager enters it |
| 4 | 2 | Skill formats have no fallback when the skill is absent (third run with this finding) | Proposed: State minimal formats inline or permit a recorded hand computation |
| 4 | 2 | Answers go to `the Contract's decisions`, which the template lacks | Proposed: Add a Decisions table, or name another place |
| 4 | 2 | Gap inventory assumes one kind of gap per migration | Proposed: Allow several kinds, the Architect chooses the scope |
| 4 | 2 | Stop after the first 20 inventory rows is a stop inside a phase without an approver | Proposed: Name who resumes, or make it the Architect's own check |
| 4 | 2 | Site is one line but rows merge several lines; receipt cannot be counted | Proposed: Say whether one row may cover several lines and how the receipt counts |
| 4 | 3 | Location of the stress-test report is given twice | Proposed: Name one path |
| 4 | 4 | Who edits the rulebook referee field at Gate 4 | Proposed: Architect, on the User's decision |
| 4 | 5 | Skip of phase 5 has no row value | Proposed: Allow `not applicable (in-loop referee)` for Gate 5 and Phase 5 |
| 4 | 6 | `Hello world` step may not exist for the product | Proposed: Or the smallest command the product supports |
| 4 | 7 | An added judge scenario is an amendment but not a defect; closure count unclear | Proposed: Treat as an amendment, re-validate, log, record both counts |
| 4 | Handoff | Order of evidence, row, handover and gate commits unstated | Proposed: State the order per gate |
| 4 | Deviation Log | `Sanctioned by` for a reviewer's own rule 4 substitute | Proposed: The reviewer's name with the reason |
| 4 | Init | Admin row has no completion point | Proposed: Complete before the Contract release request |
| 5 | 0, Gate 1 | A verdict that says `build the judge first` has no route to phase 1 | Proposed: Allow `migrate, judge first` as a `migrate` verdict |
| 5 | 2 | Skill formats still only in the skill (fifth run with this finding) | Proposed: Define the three file formats and `--sub` in the Contract |
| 5 | 2 | Draft order needs naming and classification vocabulary and section 5 before the map | Proposed: Draft rulebook sections 4 and 5 first, the rest after the map |
| 5 | 3, 4 | Reuse of phase 3 output contradicts a throwaway copy that never merges | Proposed: Drop the reuse sentences or say what may ship |
| 5 | Gates 2, 3 | `Accepted` has no accepting actor or place | Proposed: Name the actor, for example Quality `proceed`, in the evidence row |
| 5 | 1 | Judge command placeholder cannot be bound in phase 4: no binary before the build | Proposed: Bind after the first successful build |
| 5 | 4 | Scaffolding files such as module files are neither unit nor rule | Proposed: Allow scaffold entries in the manifest |
| 5 | 7 | TODO fixes versus expected-divergence entries; `one marker one change` versus document-and-close | Proposed: Divergence entries for BUG(port) fixes only; one change per marker including document-and-close |
| 5 | Handoff | Which commit carries the header change and the Project Manager's log line at a gate | Proposed: The gate decision commit carries both |
| 5 | Init, 2, Template | Quality `proceed` at every gate or only at closure; review wording `specification` versus `source`; Source And Licence section absent from the template | Proposed: State which; align the wording; add a pointer to the template |
| 5 | Rules | Sequential passes for fewer than five files (low) | Proposed: Note that sequential passes on disjoint halves are acceptable |
| 6 | 1, 4, 5 | Owner and moment of binding the judge command: phase 4 has no compiler, phase 5 may be skipped; binding is not a defect amendment | BLOCKING: Proposed: The Tester binds at the start of phase 6 or at the first successful build; binding is no amendment |
| 6 | 2 | `edges.tsv` cannot list files without edges, yet order and manifest need every path | BLOCKING: Proposed: State where the node list comes from |
| 6 | 4, 5 | Phase 5 is both `skipped` and `reduced to the final survey build` when phase 4 ran an in-loop referee | BLOCKING: Proposed: Choose one |
| 6 | 7 | Expected-divergence entries are approved by the User at a phase gate, but no gate follows phase 7 | BLOCKING: Proposed: Approve at User validation, or add a gate |
| 6 | Init, 7 | Handoff after phase 7 goes to the Technical Writer, not the Project Manager for a gate | EDITORIAL: Proposed: Say so |
| 6 | 2 | Column of a scaffold manifest row | EDITORIAL: Proposed: Name the column |
| 6 | 2 | Several constructs on one line; false sweep hits | EDITORIAL: Proposed: Allow several rows per line; tighten the sweep |
| 6 | 2 | Implicit package initialisation edge | EDITORIAL: Proposed: One sentence in the edge guidance |
| 6 | 3 | Report location twice; amendments between handover and gate | EDITORIAL: Proposed: Name one path; allow the Architect to commit amendments |
| 6 | Gate 4 | Referee already stated in the draft: edit and log entry needed? | EDITORIAL: Proposed: A confirmed draft value needs neither |
| 6 | Facts | Licence of hand-written artifacts; who enters the batch size | EDITORIAL: Proposed: Add `own work` rule; the Architect enters it |
| 6 | 7 | Obsolete class: can a scenario show it | EDITORIAL: Proposed: Say so |
| 7 | 2 | Skill and licence text are only `copy from the Syspilot repository`; a run without the repository cannot create them | BLOCKING: Proposed: Ship them with the Contract or name a source; or state the formats |
| 7 | 2 | The `--groups` file format is not specified | BLOCKING: Proposed: Define it in the Contract |
| 7 | 2 | `--sub` plain replacement hits already rewritten paths | BLOCKING: Proposed: Specify matching order or whole-path anchors |
| 7 | 2 | Scaffold row position; empty `__init__` rule | EDITORIAL: Proposed: State both |
| 7 | Gates | Gate evidence commit order is hard to follow | EDITORIAL: Proposed: Numbered per-gate commit recipe |
| 7 | Gates | Handover when owner of N+1 equals owner of N | EDITORIAL: Proposed: State the rule |
| 7 | 3 | Amendment between handover and Gate 4: who has responsibility | EDITORIAL: Proposed: Name the temporary-authority rule |
| 7 | 3 | Re-round and isolation on tiny codebases | EDITORIAL: Proposed: Skip clause for small codebases |
| 7 | 0, 5 | `No test runs` versus one build for interpreted sources; Admin transport row | EDITORIAL: Proposed: Clarify both |
| 7 | 2 | `allocation-guard` evidence without a shared sentinel | EDITORIAL: Proposed: Give an example |
| 7 | 4 | Reviewer minimums do not fit a 4-file codebase | EDITORIAL: Proposed: Scale with size |
| 7 | 1, 6 | Judge `new` command format and binding time | EDITORIAL: Proposed: Specify both |
| 7 | 7 | Judge cannot express an expected divergence | EDITORIAL: Proposed: Add a minimal format |
| 7 | all | Format of the accepting actor in the evidence row | EDITORIAL: Proposed: Define it |
| 7 | 3 | Reviewer independence with one agent playing all actors | EDITORIAL: Proposed: Single-agent mode |
| 7 | Init, 2 | Test-setup boundary: the run had only `migration.md`, so the skill, `NOTICE` and `LICENSES` it names were unreachable | Cause: the setup tested the Contract in isolation, while an adopter works from a Syspilot checkout; the earlier text did not say so. Fix: the checkout is a named prerequisite, and the formats stay in the Contract for a hand computation. A run with only `migration.md` shows gaps that a checkout would close; the findings record this limit. |
| 1 to 5 | 2 | The skill file formats were reported in every run, and run 5 required them in the Contract | Cause: in runs 1 to 3 I settled the finding as a prerequisite with the formats left in the skill, to keep one definition. That judged by drift risk and ignored that the trial reader has only the Contract, and the later fix text named the skill but not the formats. Fix: formats in the Contract (see Decisions And Evidence); VC 7 checks that Contract and skill agree. |

## Quality Review

**Status:** in progress

**Current judgment:** Not yet `proceed`: three open issues below. Both copies are identical, 52 tests re-run by Quality pass, and no trial path is in the branch diff.

### Applied Review Methods

| Method | Selected scope | Evidence | Findings | Limits |
|---|---|---|---|---|
| Recorded evidence | Tester and Developer results | 52 tests of `tests.test_acceptance_migration_contract` and `tests.test_migration_map` re-run by Quality: OK; copies compared with `cmp`: identical; `git diff --stat origin/development...HEAD`: only the two copies, this Contract, `req_migration_contract.rst` and the test file | Contract and skill disagree on the header of `groups.tsv` (issue 1); row statuses stale (issue 2) | Trial runs happen outside the repository and cannot be re-run by Quality; strict build and full-suite counts taken from the records |
| Fixes of run 7 against the spec (`SYSP_VC_MIGRATION_CONTRACT_7`) | `edges.tsv`, `nodes.txt`, `order.txt`, `cycles.txt`, `manifest.tsv`, `groups.tsv`, `--sub` formats in the Contract against `SYSP_REQ_MIGRATION_MAP` and the skill | All formats agree except `groups.tsv`: the Contract says header `path`/`group`, spec and skill say none (a header row passes only because it is read as a node and a group entry `path`/`group`) | Issue 1 | The other twelve text fixes of run 7 were read for consistency with the phase table, not confirmed by a further run (open limit stated in the Contract) |

Verification is fully automated. Quality reviews the commands and results that the Developer and the Tester recorded, and executes a check itself only when a recorded result cannot support its judgment, recording the reason in the table above. A Markdown process artifact whose content has no automated check is verified by Quality's review, and the table above records that review and its limits.

Quality communicates its `proceed` judgment and supporting evidence directly to the Project Manager before the Project Manager presents the verified outcome for validation. Another actor's forwarded claim does not establish Quality's decision.

### Open Quality Issues

| Artifact | Current issue | Required outcome |
|---|---|---|
| `migration.md` (both copies), Phase 2 formats, `groups.tsv` | The Contract says `groups.tsv` has a header `path` and `group`; `SYSP_REQ_MIGRATION_MAP`, `SKILL.md` and the script read it without a header. I ran a file with a header: it is accepted only because the header row becomes a node and a group, so `SYSP_VC_MIGRATION_CONTRACT_7` (formats agree) is not met (Actor Authoring Discipline: one authoritative source) | Contract text and spec/skill state the same format; the Architect decides which side changes, the shortest being to drop the header from the Contract; both copies stay identical |
| Artifact table rows | Implementation row is `active` and its status line still reads "fixes of runs 1 to 3 done; later runs may add more", the Acceptance row is `pending` although its section says `complete`, and the rows of Architect and Technical Writer carry no reassessment after the Intent returned to draft and was approved again (scope change rule) | Developer and Tester set their rows to their true terminal status with evidence; Architect and Technical Writer record in their rows why their evidence still holds, or reopen them |
| `tests/test_acceptance_migration_contract.py`, `test_groups_file_in_the_documented_format_gives_the_same_group_cycles` | The name says "documented format" but the test checks a file with and without a header, so it claims a tolerance that no spec states | After issue 1 is settled, the test checks the documented format only, or its name says what it tests |

## User Validation And Approval

**Recorded by:** Project Manager<br>
**Status:** pending

Quality's `proceed` judgment verifies that the change is ready for validation; it does not validate user value. The Project Manager presents the observable outcome after receiving Quality's direct judgment and evidence. The User communicates the validation decision directly to the Project Manager, who records it. If the User requests changes, the Project Manager transfers responsibility to an included artifact owner that can produce the required outcome.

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
