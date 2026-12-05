---
name: syspilot.migration-check
description: >
  Read-only check of a committed Migration Contract instance: gate order,
  status values, phase evidence, rule 5 probe rows and Deviation Log. Reports
  one line per violation. Standard library only.
  USE FOR: the Project Manager, before every gate request of a Migration Contract.
requirements: [SYSP_REQ_MIGRATION_CHECK]
---

# Migration Check

The script reads a Migration Contract instance (Markdown) and reports violations. It edits no file, sets no gate and replaces no gate or User entry; a gate stays the User's row.

```
python .github/skills/syspilot.migration-check/scripts/migration_check.py check --contract docs/changes/my-migration.md
```

It reads the table of the section `Artifacts, Ownership And Process Gates` (rows are found by the first cell, `Gate N` and `Phase N`, and `Contract release`), the tables of `Phase Evidence` and `Deviation Log`, and nothing else.

## Checks

- `GATE-ORDER`: a gate is `approved` only when the row of the phase before it is `complete` or `not applicable`, every earlier gate is `approved` or `not applicable`, and, for Gate 0, `Contract release` is `approved`. A phase is `complete` only when its own gate is `approved`.
- `STATUS`: a gate row is `pending`, `approved` or `not applicable`; a phase row `pending`, `complete` or `not applicable` (a parenthesized text after `not applicable` is allowed); an evidence result is `passed`, `failed`, `unsupported` or `not verified`.
- `EVIDENCE`: every `complete` phase has a Phase Evidence row with all five fields. The last evidence row of the phase decides: `failed` is a violation; `unsupported` or `not verified` is a violation unless a Deviation Log row names `phase N`, because the phase would count as passed.
- `PROBE`: an `approved` Gate 3 needs one, and Gate 6 two, Phase Evidence rows whose procedure starts with `probe:`, or a Deviation Log row that contains `rule 5 waiver`. It reads only that the row exists, not what it proves.
- `DEVIATION`: every Deviation Log row has four filled fields and a unique ID.

## Output and exit status

One line per violation on standard output, `LINE: CODE: text`, ordered by line. The line is the row of the gate or phase it concerns; for `EVIDENCE` with a bad result it is the last evidence row. Exit 0 with no output when nothing is found, 1 when any violation is found, 2 with a message on standard error when the file cannot be read or lacks one of the three sections. Placeholder rows that start with `{` are skipped.

## What it does not read

It does not read who set a gate (a Markdown file does not show its author; Quality reads the commit history) and it does not read the User's confirmation of expected divergences (the Contract has no field for it). These two points stay with Quality and the history.
