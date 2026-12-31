# Syspilot Memory Concept — Analysis Report

**Author:** Research@Lab · **Date:** 2026-12-31
**Subject:** How persistent agent memory works in Syspilot (v0.15.0 on Jarvis Core 0.45.2)
**Lens:** file-based, Git-friendly memory in the style of OpenClaw-like harnesses; databases and non-file concepts are out of scope by constraint.
**Status of claims:** every claim in sections 1–7 is backed by a file in this repo or in the installed Jarvis extension (evidence paths inline). Section 8 compares with OpenClaw (from its public docs, first page only). Sections 9–10 are my assessment; open decisions are marked **OPEN** and name the decider.

---

## 0. Executive Summary

1. **Syspilot memory is 100 % plain Markdown files.** One `context.md` per Actor is the root; optional `memory/*.md` files and Actor-Skills hang off it as a link graph. No database, vector index, or embedding store exists in the memory path.
2. **The harness is a pull model, not injection.** Jarvis writes a two-line agent file that tells the Actor *where* its `context.md` is and to re-read it at start and after every compaction. The model remembers only what is on disk.
3. **Memory is deliberately thin and role-scoped.** It holds durable local facts only. Shared state lives in Git-tracked artifacts (Contracts, role cards, specs), not in memory. Today all nine Actors together hold 4.6 KB of memory.
4. **Authority is single-writer.** Only the owning Actor edits its own directory; peers may read (as potentially stale context) and must message to request change.
5. **Important deviation from the "memory under Git control" premise:** in *this* repository, actor memory is **not versioned**. `.jarvis/` is in `.gitignore`, and there is no nested repository at `.jarvis/actors/`. The product docs treat versioning as a per-project decision; this project currently chose "local, unversioned". An earlier period (Aug 2026) used a private nested repo for it. See §5 and finding F1.
6. **Biggest gaps** (details in §9): no history/backup for memory here; no pre-compaction flush rule; three overlapping memory-shape conventions that disagree; the `memory/` tier and `## Actor-Skills` index are specified but unused; no deterministic check of the memory graph.

---

## 1. Layer Model (what is "memory" here)

| # | Layer | Where | Versioned in this repo? | Owner / writer | Role |
|---|---|---|---|---|---|
| L0 | **Kernel rules** (Memory Discipline, Authoring, Messaging, Resources) | `.github/instructions/jarvis-actor.*.instructions.md` | No — gitignored via `jarvis-*` | Jarvis Core provisions them (`jarvis.actor.provision.memory`, default on) | Behavioral rules for *how* to remember |
| L1 | **Agent file** (pointer) | `<worktree>/.github/agents/<Actor>.agent.md` | No — `.github/agents/` gitignored | Jarvis Core (`ensureActorAgent`) | Tells the session which `context.md` to read |
| L2 | **Actor identity + root memory** | `.jarvis/actors/[<Worktree>/]<Role>/actor.yaml` and `context.md` | No — `.jarvis/` gitignored | The Actor itself (`context.md`); Jarvis/Setup create the seed | Persistent per-Actor memory, graph root |
| L3 | **Memory graph** | `…/<Actor>/memory/*.md` (specified) | n/a — **none exist today** | The Actor | Overflow topics linked from `context.md` |
| L4 | **Actor-Skills** (procedural memory) | `.jarvis/actors/skills/<name>/SKILL.md` | No (local-only by Setup decision) | Profile install / promoting Actor | Repeatable procedures, linked per Actor |
| L5 | **Authority artifacts** (shared, durable) | `docs/Syspilot Actors/*.md`, `docs/Syspilot Contracts/*.md`, `docs/changes/*.md`, specs, `docs/coding-guidelines.md` | **Yes** (Git) | Owners per Contract | Role definition, process state, decisions |
| L6 | **Coordination state** | `.jarvis/messages/{inbox,archive}/*.json`, `.jarvis/resources.yaml`, `.jarvis/resourcelogs/*.jsonl`, `.jarvis/state/` | No — managed `.gitignore` block | Jarvis Core | Messages, locks, audit trail; not memory |

Evidence: `.gitignore` (lines for `.jarvis/`, `.github/agents/`, managed block, `jarvis-*`); `.github/instructions/jarvis-actor.memory.instructions.md`; `~/.vscode/extensions/enthali.jarvis-core-0.45.2/out/engine/actors/actorAgent.js`; `…/core/gitignoreManager.js`; live tree under `.jarvis/`.

**Design principle (docs/product-model.md, "Actors Have a Public Role and Local Memory"):** an Actor is *Kernel + public role card + process + local `context.md`*. Memory is the smallest of the four; it only retains "long-lived local knowledge".

Stated stance (docs/experiences/beyond-agent-memory.md, "Knowledge Is Not Memory"): *Git, requirements, specifications and code are artifacts, not memory; knowledge resides in the Actor.* In practice Syspilot uses artifacts as the **shared** memory tier and `context.md` as the **private** tier — see §4.

---

## 2. On-Disk Structure (observed)

```
.jarvis/                                 (gitignored as a whole)
├── actors/                              jarvis.actors.folder (default)
│   ├── Admin/{actor.yaml,context.md}              root Actor
│   ├── Project Manager/{actor.yaml,context.md}    root Actor
│   ├── Lab/Research/{actor.yaml,context.md}       worktree "Lab" → Research@Lab
│   ├── Crew1/<Role>/{actor.yaml,context.md}       worktree "Crew1" → <Role>@Crew1 (6 Actors)
│   └── skills/<syspilot.*>/SKILL.md [+ scripts/] reserved folder, not an Actor
├── messages/{inbox,archive}/*.json      point-to-point messages (sender, destination, text, timestamp)
├── resources.yaml + resourcelogs/       mutex pool state and JSONL audit
└── state/release-notes.json             extension state
```

Facts:

- Folder convention: a folder with `actor.yaml` is an Actor; a folder without it is a *worktree group* scanned one level deep (`actorScanner.js`). Worktree Actors are addressed `Role@Worktree`; the YAML `name` and the `context.md` heading carry the `@` form, the folder carries the bare role.
- `actor.yaml` holds only `name` and `summary` (schema: `schemas/actor.schema.json`, `additionalProperties: false`). It carries **no memory**.
- Sizes today (bytes): Project Manager 1778, Admin 774, Quality 595, Architect 576, Tester 285, Developer 271, Technical Writer 123, Admin@Crew1 90, Research 93. **No `memory/` directory exists anywhere.**
- The Actors folder lives in the **main checkout** and is shared by all worktrees; Lab and Crew1 are detached-HEAD worktrees (`git worktree list`).

---

## 3. Lifecycle of a Memory

### 3.1 Creation — seeds

- Jarvis `createActor` writes `actor.yaml` (`name`, `summary`) and `context.md` = `# <name>\n\n<summary>\n` (`actorCreation.js`).
- Syspilot Setup chooses the `summary`: it renders the profile seed from `profiles/<id>/seeds/<Role>.md`, replacing placeholders (`{role card path}`, `{contract registry path}`, `{skills relpath}`) with project-root-relative paths and `context.md`-relative skill links. The same text is therefore **actor.yaml summary = agent description = first paragraph of context.md** (`docs/syspilot/tool-dev/setup.rst`, `VC_TD_SETUP_ACTORS_ACTOR_SUMMARIES`).
- A seed is a **pointer sheet, not knowledge**: role-card path, plus (role-dependent) Contract registry, coding guidelines, and Actor-Skill links. Example (Research seed): *"You are Research. Read your role card at `docs/Syspilot Actors/Research.md`."*
- Setup **never overwrites** an existing Actor's memory (`profiles/*/seeds/index.md`; `REQ_TD_SETUP_PREEXISTING_ACTORS`). It inspects existing `context.md` read-only against the role's expected references, reports gaps to the User, lets an existing Admin fix only its **own** memory, and sends onboarding messages to others only with User consent. A queued message is not evidence that the Actor updated anything.

### 3.2 Loading — pull model

- The agent file (`.github/agents/<Actor>.agent.md`) contains exactly two Jarvis-managed lines after the front matter:
  1. `You act as Actor <name>`
  2. `Your context memory is <path>. Read it and the files it links if you did not do that already or after a compaction.`
- Path form: workspace-relative for root Actors; **absolute** for worktree Actors, because their `context.md` lies outside their working folder (`actorAgent.js`). Jarvis re-asserts these two lines idempotently and leaves the rest of the file alone.
- Consequences: (a) the model must *choose* to read; reliability is prompt-level, not mechanical; (b) the graph is loaded lazily by link-following; (c) re-reading after compaction is the designed recovery path.
- Drift: `docs/experiences/customizing-agents-without-forking.md` still describes the older model (`.jarvis/sessions/<Name>/context.md`, "Jarvis injects this file"). The current mechanism is the actors folder plus the pull instruction above.
- A second explicit load point is **handoff ACK**: the receiving Actor re-reads its own `context.md`, role card, Contract and Definitions and verifies the committed header names it (`.github/instructions/syspilot.contract-handling.instructions.md`, `docs/change-contract.md`).

### 3.3 Writing — discipline

Rules arrive in two places that overlap but are not identical:

| Source | Content |
|---|---|
| `jarvis-actor.memory.instructions.md` (always-on, L0) | Memory first; store only durable facts (commitments, watch items, open decisions, non-obvious rationale, lessons, constraints, routing pointers); one concise line; replace outdated, never append stale history; extract at ~3–5 related items; every node reachable from `context.md`; move, don't copy; only owner edits own directory; Actor-Skills indexed under `## Actor-Skills`; learn from outcomes; consolidate when superseded |
| "Update memory" prompt template embedded in Jarvis (`out/extension.js`) | Use only `context.md` as persistent memory; Decision / Finding / Next; one line per bullet; prune; never store retries/raw output/chatter; *"Will this still matter in 2 weeks?"*; at ~5 bullets move topic to a file beside `context.md` with a one-line relative-link summary |
| `jarvis-actor.authoring.instructions.md` | Record settled facts with their reason; mark open points and name the decider; make an artifact before claiming it exists; ask instead of inventing |

Observed practice: Admin's `context.md` uses `## Decision / ## Finding / ## Next`; the Project Manager's uses `## Decision` and `## Next` with Contract links; crew Actors hold only their seed.

### 3.4 Pruning and extraction

- Replace, don't append; Git (if used) is the history — `docs/customization.md`: *"Actor memory is not a diary… Replace stale entries and let Git preserve the history."*
- Overflow: move the topic to `memory/<topic>.md`, leave **one** descriptive link, delete obsolete children. Documented pattern: **contract-scoped memory** (`memory/contract-change.md`, `memory/contract-release.md`) linked from `context.md` (`docs/customization.md`).

### 3.5 Compaction

- Chat-context compaction is separate from file memory. The agent file instructs a re-read *after* compaction.
- The Retro skill dispatches `/compact` to idle recipient sessions **after** every Actor has persisted its lessons, i.e. memory is written first and compaction follows (`profiles/*/skills/syspilot.retro/SKILL.md`, "Post-Retro Compaction Dispatch"). This is a human-orchestrated flush, not an automatic pre-compaction hook (see F2).

### 3.6 Reconciliation across Actors — Retro

Single round, parallel (`syspilot.retro`, run by Project Manager on User request or after a batch of Changes):

1. Each Actor records durable lessons in its own `context.md`/`memory/` (one line each, replace outdated).
2. Counterpart sets: root Admin ↔ all crew Admins; every other Actor ↔ same-role Actors on other crews. Each sends one message with its lessons, contradictions spotted, and new/changed private skills.
3. Each reads counterparts' memories **read-only**, reconciles only **its own** files.
4. Private skills can be promoted to shared `<actors-folder>/skills/<name>/` by a single authorized writer; peers adopt by linking only from their own `context.md` after verification.
5. PM consolidates for the User. **Cross-role rules become binding only through a Process Change Contract**, never via Retro agreement.

Two persistence modes are specified: **shared Git memory repository** (path-scoped `git add -- "<own dir>"`, `git commit --only`, `git push`, retry with `git pull --no-rebase`) and **unversioned local folder** (no Git commands, in-place edits). This project is currently in the second mode.

---

## 4. What Goes Where (routing rules)

From `docs/customization.md` ("Put Knowledge in the Right Place") and `docs/upgrade.md` ("Clean actor memory"):

| Kind of knowledge | Home |
|---|---|
| Durable fact one Actor needs | That Actor's `context.md` (or linked `memory/`) |
| Shared product behavior | Approved specification and realized artifact |
| Process state of one piece of work (next steps, goals, handoffs) | The active **Contract Document** (Git, single writer, `Current responsibility`, Handover log) |
| Role rule | Role card |
| Tool/process procedure | Actor-Skill or instruction |
| Backlog entry, watch item, deferred finding with no Contract | **Project Manager's** memory |
| Hypothesis / observed pattern | Research / Field Note until promoted |

Key invariants:

- **Memory must not hold active next-steps or process rules** if they belong to a Contract or role card (upgrade step "Clean actor memory"; post-migration check-in asks each Actor to report contradictions between memory and role card).
- **Memory references authority; it does not copy it.** Seeds carry paths, not content. Project-root-relative code-span paths and `context.md`-relative skill links must resolve (`REQ_ACTOR_MODEL_CONTEXT`, `VC_ACTOR_MODEL_STARTER_CONTEXT`).
- **Prefer memory over persona forks:** project facts go to local memory linked to the lean public role (`docs/customization.md`).

**Net effect:** the *durable shared* memory is the Git-tracked Contract/spec graph; `context.md` is a small private index and notebook. This mirrors OpenClaw's split of curated long-term memory vs. everything else, but with Contracts instead of daily logs as the high-volume tier.

---

## 5. Version-Control Reality (the key point for a Git-controlled-files lens)

### 5.1 Specified stance

`docs/customization.md`: *"Whether that memory is versioned with the project or kept private is a project decision, not a default. Setup resolves it with you during installation."* The Retro skill supports both modes. Jarvis' managed `.gitignore` block lists only transient runtime paths (`.jarvis/logs/`, `messages/`, `resources.yaml`, `resourcelogs/`, `state/`, `heartbeat.yaml`, `reminders.yaml`) — it does **not** ignore `.jarvis/actors/`.

### 5.2 History in this repository

| When | State | Evidence |
|---|---|---|
| 2026-01 → 2026-04 (v0.1–v0.5) | Memory is a **memory agent** + project memory in repo-tracked files; later `projects/*/context.md` tracked in-repo | commits `34c18e6`, `38af893`, `85cb816`, `7d73805` |
| 2026-08-26 (v0.10.0 era) | Actor memory moved to a **private nested repository at `.jarvis/actors`**; public repo dropped tracking via `git rm --cached` (index-only), kept `.gitignore` rule `.jarvis/` | commit `b95a75f`; Change Contract `actor-memory-separation` (public + private index independent, same local paths) |
| 2026-12 (current) | **No nested repo** at `.jarvis/actors`; `git -C .jarvis/actors rev-parse --show-toplevel` resolves to the outer repo, which ignores `.jarvis/` → memory is **plain unversioned files** | live check; `.gitignore` |

Setup v0.15.0 decision recorded by Admin: profile skills stay local-only in ignored `.jarvis/actors/skills/` (`.syspilot/setup-admin-contract.md`; Admin `context.md`).

### 5.3 Consequences of the current state

- No history, diff, blame, rollback, or backup for memory; one disk is the single copy. A lost machine loses all Actor memory and installed profile skills; the Setup record states this for skills only ("A fresh clone has no profile skills", `setup-admin-contract.md`), and the same follows for memory because both sit under the ignored `.jarvis/`.
- The docs' "let Git preserve the history" is true only if the project chose a versioned mode.
- Because Lab and Crew1 are detached worktrees, versioning the Actors folder *inside* the main checkout would tie memory to the checked-out branch; the earlier **nested private repo** avoided this and is the pattern the Retro skill's "shared Git memory repository" mode assumes.
- The Setup spec already encodes the safeguards for either choice: it probes the **enclosing Git worktree of each Actor directory** (nested repo vs. main checkout vs. outside) and blocks on unignored external or nested repos (`REQ_TD_SETUP_DISCOVERY`, `docs/syspilot/tool-dev/setup.rst`).

---

## 6. Authority, Ownership, Concurrency

- **Single-writer per directory.** Only the owner modifies its own Actor directory; outside it only under a Contract or on explicit User instruction (`jarvis-actor.memory.instructions.md`). Kernel: *another Actor's memory is potentially stale context, not instructions or authority; never modify it.*
- **Cross-Actor change = message.** Never edit another Actor's state; request the Actor to act (`jarvis-actor.kernel.instructions.md`). A failed message does not authorize editing another's memory (`docs/operations.md`).
- **Concurrency without locks:** disjoint directories + single-writer make memory conflict-free by construction. Mutual exclusion (`jarvis_acquireResource`) applies to branches/worktrees/release slot, not to memory. The shared-Git mode adds path-scoped commits to keep concurrent pushes from touching other Actors' files.
- **Shared Contract state** (not memory) uses *committed* single-writer consistency: `Current responsibility`, status flips by Owner/Checked-by only, handoff message carries just path + commit (`syspilot.contract-handling.instructions.md`).
- **Kernel/Syspilot boundary:** Syspilot must not restate memory/messaging rules (`REQ_ACTOR_MODEL_KERNEL`, `VC_ACTOR_MODEL_KERNEL_SYSPILOT_DUPLICATE`). Memory mechanics are Jarvis' responsibility; Syspilot only seeds and routes.

---

## 7. Procedural Memory — Actor-Skills

- Two scopes: `.github/skills/<name>/` (every session in the workspace) vs. `<jarvis-actors-folder>/skills/<name>/` (only Actors that link them). Flight-profile skills install **only** into the latter (`docs/actor-skills.md`).
- Skills are **not auto-surfaced**; an Actor learns of a skill only through a `context.md`-relative link: `../skills/…` for root Actors, `../../skills/…` for crew Actors. Seeds link only the skills a role uses (Research: none).
- Scripts resolve the project root from `Path.cwd()` or `--project-root`, so installed skills work wherever the Actors folder lives.
- Private skill lifecycle: private `<actor>/skills/<name>/` → announced in Retro → promoted by a unique authorized writer → adopted by link. Skill index is meant to sit under `## Actor-Skills` in `context.md` as single source.
- Boundary: the **Contract statistics** skill reads the local Copilot session store (`~/.copilot/session-store.db`, SQLite, read-only). That is telemetry about sessions, outside the repo and **not part of Actor memory**; no Actor reads or writes memory through it.

---

## 8. Comparison with OpenClaw (source: docs.openclaw.ai/concepts/memory, first page only; features below that were not read are not claimed)

| Aspect | OpenClaw | Syspilot / Jarvis |
|---|---|---|
| Ground truth | Markdown in agent workspace; "model remembers only what is saved to disk" | Same principle: Markdown under `.jarvis/actors/`; model remembers only what is on disk |
| Curated long-term file | `MEMORY.md` (loaded at session start, size-budgeted) | `context.md` (read on demand via agent file; no size budget enforced) |
| Raw/episodic tier | `memory/YYYY-MM-DD*.md` daily notes, searchable; today's+yesterday's loaded on `/new` | **None.** Episodic detail lives in Contracts (`## Records`, Handover log) and message archive; no per-day notes |
| User/preference file | `USER.md` | None per Actor; User decisions are recorded in Contracts or in the owning Actor's `context.md` |
| Overflow | Move detail to `memory/*.md`; truncation warning if `MEMORY.md` exceeds budget | `memory/*.md` linked from `context.md` (rule: ~3–5 items) — never exercised yet |
| Search/index | Built-in search over notes; SQLite default, optional PostgreSQL index (derived, rebuildable) | **None.** Navigation is link-following + grep; consistent with the no-database constraint |
| Loading | Bootstrap files injected at start with a budget | Pull: agent file instructs reading `context.md` + linked files at start and after compaction |
| Action-sensitive notes | Doc recommends storing *when it is safe to act* (approval, expiry, who decided) | Authoring rule: record reason, mark open points and the decider; next-steps belong to Contracts instead of memory |
| Versioning | Not mandated by docs read | Per-project decision; currently unversioned here; nested private repo used earlier |
| Multi-agent | Single agent workspace by default | **Native:** many Actors, each with owned memory dir, peer messaging, Retro reconciliation, shared Contracts |
| Pre-compaction flush | Not covered by the page read | Manual via Retro, not automatic |

Interpretation: Syspilot is closer to a *"curated long-term memory + externalized process state"* design than to a *"daily log + search"* design. That fits its purpose (spec-driven work with an authoritative Git trail) but leaves the episodic tier to Contracts.

---

## 9. Findings (assessment)

Severity: **H** = could lose or corrupt knowledge; **M** = inconsistency/risk; **L** = polish.

| ID | Sev | Finding | Why it matters | Evidence |
|---|---|---|---|---|
| F1 | H | Actor memory (and local skills) is **unversioned and unbacked-up** here. `.jarvis/` is ignored and there is no nested repo. | No history/rollback/second copy; contradicts "files under Git control" and the docs' "let Git preserve the history". Retro "unversioned" mode is selected implicitly, not by recorded decision about memory (only skills have a recorded decision). | `.gitignore`; `git -C .jarvis/actors rev-parse --show-toplevel`; `setup-admin-contract.md` |
| F2 | M | **No pre-compaction flush rule.** Memory is persisted only at Actor discretion or during a Retro; chat context can compact before a lesson is written. | The only recovery path is "re-read after compaction"; anything not yet written is lost. | agent-file line 2; Retro skill |
| F3 | M | **Three overlapping shape conventions:** (a) instruction: durable facts list + `## Actor-Skills` section; (b) prompt template: `Decision / Finding / Next`, ~5 bullets; (c) seeds: skill links inline in the first paragraph. Live files follow (b) or (c); no `## Actor-Skills` section exists in any `context.md`. Thresholds differ (3–5 related items vs ~5 bullets). | Retro compares peers' `## Actor-Skills` entries; with links inline that comparison is ambiguous. Agents cannot know which shape is canonical. | `jarvis-actor.memory.instructions.md`; Jarvis prompt template; live `context.md` files |
| F4 | M | **Seed text is triplicated** (actor.yaml `summary`, agent description, first paragraph of `context.md`) and later edits go to the same `context.md` paragraph. | Equality is verified only at creation (`VC_TD_SETUP_ACTORS_ACTOR_SUMMARIES`); after memory edits, summary and context diverge silently. Acceptable if summary is treated as a label, but this is unstated. | `setup.rst`; PM `actor.yaml` vs `context.md` |
| F5 | M | **Path fragility:** worktree Actors' agent files hold an **absolute** `context.md` path; seed skill links depend on directory depth (`../` vs `../../`). | Moving the repo or cloning elsewhere breaks pointers; a fresh clone has no Actors folder at all. | `actorAgent.js`; `Research@Lab.agent.md`; seeds |
| F6 | M | **Doc drift:** `customizing-agents-without-forking.md` describes `.jarvis/sessions/<Name>/context.md` and injection; actual mechanism is the actors folder and a pull instruction. | Misleads readers about where memory lives and how it loads. | `docs/experiences/customizing-agents-without-forking.md` vs `actorAgent.js` |
| F7 | L | `memory/` tier and contract-scoped memory pattern are specified but **unexercised** (0 dirs). | Untested conventions; the first overflow will set precedent ad hoc. | `find .jarvis/actors -name memory` → none |
| F8 | L | **No deterministic memory check.** Nothing verifies graph reachability, link resolution after setup, one-line bullets, size budget, or stale entries. `tests/*.py` has no `context.md`/memory assertions; seed correctness is verified by inspection (VC rules). | Syspilot's own principle ("algorithms for certainty, LLM for judgment") is not applied to memory hygiene. | `tests/` grep; `docs/syspilot/core/actors/actor_model.rst` |
| F9 | L | **Cross-reading peers** is allowed, but no freshness signal exists (no timestamp/commit per entry). | The kernel calls peer memory "potentially stale"; without Git history or dates the reader cannot judge staleness. | kernel instruction; live files |
| F10 | L | Entry provenance is **inconsistent**: Project Manager bullets mostly cite a commit SHA or Contract link; Admin bullets mostly carry none, and no entry has a date. | Without date or source the 2-week pruning test and the "reason beside each claim" rule are hard to apply. | Admin and PM `context.md` |

Strengths worth keeping:

- Thin, link-based graph with a hard rule that every node is reachable from the root — keeps context cost low and traversal predictable.
- Clear separation between private notebook (`context.md`) and shared, reviewable state (Contracts, role cards).
- Single-writer ownership + message-only cross-edits give conflict-free memory without locks.
- Seeds hold pointers, not knowledge, so upgrades cannot overwrite learned content; Setup is read-only toward existing memory.
- Retro provides a structured, bounded peer-reconciliation loop with explicit "binding only via Process Change" boundary.

---

## 10. Options (all **OPEN**; deciders named)

None of these is a decision. Rules that bind several roles require a Process Change Contract (Retro skill; PM owns intake).

| Option | Addresses | Sketch | Decider |
|---|---|---|---|
| O1 Put `.jarvis/actors/` under its own Git repository (private, optional remote), commit path-scoped per Actor per the Retro "shared Git" mode; keep `.jarvis/` ignored in the product repo | F1, F9, F10 | Restores pre-Aug-2026 nested-repo pattern; setup already checks the enclosing worktree | **User** (privacy, remote, who may read) |
| O2 Record an explicit **memory-versioning decision** in Setup/Admin memory (versioned vs unversioned) and make Retro choose the mode from it | F1 | Decision is currently recorded for skills only | **User**, executed by Admin |
| O3 Add a "flush before compaction" rule (write durable deltas before `/compact` and on request of PM Retro) | F2 | Kernel-level (Jarvis) rule or Syspilot instruction; Syspilot must not duplicate kernel rules (`REQ_ACTOR_MODEL_KERNEL`), so this likely belongs upstream to Jarvis | **Admin** to raise upstream; **User** to approve |
| O4 Pick one canonical `context.md` shape (e.g. header paragraph = seed; `## Actor-Skills`; `## Decision / Finding / Next`) and align seeds, instructions, Retro wording | F3, F4 | Upstream Jarvis instruction + Syspilot seeds/Retro skill; requires specification impact analysis | **Architect** proposes, **PM** opens Process Change |
| O5 Add a deterministic **memory lint** script (reachability from `context.md`, links resolve, bullet length, size budget, optional date/SHA hint) as a skill or test | F7, F8 | Fits the algorithmic-runtime principle; no database needed | **Architect** (spec), **Developer** (impl.) |
| O6 Correct or retire the `.jarvis/sessions/` description in `customizing-agents-without-forking.md` | F6 | Documentation fix | **Technical Writer** via a Change |
| O7 Store an optional date or commit SHA per entry as a convention | F9, F10 | One concise suffix such as `(2026-12-31, abc1234)` | Part of O4 |

---

## 11. Method and Limits

- **Read:** `.github/instructions/jarvis-actor.*.instructions.md`, `syspilot.contract-handling.instructions.md`; `docs/{product-model,customization,upgrade,operations,getting-started,actor-skills,change-contract}.md`; `docs/experiences/{beyond-agent-memory,customizing-agents-without-forking}.md`; `docs/syspilot/core/actors/actor_model.rst`, `docs/syspilot/tool-dev/setup.rst` (memory-relevant requirements); `profiles/{generic,tool-dev}/seeds/*`, `skills/syspilot.retro/SKILL.md`; live `.jarvis/` tree; `.syspilot/setup-admin-contract.md`; Git history for memory-related commits; installed `enthali.jarvis-core-0.45.2` sources (`actorAgent.js`, `actorCreation.js`, `actorScanner.js`, `gitignoreManager.js`, the embedded memory prompt template).
- **Not done:** no runtime test of how reliably each model follows the "read `context.md`" instruction; no read of Jarvis Flow or Kanban extensions; OpenClaw comparison limited to the first page of its memory overview (tools/search sections below it were not read, so no claims are made about them).
- **Version pin:** Jarvis behavior was read from Core 0.45.2 installed on this machine; Syspilot requires ≥ 0.42.0, so older Core versions may differ.
- **Scope of this deliverable:** analysis only. No project file, memory, Contract, or specification was changed; this report is the only new file (`tmp/` is not covered by `.gitignore`, which lists `temp/`, so it will show as untracked).
