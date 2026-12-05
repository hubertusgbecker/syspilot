Migration Contract
==================

.. req:: Migration Contract Example
   :id: SYSP_REQ_MIGRATION_CONTRACT
   :status: approved
   :implements: SYSP_US_MIGRATION_CONTRACT
   :specializes: SYSP_REQ_CONTRACT_DOCUMENTS
   :realized_by: docs/Example Contracts/migration.md

   Syspilot shall provide an optional Migration Contract example for moving a
   codebase from one language to another. The example shall live at
   ``docs/Example Contracts/migration.md``, this project's copy at
   ``docs/Syspilot Development Contracts/migration.md``, and both shall be listed
   in their folder's registry. It shall:

   - declare the inherited process fields and shared rules, require Change and
     Contract Documents, and gain adopter authority only when installed;
   - define eight phases in order: feasibility, judge, map and rules, stress
     test, translation, compile, run and behavior matching, post-parity; each
     phase shall start only after its own User-owned sign-off gate is
     ``approved``, and ``Contract release`` shall not stand for any phase gate;
   - give each of the nine existing Actors its role in the artifact table and
     add no Actor for migration;
   - state the standing rules taken from the Code Migration Kit: the rulebook
     is read-only inside any loop and amended only between batches; reviewers
     are adversarial, separate from the implementer and read-only; a failure
     seen repeatedly is treated as a rule defect; the old code is the
     specification and stays runnable until behavior matching is done; an
     unknown case takes the most conservative translation with a greppable
     marker; and an expensive check runs only in its own phase;
   - require a judge validated against the original code and against
     deliberately defective variants before translation starts;
   - provide a rulebook template, a gap-inventory template with fixed columns,
     a deviation log and an evidence manifest whose results use the values
     ``passed``, ``failed``, ``unsupported`` and ``not verified``;
   - require the evidence manifest to record, besides the per-phase fields, the
     source language, the target language, the migration mode (structure
     preserving or redesign, as decided in phase 0), the environment with the
     toolchain versions used, and the licence of every generated artifact;
   - define in phase 2 the formats of the edge list, the node list, the order and cycle files,
     the optional groups file, the work manifest and the ``--sub`` substitution
     (rules apply one after the other, in order, and must not overlap), in the
     words of ``SYSP_REQ_MIGRATION_MAP``, so that the order can be computed by
     hand when the skill is absent; and name a Syspilot checkout with the skill,
     ``NOTICE`` and ``LICENSES/Apache-2.0.txt`` as a prerequisite;
   - state that a Change Contract for work on parts that are not migrated has
     its own owner and gates and changes no phase or gate of the migration;
   - require proof that the blocks of standing rule 5 work: the Admin tries,
     with a harmless probe (a disposable copy or a command without effect), one
     command of each blocked class (compiler, long test run, mutating version
     control, plus any class the adopter adds) and records the refusal as an
     evidence manifest row before the Gate 3 request and before the first
     phase 6 fix loop; a block counts only if it refuses the class by its
     effect, so the row names a bypass tried (an absolute path or an alias) and
     its refusal; the second proof also shows that the compiler block lifts for
     the build owner in phase 5 and returns after it; Quality reads the row
     against the probe; each proof holds
     only at the time of the probe; the gate stays a User row; a waiver is a
     Deviation Log entry with a reason, confirmed by the User at the gate, with
     the manifest result ``not verified``, and a silent omission is an error;
     a probe in which a command is not refused and no waiver is intended
     records the result ``failed`` and the phase does not start; the build
     owner's rebuild and a commit at the end of a batch are not inside a
     blocked loop;
   - name the Code Migration Kit as source and carry the Apache-2.0 notice for
     the material taken over; and
   - leave out the kit's tool settings file, build daemon, queue runner, cost
     log, language mappers, example run and fixtures, and the User's draft
     control store, adapter and sandbox policy; the proof of the blocks is
     text only and names no tool or settings file.

.. vc:: Migration Contract is listed and installable
   :id: SYSP_VC_MIGRATION_CONTRACT_1
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_CONTRACT

   The example exists in both Contract folders and both registries, the Setup
   selection table lists it as optional with its dependencies, and the
   documentation builds without warnings.

.. vc:: Migration Contract has eight phases with User gates
   :id: SYSP_VC_MIGRATION_CONTRACT_2
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_CONTRACT

   The artifact table has one phase row and one User-owned gate row for each of
   the eight phases, and states that Contract release replaces no gate.

.. vc:: Migration Contract assigns the nine Actors and adds none
   :id: SYSP_VC_MIGRATION_CONTRACT_3
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_CONTRACT

   Each of the nine existing Actors owns at least one row; no other owner
   appears; no tenth role card exists.

.. vc:: Migration Contract carries the standing rules and templates
   :id: SYSP_VC_MIGRATION_CONTRACT_4
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_CONTRACT

   The text states each standing rule, the judge validation, the Change
   relation, the rulebook and inventory templates, the deviation log and the
   four result values; a reviewer's recorded reading confirms each against the
   source in the kit.

.. vc:: Migration Contract manifest records language, mode, environment and licences
   :id: SYSP_VC_MIGRATION_CONTRACT_6
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_CONTRACT

   The evidence manifest in both copies names source language, target language,
   migration mode, environment with toolchain versions, and the licence of each
   generated artifact, and the template shows where each is entered.

.. vc:: Migration Contract names its source and leaves out tool parts
   :id: SYSP_VC_MIGRATION_CONTRACT_5
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_CONTRACT

   The Contract files name the kit with the licence name and URL, and the
   repository notice and ``LICENSES/Apache-2.0.txt`` carry the full text; none of the left-out parts is present in the example.

.. req:: Migration Map Skill
   :id: SYSP_REQ_MIGRATION_MAP
   :status: approved
   :implements: SYSP_US_MIGRATION_CONTRACT
   :specializes: SYSP_REQ_MIGRATION_CONTRACT
   :realized_by: .github/skills/syspilot.migration-map/scripts/migration_map.py

   The skill ``syspilot.migration-map`` shall compute, deterministically and
   with the standard library only, the migration order and the work manifest
   from an edge list. It shall not extract edges from source code, because
   that depends on the language. Its script has two subcommands.

   ``order --edges FILE --out DIR [--nodes FILE] [--groups FILE]``

   - ``--edges`` is tab-separated with the header ``from`` and ``to``; each row
     means that ``from`` depends on ``to``. Duplicate rows count once.
   - ``--nodes`` lists one path per line, so files without edges are part of
     the order; without it the nodes are those named in the edges. When given,
     an edge naming a path that is not listed is an error.
   - ``order.txt`` has the first line ``# migration order: one batch per line,
     dependencies first``; then one batch per line, its paths sorted and joined
     by a tab. A batch is a strongly connected component. A batch comes after
     every batch it depends on; batches that do not depend on each other are
     ordered by their first path, so the same input gives the same bytes.
   - ``cycles.txt`` has the first line ``# strongly connected components > 1
     file: N`` and then one line per component of more than one path, sorted
     as in ``order.txt``. An edge from a path to itself is not a cycle.
   - ``--groups`` is tab-separated, one ``path`` and ``group`` per row, covering
     every node. The script then also writes ``group-cycles.txt`` in the same
     form for the graph of groups, ignoring edges inside a group; its first
     line reads ``# strongly connected components > 1 group: N``.

   ``manifest --order FILE --out FILE --sub OLD=NEW [--sub OLD=NEW ...]``

   - It reads ``order.txt``, skips blank and ``#`` lines, and writes a
     tab-separated file with the header ``source`` and ``target`` and one row
     per path in order. Each ``--sub`` is a plain string replacement applied
     in the given order.
   - It refuses to write when a target equals its source.

   Both subcommands shall exit non-zero, write a diagnostic to standard error
   and create no output file for a missing input, a row without two columns, a
   missing header, a node missing from ``--groups``, an unlisted edge node
   with ``--nodes``, or a ``--sub`` without ``=`` or with an empty left side.
   The skill guidance shall state that edge extraction stays with each
   migration, checked by two separate reviewers, and shall match the tested
   behavior.

.. vc:: Order puts dependencies first and is deterministic
   :id: SYSP_VC_MIGRATION_MAP_1
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_MAP

   Fixtures with a chain, independent files, an isolated file given through
   ``--nodes`` and duplicate edges give the expected ``order.txt``; two runs
   give identical bytes.

.. vc:: Cycles are batches and self-edges are ignored
   :id: SYSP_VC_MIGRATION_MAP_2
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_MAP

   A fixture with a three-file cycle gives one batch and one ``cycles.txt``
   line; a self-edge gives neither.

.. vc:: Group cycles are reported separately
   :id: SYSP_VC_MIGRATION_MAP_3
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_MAP

   A fixture without file cycles but with a cycle between two groups gives an
   empty ``cycles.txt`` and a ``group-cycles.txt`` with that cycle.

.. vc:: Manifest follows the order and refuses unchanged targets
   :id: SYSP_VC_MIGRATION_MAP_4
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_MAP

   A fixture gives the expected ``source`` and ``target`` rows in order; a
   substitution that leaves a target equal to its source exits non-zero and
   writes no file.

.. vc:: Migration map failures are explicit and leave no output
   :id: SYSP_VC_MIGRATION_MAP_5
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_MAP

   Each listed error case exits non-zero with a diagnostic and no output file.

.. vc:: Migration Contract formats agree with the migration map skill
   :id: SYSP_VC_MIGRATION_CONTRACT_7
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_CONTRACT

   The formats of ``edges.tsv``, ``nodes.txt``, ``order.txt``, ``cycles.txt``, ``manifest.tsv``,
   the groups file and the ``--sub`` rules in both copies of the Contract match the formats that
   ``SYSP_REQ_MIGRATION_MAP`` and the skill guidance state.

.. vc:: Migration Contract requires proof of the rule 5 blocks
   :id: SYSP_VC_MIGRATION_CONTRACT_8
   :status: approved
   :verifies: SYSP_REQ_MIGRATION_CONTRACT

   Both copies of the Contract require the probe proof before the Gate 3
   request and before the first phase 6 fix loop, name the Admin as prover and
   Quality as reader of the row, state that a proof holds only at probe time,
   state that a block counts only if it refuses by effect with a bypass named
   in the row, state that the second proof shows the compiler lift and return,
   state the waiver form, and are identical.
