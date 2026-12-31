# Change Contract: Contract Statistics Symlink Fix

**Status:** active<br>
**Definitions:** `docs/Syspilot Contracts/change.md`. Read it first; this Contract applies.<br>
**Current responsibility:** Project Manager<br>
**Current blocker:** User release of `Intent & Release`, and the User decision on `.github/skills` in Records<br>
**Created:** 2026-12-31<br>
**Assigned crew:** Crew1<br>
**Branch:** n/a (cherry-picked directly onto `development` before this Contract; see Records)<br>
**Operation Mode:** user-guided<br>

## Handover log

| Date-Time | From Actor | To Actor | Note |
|---|---|---|---|
| 2026-12-31 10:20 | Project Manager | User | Contract created retroactively for commit `3be0f19`; requests `Intent & Release` check and decision on `.github/skills` |

## Resources

| Resource | Held by | Status |
|---|---|---|
| Crew1 | Project Manager | not held (acquired at start gate) |
| development | Project Manager | released |

## Intent

**Intent:** `syspilot.contract-statistics` resolves symbolic links in stored session paths, so the statistics unit tests pass on macOS, where the temporary directory is `/var`, a symlink to `/private/var`. The fix is the upstream commit `0a624a3`, cherry-picked as `3be0f19`.<br>
**Oracle:** `.venv/bin/python -m unittest discover -s tests` exits 0 with 103 tests at the integrated commit, on macOS. The skill copies in `profiles/` and `.github/skills/` carry the same script, as the User decides in Records.

## Goals

| Goal | Owner | Oracle | Checked by | Status |
|---|---|---|---|---|
| **Intent & Release** | Project Manager | Intent, Oracle, mode, and branch are recorded; User releases the Contract and decides the `.github/skills` question below. | User | open |
| **Architecture & Specification** | Architect | `### Impact` records the query and a disposition for every reported Need. The path-resolution change matches the statistics specification. | Quality | open |
| **Design Review** | Developer | n/a (the change is the upstream fix; no alternative design was proposed) | Architect | n/a |
| **Infrastructure Impact** | Admin | `### Infrastructure & Tooling` records whether the `.github/skills/syspilot.*` change conflicts with the Setup decision and how the decision is recorded. | Quality | open |
| **Implementation** | Developer | Commit `3be0f19` realizes the upstream fix. | Quality | open |
| **User Documentation** | Technical Writer | `docs/syspilot/*/skills/contract_statistics.rst` reflects the fix and the strict build is clean. | Quality | open |
| **Example Sync** | Technical Writer | `profiles/tool-dev/` and `profiles/generic/` copies of `contract_stats.py` match the fix within clone-and-own boundaries. | Quality | open |
| **Acceptance Testing** | Tester | `.venv/bin/python -m unittest discover -s tests` exits 0 with 103 tests. | Quality | open |
| **User Validation** | Quality | Observable outcome is presented from Crew1 and accepted directly by User. | User | open |
| **Integration & Closure** | Project Manager | All other active Goals are checked; locks released; statistics recorded. | — | open |

## Records

### Impact

Impact query: not yet run. Architect records start IDs `contract_stats.py`, `syspilot.contract-statistics`, and the `.github/skills` copy; direction both; depth 2.

| Artifact or Need | Disposition | Rationale | Commit |
|---|---|---|---|

### Architecture Decision Records (ADR)

| Decision | Rationale | Commit |
|---|---|---|

### Design Decision Records (DDR)

| Decision | Rationale | Commit |
|---|---|---|

### Open Decision for User

The Setup Contract (`.syspilot/setup-admin-contract.md`) records: "`.github/skills/syspilot.*` stays unchanged; repository tests run from it." The cherry-pick `3be0f19` changed `.github/skills/syspilot.contract-statistics/scripts/contract_stats.py`, which conflicts with that decision. The User decides one option before `Intent & Release` is checked:
- Keep the fix in `.github/skills/` and record an amendment to the Setup decision.
- Revert the `.github/skills/` part and keep the fix only in `profiles/` and the docs.

### Process Deviation

The fix was cherry-picked directly onto `development` (`3be0f19`) without a Change Contract and without a feature branch. This Contract was created afterwards to restore process conformance. The commit is not rewritten, because `development` was pushed to `origin` on 2026-12-31.

### Verification

| Owner | Command, walkthrough, or review | Outcome | Commit |
|---|---|---|---|
| Project Manager | `.venv/bin/python -m unittest discover -s tests` in the main checkout | exit 0 (103 tests) | 3be0f19 |

### Infrastructure & Tooling

| Surface | Change or assessment | Rationale | Commit |
|---|---|---|---|

### Findings & Final Approval

| Round | Severity | Goal | Owner | Finding or approval | Commit |
|---|---|---|---|---|---|
