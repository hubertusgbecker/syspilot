# Change Contract: Ontology Profile Alignment

**Status:** active<br>
**Definitions:** `docs/Syspilot Contracts/change.md`. Read it first; this Contract applies.<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** none (Intent & Release released by User)<br>
**Created:** 2026-12-31<br>
**Assigned crew:** Crew1<br>
**Branch:** n/a (committed directly on `development` before this Contract; see Records)<br>
**Operation Mode:** user-guided<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|
| 2026-12-31 10:20 | Project Manager | User | Contract created retroactively for commit `f745cf1`; requests `Intent & Release` check |

## Resources

| Resource | Held by | Status |
|---|---|---|
| Crew1 | Project Manager | not held (acquired at start gate) |
| development | Project Manager | released |

## Intent

**Intent:** Align the project ontology `docs/Syspilot Ontology/ontology.toml` and `ontology.md` with the tool-dev profile. Add the `design` type, the `details` link, the widened `verifies` target, and the design warnings and schemas. Profile skills and artifacts already reference `design`, so the project ontology must define it.<br>
**Oracle:** The strict documentation build exits 0 with 0 warnings at the integrated commit, in both the main checkout and Crew1. The ontology tests pass. `design` and `details` are defined in the project ontology with the same rules as in `profiles/tool-dev/ontology/ontology.toml`.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Intent & Release** | Project Manager | Intent, Oracle, mode, and branch are recorded; User releases the Contract. | User | checked @ 8518bda |
| **Architecture & Specification** | Architect | `### Impact` records the query and a disposition for every reported Need. The ontology change matches the profile design and the existing link conventions. | Quality | open |
| **Design Review** | Developer | n/a (the ontology content is the profile definition; no alternative design was proposed) | Architect | n/a |
| **Infrastructure Impact** | Admin | `### Infrastructure & Tooling` records the assessment of the build and tooling that read the ontology. | Quality | open |
| **Implementation** | Developer | Commit `f745cf1` realizes the specification. | Quality | open |
| **User Documentation** | Technical Writer | `ontology.md` documents `design` and `details` and the strict build is clean. | Quality | open |
| **Example Sync** | Technical Writer | The project ontology matches `profiles/tool-dev/ontology/ontology.toml` except for the project description and comments. | Quality | open |
| **Acceptance Testing** | Tester | Strict build and `tests/test_ontology_and_needs_graph.py` and `tests/test_quality_analyzers.py` pass. | Quality | open |
| **User Validation** | Quality | Observable outcome is presented from Crew1 and accepted directly by User. | User | open |
| **Integration & Closure** | Project Manager | All other active Goals are checked; locks released; statistics recorded. | — | open |

## Records

### Impact

Impact query: not yet run. Architect records start IDs `design`, `details`, and `verifies`; direction both; depth 2.

| Artifact or Need | Disposition | Rationale | Commit |
|---|---|---|---|

### Architecture Decision Records (ADR)

| Decision | Rationale | Commit |
|---|---|---|

### Design Decision Records (DDR)

| Decision | Rationale | Commit |
|---|---|---|

### Process Deviation

The ontology change was committed directly on `development` (`f745cf1`) without a Change Contract and without a feature branch. This Contract was created afterwards to restore process conformance. The commit is not rewritten, because `development` was pushed to `origin` on 2026-12-31.

### Verification

| Owner | Command, walkthrough, or review | Outcome | Commit |
|---|---|---|---|
| Project Manager | `.venv/bin/sphinx-build -b html docs <out> -W --keep-going -q` in the main checkout | exit 0, 0 warnings | f745cf1 |
| Project Manager | `.venv/bin/sphinx-build -b html docs <out> -W --keep-going -q` in Crew1 | exit 0, 0 warnings | f745cf1 |
| Project Manager | `.venv/bin/python -m unittest tests.test_ontology_and_needs_graph tests.test_quality_analyzers` | 29 tests OK | f745cf1 |

### Infrastructure & Tooling

| Surface | Change or assessment | Rationale | Commit |
|---|---|---|---|

### Findings & Final Approval

| Round | Severity | Goal | Owner | Finding or approval | Commit |
|---|---|---|---|---|---|
