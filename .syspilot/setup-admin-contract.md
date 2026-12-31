# Tool Development Admin Setup

**Status:** closed<br>
**Definitions:** inline below<br>
**Current responsibility:** none, the Contract is closed<br>
**Current blocker:** none<br>
**Target project root:** {path}<br>
**Flight profile:** `tool-dev`<br>

## Definitions

- **Source:** Bootstrap's `.syspilot/bootstrap.md` contains the Setup Decision
  Records. This Contract is the committed `.syspilot/setup-admin-contract.md`
  copied from the selected profile's `entry`.
  Core license assets come from the pinned Core commit. The profile's
  `profile.toml` defines its Card, entry and installable Contracts. Detailed
  installation and preservation requirements are in
  `docs/syspilot/core/lifecycle/setup.rst` in the pinned Core source.
- **Status:** `open` is pending, `done @ <sha>` cites the Owner's evidence
  commit, `checked @ <sha>` records the named checker's acceptance, `reopened`
  records a finding, and `n/a` requires a reason. The Contract is `active`,
  `blocked` with a concrete blocker, or `closed` after Project Manager's ACK.
  Preserve the Setup branch and existing project files for recovery.
- **Plan:** Inspect the target, configured Actor folder, session tools, local
  and remote branches, occupied and ignored destinations, and the clean-tree
  state. Missing required file, terminal, Actor or messaging tools are explicit
  blockers with enablement guidance. Run pre-write `git check-ignore` for
  `.github/instructions/`, `.syspilot/LICENSE` and conditional
  `.syspilot/NOTICE`. An audited,
  platform-appropriate script uses the same operations for `--dry-run` and
  execution; the dry run reports all creates, retains, collisions, approved
  integrations, verification and blockers before confirmation.
- **Plan defaults:** Propose the project folder name, existing release trunk
  and `development` integration branch, or `main` and `development` for a new
  repository. Single-branch mode is an explicit User choice. Inspect each
  remote: use a local integration branch, track an agreeing remote-only
  branch, or create it from the release branch only when absent. Conflicting
  remotes or unresolved collisions block. Default to every Contract in
  `profile.toml`; `contract-documents.md` and `change.md` are mandatory.
  Preserve existing coding guidelines or propose
  `scaffold/coding-guidelines.md`. Record project name, branches, Contracts,
  guidelines, toolchain, collisions, additive integrations and authorization
  for execution, commit, merge, Crew1 sync and handoff in one plan. Commit
  the plan for the User's single confirmation (`checked @ <plan-sha>`).
  Material changes require approval of the revised committed plan.
- **Tools and documentation:** The plan identifies Python 3.13+, `uv` and
  Sphinx-Needs 7.0.0+ (for installing the shipped modern `fields`/`links`
  ontology), their paths and versions, and any installation method
  and destination. Reuse suitable environments; authorize additions before
  installation and verify them in a fresh process. Preserve an existing
  ontology and documentation environment independently; otherwise install the
  profile ontology and neutral documentation scaffold. Use a literal
  `needs_from_toml` binding only with a supported version, and approve existing
  documentation integrations additively. Provision or reuse the Crew1
  environment from a reproducible source without changing a preserved main
  environment; record its executable and version before verification.
- **Installation:** Install the approved profile role cards, Contracts and
  generated registries in project-named folders, coding guidelines, instructions
  in `.github/instructions/`, all profile skills in
  `<jarvis-actors-folder>/skills/`, and ignored `.syspilot/stats/`. No profile
  skills go in `.github/skills/`. Substitute confirmed branch placeholders only
  in `change.md` and `release.md`; keep `model-considerations.md` unchanged.
  Retain identical files; differing release-owned license assets block and other
  differing destinations require approved integration. Ignored required outputs
  block without an approved policy change. Preserve both Setup records outside
  the installed Contracts.
- **Baseline:** `.syspilot/project.toml` records `schema_version = 1`,
  `source_repo`, `source_tag`,
  `source_commit`, `flight_profile = "tool-dev"`, `project_name`,
  `release_branch`, `integration_branch`, `installed_contracts` and
  `baseline_status`. Copy the pinned `LICENSE` and conditional `NOTICE` to
  `.syspilot/`, preserving root license files. The baseline stays `preparing`
  until Continuation, the User-checked Setup Plan, Project Installation and
  Actors, Crew & Resources are complete and verification evidence is satisfied.
  Verification & Baseline sets it to `verified`; a later integration failure
  blocks handoff without reverting it.
- **Actors and resources:** Create or retain root Admin and Project Manager,
  `Research@Lab` in `<repo>.worktrees/Lab` (no `Lab` mutex or docs env), plus
  Architect, Admin, Developer, Technical Writer, Tester and Quality in the
  `Crew1` worktree. Created Actor summaries are the profile seeds rendered as
  single lines (`../skills` for root, `../../skills` for crew). Replace a newly
  created Admin's temporary context with its seed; a pre-existing Admin
  self-checks its role-card reference. Inspect other pre-existing memory
  read-only and request consent before onboarding an Actor with missing
  references. Verify each Actor's enclosing worktree and ignore state; add
  `.github/agents/` to the target `.gitignore` unless tracked. Declare
  compatible `Crew1`, release and integration branch, and `release-slot`
  resources without acquiring them; the `Crew1` description must name its
  worktree path and state that Project Manager holds the lock for the full
  Contract and that `Crew1` members never acquire `Crew1` (for example,
  `"Crew1 worktree (<worktree path>) and its execution crew; held by Project
  Manager for the full Contract to exclude external Actors — Crew1 members
  never acquire Crew1"`). Reuse an existing `Crew1` resource only when its
  description states all three elements; otherwise stop with a concrete blocker
  naming the missing element(s) without editing or recreating a held resource
  or completing Setup with a nonconforming description. Verify registered Actor addresses and the
  `Lab` and `Crew1` worktrees separately. Stage 2 checks deferred tools (e.g.
  via tool search) before blocking on any missing Jarvis tool, and creates
  Actors through `jarvis_core_createActor` (legacy alias: `jarvis_createActor`)
  without an `initialMessage` or explicitly opening chats. Disclose and leave
  `jarvis.actors.openSessionOnCreate` unchanged; a chat opened by Jarvis under
  the effective setting does not block Setup. Do not edit other Actors' memory
  or model settings. Root Actor manual creation (`ACTORS +`) may be offered
  only for root Admin and Project Manager when the tool is missing, with
  name-by-name User confirmation; missing `jarvis_core_createActor` after the
  deferred-tool check blocks continuation for `Research@Lab` and `Crew1`.
- **Verification and integration:** Verify source integrity, declared output
  inventory, installed structure, Actor registration and project preservation.
  The allowed changes are the two Setup records, recorded Bootstrap Jarvis
  side effects, declared outputs and approved integrations. Record the strict
  documentation warning count; it must be zero. After Verification & Baseline
  is done and the record agrees with the baseline, commit and merge into the
  confirmed integration branch, leaving a distinct release branch untouched.
  Verify committed license assets, sync Crew1 to the integrated detached commit
  and run the target strict build there with zero warnings.
- **Handoff:** Record the integrated state, Crew1 sync evidence and handoff
  summary in a pre-transfer commit. Mark Handoff Readiness `done @ <sha>`
  using that evidence commit, set `Current responsibility` to Project Manager
  and append the Handover log in one commit on the integration branch. Send
  `Installation complete, welcome to this project`
  with profile, branches, installed Contracts, selected ontology and path,
  and a request for Project Manager to review ontology fit. If
  `model-considerations.md` is installed, include one optional note suggesting
  a refresh after the first Change with own statistics, or when model drift or
  offering changes occur. On send failure,
  preserve the transfer commit and provide the User the manual chat, record
  path and refresh route. Report sent/awaiting until Project Manager refreshes
  context, verifies the transfer and readiness, records `checked @ <sha>` in
  its ACK commit and closes the Contract.

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|
| 2026-12-31 | Admin | User | Check `Setup Plan` at `acf321d` |
| 2026-12-31 | User | Admin | Approved `Setup Plan` at `acf321d` in Admin's chat |
| 2026-12-31 | Admin | Project Manager | Setup integrated into `development`, Crew1 synced; `Handoff Readiness` done @ e41c24c, check requested |
| 2026-12-31 | Project Manager | User | `Handoff Readiness` checked @ e41c24c; Contract closed. Ontology-fit review and `development` push remain open (see Records) |

## Intent

**Intent:** Install the selected Tool Development profile and transfer the verified project and Crew1 to Project Manager.<br>
**Oracle:** Installed profile artifacts, Actors, Crew1, and verified baseline are committed and handed off to Project Manager.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Continuation** | Admin | Admin's context and role are refreshed; the Bootstrap handover, Setup Decision Records and this record agree; acknowledgement is committed before other target writes. | — | done @ 3e2a86c |
| **Setup Plan** | Admin | Preflight, execution-path dry run, dispositions and authorization scope are recorded in a reviewable consolidated plan. | User | checked @ acf321d |
| **Project Installation** | Admin | The approved profile inventory is installed and matches the plan and pinned sources. | — | done @ 8a3a1c2 |
| **Actors, Crew & Resources** | Admin | The declared Actors, Crew1 and resources are established; seeds, existing memory and ignore boundaries are verified. | — | done @ 1aa1ea6 |
| **Verification & Baseline** | Admin | Integrity, inventory, preservation and the zero-warning documentation build pass; the verified baseline agrees with this record. | — | done @ 1aa1ea6 |
| **Integration & Crew1 Sync** | Admin | The approved outputs are integrated, committed license assets verified, and Crew1 synced with a zero-warning build. | — | done @ e41c24c |
| **Handoff Readiness** | Admin | Verified Setup is integrated, Crew1 is synchronized, and the handoff summary is recorded. | Project Manager | checked @ e41c24c |

## Records

### Continuation acknowledgement

Admin, 2026-12-31. Re-read own context, the pinned `tool-dev` Admin role card
and seed, and the Bootstrap record at
`4b5942cd8e0ba174a5a7ea0ea146b8891f97b8fc`.

- Target project root: `/Users/HUB6ST6/Projects/GitHub/hubertusgbecker/syspilot`;
  branch `setup/syspilot-v0.15.0`; clean tree at the handover commit.
- One `Initiator -> Admin` Handover entry; Setup Decision Records agree with
  this record and the pinned `profiles/tool-dev/` source.
- This Contract is byte-identical to the pinned `setup-admin.md` before this
  acknowledgement.
- `git ls-remote` on the source repository resolves `v0.15.0^{}` to
  `805f89e4533a1d0b8b5e8eb96b19c40e4116752e`, confirming the recorded SHA.

### Handoff Readiness acknowledgement

Project Manager, 2026-12-31. Re-read own context and the Contract at
`8efe75fe`. Verified at HEAD `8efe75f` on `development`:

- `development` at `e41c24c` integrated; `main` at `c4277be` untouched;
  `setup/syspilot-v0.15.0` retained; `.syspilot/project.toml` has
  `baseline_status = "verified"`, `source_commit` `805f89e4…`.
- Crew1 worktree detached at `8efe75f`; strict Sphinx build there exits 0.
- Ignore boundaries: `.jarvis/` (skills), `.syspilot/stats`, `.github/agents/`
  are ignored (`git check-ignore`).
- Actors `Admin`, `Crew1`, `Lab`, `Project Manager` present; 11 profile skills
  in `.jarvis/actors/skills/`.
- Ontology: `docs/Syspilot Ontology/ontology.toml` identical on `main` and
  `development`.

Open after closure (not Setup Goals): ontology-fit review requested by Admin
(owner: Project Manager, to be scheduled); `development` push (User decision;
`origin/development` is absent); optional `model-considerations.md` refresh
after the first Change.

### Setup Plan

Project `Syspilot` (the Core source repository itself, forked); release branch
`main`, integration branch `development`; all six `profile.toml` Contracts.

**User decisions (2026-12-31, in Admin's chat)**

- Skills install into `.jarvis/actors/skills/` and stay Git-ignored (local
  only); `.gitignore` is unchanged. Crew1 gets its own copy. A fresh clone has
  no profile skills.
- Differing files: upgrade to v0.15.0 keeping project edits.
- `.github/skills/syspilot.*` stays unchanged; repository tests run from it.
  This replaces an earlier "remove" answer. Repointing them is a later Change.
- Actor-creation tool: User enables `jarvis_createActor`.

**Dispositions**

- Role cards, Contracts, registries, instruction, coding guidelines, ontology,
  docs scaffold, `LICENSE`: retain the project copies. Those that differ from
  profile templates are unchanged since tag `v0.15.0`, so they are that
  release's own versions for this repository; no merge is applied.
- Create: 16 skill files (root and Crew1), `.syspilot/stats/`. `NOTICE`: n/a.
- `.syspilot/project.toml`: `source_tag`, `source_commit` to v0.15.0;
  `baseline_status` `preparing`, then `verified` after verification.
- `.gitignore` already ignores `.github/agents/`.

**Toolchain**

- `uv` 0.13.7 (Homebrew), Python 3.13 (uv-managed), Graphviz `/opt/homebrew/bin/dot`.
- New `.venv/` in the root and Crew1 from `docs/requirements.txt` (unpinned
  lower bounds, fetched from the configured package index); Sphinx-Needs 7+.
  Record resolved versions before verification. No docs env in Lab.

**Execution** — `.syspilot/setup_install.py` (ignored, local), SHA-256
`761a899660dcf462de12f7236ac464298c44cdbf072a53444cc2d254d5ef5c43`, run as
`uv run --no-project --python 3.13 python .syspilot/setup_install.py <phase>`.
`all --dry-run` on `b42cbc4`: exit 0, no collisions or blockers.

1. `install`: files, baseline, root `.venv`.
2. `worktrees`: detached `../syspilot.worktrees/Lab` and `/Crew1`, Crew1
   skills and `.venv`.
3. Jarvis calls: create Project Manager, `Research@Lab`, and Architect, Admin,
   Developer, Technical Writer, Tester, Quality in Crew1, no initial message;
   summaries are the rendered seeds. Admin's temporary context takes its seed.
   `jarvis.actors.openSessionOnCreate` is left unchanged. Declare resources
   `Crew1` (naming the worktree path, held by Project Manager for the full
   Contract, never acquired by Crew1 members), `main`, `development`,
   `release-slot`; acquire none.
4. Verify: source integrity, inventory, Actor registration, preservation,
   `python -m unittest discover -s tests`, and
   `sphinx-build -b html docs docs/_build/html -W --keep-going` with zero
   warnings.
5. Commit, then `integrate`: create local `development` from
   `origin/development` and fast-forward it to the Setup tip (brings the
   `main` history, 237 commits at dry run); sync Crew1 detached and build
   there. `main` is untouched.
6. Handoff to Project Manager.

**Authorization requested:** execution, the installations above, commits, the
local fast-forward of `development`, Crew1 sync and handoff. No push.

**Open blocker:** none. Actors were created after `jarvis_createActor` was enabled.

**Plan revision (2026-12-31, User-approved in Admin's chat):** after the plan
check, `origin/development` disappeared from the remote (`git ls-remote origin`
lists no `development`; a stale local `up/development` ref at `aadf3a0` belongs
to no configured remote and is unused). Step 5 now creates local `development`
from `main` and fast-forwards it to the Setup tip (`main` is an ancestor; no
history is rewritten); the script's `integrate` phase blocks if
`origin/development` reappears. `main` stays untouched; nothing is pushed.
Pushing `development` is left to the Project Manager and the User.

### Project Installation

2026-12-31, `install` phase, exit 0. 16 skill files in `.jarvis/actors/skills/`
match the pinned source (local only); all other installed files retained.
`.syspilot/stats/` created; baseline at v0.15.0, `preparing`. Root `.venv`:
Python 3.13.14, Sphinx 9.2.0, Sphinx-Needs 9.4.0, furo 2025.12.19,
myst-parser 5.2.1, graphviz 0.21.

Early check: strict build 0 warnings; 103 tests pass with `TMPDIR` resolved to
its physical path. Without that, two contract-statistics tests fail on macOS
(symlinked temp path, unchanged by Setup).

### Actors, Crew & Resources

2026-12-31. `worktrees` phase: `Lab` and `Crew1` detached under
`../syspilot.worktrees/`; Crew1 has 16 skill files and its own `.venv`
(Python 3.13.14, Sphinx 9.2.0, Sphinx-Needs 9.4.0).

Created through `jarvis_core_createActor` without an initial message (model
unset; `jarvis.actors.openSessionOnCreate` left unchanged):
`Project Manager` (root), `Research@Lab`, and `Architect@Crew1`,
`Admin@Crew1`, `Developer@Crew1`, `Technical Writer@Crew1`, `Tester@Crew1`,
`Quality@Crew1`. Each summary and `context.md` is the rendered profile seed
(`../skills` for root, `../../skills` for crew). Root `Admin` self-checked: its
context now begins with its seed. All role-card, guidelines and skill links
resolve; `jarvis_listActors` shows all nine addresses. No pre-existing memory
other than root `Admin`. `.jarvis/` and `.github/agents/` are Git-ignored; no
`Lab` docs env.

Resources declared, none acquired: `Crew1` (names its worktree path, Project
Manager holds it for the full Contract, Crew1 members never acquire it), `main`,
`development`, `release-slot`.

### Verification & Baseline

2026-12-31, on the Setup branch (root checkout):

- Source integrity: 16 installed skill files equal the pinned `805f89e` copies;
  `.syspilot/LICENSE` equals the pinned `LICENSE`; no `NOTICE` in the source.
- Inventory: all six `profile.toml` Contracts, eight role cards, instruction,
  coding guidelines, ontology and docs scaffold present; `.syspilot/stats/`
  exists and is ignored.
- Preservation: against the handover commit `4b5942c` only
  `.syspilot/project.toml` and this Contract changed; `.github/skills/`, role
  cards and Contracts are byte-unchanged.
- Strict documentation build (`sphinx-build -E -b html docs docs/_build/html
  -W --keep-going`): exit 0, **0 warnings**.
- `python -m unittest discover -s tests`: 103 tests OK (`TMPDIR` set to its
  physical path; see Project Installation).
- `project.toml` agrees with this record (v0.15.0, `805f89e`, `tool-dev`,
  `Syspilot`, `main`/`development`, six Contracts) and is set to `verified`.

### Integration & Crew1 Sync

2026-12-31:

- Local `development` created from `main` (`c4277be`) and fast-forwarded to
  `567a054`, the Setup branch tip; `main` untouched (`c4277be`), nothing pushed.
  `setup/syspilot-v0.15.0` is retained for recovery at the same commit.
- Committed `.syspilot/LICENSE` equals the pinned Core `LICENSE`; no `NOTICE`.
- `project.toml` is committed with `baseline_status = "verified"`.
- Crew1 detached at `567a054`, clean tree; its strict build (`sphinx-build -E
  -b html docs docs/_build/html -W --keep-going`, Python 3.13.14, Sphinx 9.2.0,
  Sphinx-Needs 9.4.0) exits 0 with **0 warnings**.

### Handoff Readiness

Handoff summary for Project Manager:

- Profile `tool-dev`, Core `v0.15.0` @ `805f89e`; project `Syspilot`; release
  branch `main`, integration branch `development` (local only, see below).
- Installed Contracts: contract-documents, change, update, release,
  process-change, model-considerations. Ontology: project's own, preserved, at
  `docs/Syspilot Ontology/ontology.toml`, bound by `needs_from_toml`.
- Actors: nine addresses registered; resources `Crew1`, `main`,
  `development`, `release-slot` declared and free.
- Open for Project Manager and the User: `development` has no remote branch
  (`origin/development` vanished after plan approval) and is unpushed; decide
  whether to push it. Profile skills are local-only in ignored
  `.jarvis/actors/skills/` and are not in a fresh clone; `.github/skills/` keeps
  the older `syspilot.*` skills that the tests use, so repointing them is a
  later Change.
- Please review the ontology fit.
- Optional: refresh `model-considerations.md` after the first Change with own
  statistics, or when model drift or offering changes occur.
- macOS: contract-statistics tests need `TMPDIR` set to its physical path.
