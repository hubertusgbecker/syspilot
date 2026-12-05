#!/usr/bin/env python3
"""Read-only check of a Migration Contract instance (standard library only)."""

import argparse
import re
import sys
from pathlib import Path

GATE_SECTION = "Artifacts, Ownership And Process Gates"
EVIDENCE_SECTION = "Phase Evidence"
DEVIATION_SECTION = "Deviation Log"
GATE_STATUSES = ("pending", "approved", "not applicable")
PHASE_STATUSES = ("pending", "complete", "not applicable")
RESULTS = ("passed", "failed", "unsupported", "not verified")
SATISFIED = ("approved", "not applicable")


class InputError(Exception):
    pass


def split_row(line):
    cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
    return cells


def read_tables(lines):
    """Return {section: [(line number, cells)]} for the table rows of the three sections."""
    wanted = (GATE_SECTION, EVIDENCE_SECTION, DEVIATION_SECTION)
    tables = {}
    current = None
    header_seen = False
    for number, line in enumerate(lines, 1):
        heading = re.match(r"^#{1,6}\s+(.*?)\s*$", line)
        if heading:
            current = heading.group(1) if heading.group(1) in wanted else None
            if current:
                tables.setdefault(current, [])
            header_seen = False
            continue
        if current is None or not line.lstrip().startswith("|"):
            continue
        cells = split_row(line)
        if all(re.fullmatch(r":?-+:?", cell) or not cell for cell in cells) and any(cells):
            continue
        if not header_seen:
            header_seen = True
            continue
        tables[current].append((number, cells))
    return tables


def cell(cells, index):
    return cells[index] if index < len(cells) else ""


def normal_status(text):
    text = text.strip().strip("`").strip()
    return re.sub(r"\s*\(.*\)$", "", text) if text.startswith("not applicable") else text


def check(lines):
    tables = read_tables(lines)
    for section in (GATE_SECTION, EVIDENCE_SECTION, DEVIATION_SECTION):
        if section not in tables:
            raise InputError(f"section {section!r} not found")
    violations = []

    def report(number, code, text):
        violations.append((number, code, text))

    gates, phases = {}, {}
    release = None
    for number, cells in tables[GATE_SECTION]:
        name, status = cell(cells, 0), normal_status(cell(cells, 4))
        gate = re.match(r"Gate (\d+)\b", name)
        phase = re.match(r"Phase (\d+)\b", name)
        if gate:
            gates[int(gate.group(1))] = (number, status)
            if status not in GATE_STATUSES:
                report(number, "STATUS", f"{name.split(':')[0]}: invalid status {status!r}")
        elif phase:
            phases[int(phase.group(1))] = (number, status)
            if status not in PHASE_STATUSES:
                report(number, "STATUS", f"{name.split(':')[0]}: invalid status {status!r}")
        elif name == "Contract release":
            release = status

    for n, (number, status) in sorted(gates.items()):
        if status != "approved":
            continue
        if n == 0 and release != "approved":
            report(number, "GATE-ORDER", "Gate 0 is approved but Contract release is not")
        if n - 1 in phases and phases[n - 1][1] not in ("complete", "not applicable"):
            report(number, "GATE-ORDER", f"Gate {n} is approved but Phase {n - 1} is {phases[n - 1][1]!r}")
        for earlier in range(n):
            if earlier in gates and gates[earlier][1] not in SATISFIED:
                report(number, "GATE-ORDER", f"Gate {n} is approved but Gate {earlier} is {gates[earlier][1]!r}")
    for n, (number, status) in sorted(phases.items()):
        if status == "complete" and n in gates and gates[n][1] != "approved":
            report(number, "GATE-ORDER", f"Phase {n} is complete but Gate {n} is {gates[n][1]!r}")

    deviations = tables[DEVIATION_SECTION]
    deviation_text = [" ".join(cells).lower() for _, cells in deviations]
    seen = {}
    for number, cells in deviations:
        if cells and cells[0].startswith("{"):
            continue
        if len(cells) < 4 or not all(cells[:4]):
            report(number, "DEVIATION", "row does not have four filled fields")
        identifier = cell(cells, 0)
        if identifier in seen:
            report(number, "DEVIATION", f"ID {identifier!r} repeats line {seen[identifier]}")
        elif identifier:
            seen[identifier] = number

    evidence = {}
    probes = 0
    for number, cells in tables[EVIDENCE_SECTION]:
        if cells and cells[0].startswith("{"):
            continue
        result = normal_status(cell(cells, 3))
        if result not in RESULTS:
            report(number, "STATUS", f"evidence result {result!r} is not one of {', '.join(RESULTS)}")
        if cell(cells, 1).lower().startswith("probe:"):
            probes += 1
        found = re.match(r"(?:Phase\s+)?(\d+)\b", cell(cells, 0))
        if found:
            evidence.setdefault(int(found.group(1)), []).append((number, cells, result))

    for n, (number, status) in sorted(phases.items()):
        if status != "complete":
            continue
        rows = evidence.get(n, [])
        filled = [row for row in rows if len(row[1]) >= 5 and all(row[1][:5])]
        if not filled:
            report(number, "EVIDENCE", f"Phase {n} is complete without a Phase Evidence row with all five fields")
            continue
        last_number, _, result = rows[-1]
        if result == "failed":
            report(last_number, "EVIDENCE", f"Phase {n} is complete but its last evidence result is failed")
        elif result in ("unsupported", "not verified"):
            named = any(re.search(rf"phase\s*{n}\b", text) for text in deviation_text)
            if not named:
                report(last_number, "EVIDENCE", f"Phase {n} is complete with result {result!r} and no Deviation Log row names phase {n}")

    waiver = any("rule 5 waiver" in text for text in deviation_text)
    for n, needed in ((3, 1), (6, 2)):
        if n in gates and gates[n][1] == "approved" and probes < needed and not waiver:
            report(gates[n][0], "PROBE", f"Gate {n} is approved with {probes} probe row(s), {needed} needed, and no rule 5 waiver")
    return sorted(violations, key=lambda v: (v[0], v[1], v[2]))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    check_parser = commands.add_parser("check", help="report violations of a Migration Contract instance")
    check_parser.add_argument("--contract", required=True)
    args = parser.parse_args(argv)
    try:
        try:
            lines = Path(args.contract).read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError) as error:
            raise InputError(f"cannot read {args.contract}: {getattr(error, 'strerror', None) or error}")
        violations = check(lines)
    except InputError as error:
        print(f"migration_check: {error}", file=sys.stderr)
        return 2
    for number, code, text in violations:
        print(f"{number}: {code}: {text}")
    return 1 if violations else 0


if __name__ == "__main__":
    sys.exit(main())
