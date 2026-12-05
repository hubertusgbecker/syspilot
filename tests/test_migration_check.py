import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = (
    Path(__file__).resolve().parents[1]
    / ".github" / "skills" / "syspilot.migration-check" / "scripts" / "migration_check.py"
)

GATES = ["Release", "Gate 0", "Gate 1", "Gate 2", "Gate 3", "Gate 4", "Gate 5", "Gate 6", "Gate 7"]


def instance(gates=None, phases=None, evidence=None, deviations=None):
    """A valid instance through Gate 7 with two probe rows; arguments replace parts."""
    gate_status = gates or {n: "approved" for n in range(8)}
    phase_status = phases or {n: "complete" for n in range(8)}
    rows = ["| Contract release | yes | User | text | approved |"]
    for n in range(8):
        rows.append(f"| Gate {n}: start | yes | User | text | {gate_status[n]} |")
        rows.append(f"| Phase {n}: work | yes | Actor | text | {phase_status[n]} |")
    if evidence is None:
        evidence = [f"| {n} | cmd | abc | passed | none |" for n in range(8)]
        evidence += ["| 3 | probe: block | abc | passed | none |", "| 6 | probe: block | abc | passed | none |"]
        evidence.insert(0, "| 3 | probe: first | abc | passed | none |")
    if deviations is None:
        deviations = ["| D1 | 2026-01-01 | skipped x | User |"]
    return "\n".join(
        ["# Migration Contract: x", "", "## Artifacts, Ownership And Process Gates", "",
         "| Artifact or gate | Included | Owner | Completion evidence | Status |", "|---|---|---|---|---|"]
        + rows
        + ["", "## Phase Evidence", "", "| Phase | Command or procedure | Commit | Status | Limits |", "|---|---|---|---|---|"]
        + evidence
        + ["", "## Deviation Log", "", "| ID | Date | Deviation | Sanctioned by |", "|---|---|---|---|"]
        + deviations
        + [""]
    )


class MigrationCheckTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.path = Path(self.temp_dir.name) / "contract.md"

    def run_check(self, text):
        self.path.write_text(text, encoding="utf-8")
        before = self.path.read_bytes()
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "check", "--contract", str(self.path)], capture_output=True, text=True
        )
        self.assertEqual(self.path.read_bytes(), before)
        return result

    def lines(self, text):
        return text.splitlines()

    def assert_violation(self, text, code, needle):
        result = self.run_check(text)
        self.assertEqual(result.returncode, 1, result.stdout)
        matches = [l for l in result.stdout.splitlines() if f": {code}: " in l and needle in l]
        self.assertEqual(len(matches), 1, result.stdout)
        number = int(matches[0].split(":")[0])
        return number

    def test_valid_instance_has_no_violation(self):
        result = self.run_check(instance())
        self.assertEqual((result.returncode, result.stdout), (0, ""))

    def test_gate_order_reports_the_gate_line(self):
        gates = {n: "approved" for n in range(8)}
        gates[2] = "pending"
        phases = {n: "complete" for n in range(8)}
        phases[2] = "pending"
        text = instance(gates=gates, phases=phases)
        number = self.assert_violation(text, "GATE-ORDER", "Gate 3 is approved but Phase 2")
        self.assertTrue(self.lines(text)[number - 1].startswith("| Gate 3"))

    def test_phase_complete_needs_its_gate(self):
        gates = {n: "approved" for n in range(8)}
        gates[5] = "pending"
        gates[6] = gates[7] = "pending"
        self.assert_violation(instance(gates=gates), "GATE-ORDER", "Phase 5 is complete but Gate 5")

    def test_status_values(self):
        phases = {n: "complete" for n in range(8)}
        phases[4] = "done"
        self.assert_violation(instance(phases=phases), "STATUS", "Phase 4: invalid status 'done'")
        phases[4] = "not applicable (no build)"
        self.assertEqual(self.run_check(instance(phases=phases)).returncode, 0)
        evidence = ["| 0 | cmd | abc | ok | none |"]
        self.assert_violation(instance(evidence=evidence), "STATUS", "'ok'")

    def test_evidence(self):
        base = [f"| {n} | cmd | abc | passed | none |" for n in range(8)] + ["| 3 | probe: a | c | passed | x |", "| 6 | probe: b | c | passed | x |", "| 3 | probe: c | c | passed | x |"]
        missing = [r for r in base if not r.startswith("| 5 ")]
        self.assert_violation(instance(evidence=missing), "EVIDENCE", "Phase 5 is complete without")
        empty = [r.replace("| none |", "|  |") if r.startswith("| 5 ") else r for r in base]
        self.assert_violation(instance(evidence=empty), "EVIDENCE", "Phase 5 is complete without")
        failed = base + ["| 5 | cmd | abc | failed | x |"]
        self.assert_violation(instance(evidence=failed), "EVIDENCE", "last evidence result is failed")
        unverified = base + ["| 5 | cmd | abc | not verified | x |"]
        self.assert_violation(instance(evidence=unverified), "EVIDENCE", "no Deviation Log row names phase 5")
        named = ["| D1 | 2026-01-01 | phase 5 not verified | User |"]
        self.assertEqual(self.run_check(instance(evidence=unverified, deviations=named)).returncode, 0)

    def test_probe(self):
        base = [f"| {n} | cmd | abc | passed | none |" for n in range(8)]
        text = instance(evidence=base + ["| 3 | probe: a | c | passed | x |"])
        self.assert_violation(text, "PROBE", "Gate 6 is approved with 1 probe")
        waiver = ["| D1 | 2026-01-01 | rule 5 waiver: no tool | User |"]
        self.assertEqual(self.run_check(instance(evidence=base, deviations=waiver)).returncode, 0)
        self.assert_violation(instance(evidence=base), "PROBE", "Gate 3 is approved with 0 probe")

    def test_deviation_log(self):
        rows = ["| D1 | 2026-01-01 | x | User |", "| D1 | 2026-01-02 | y | User |", "| D2 | 2026-01-02 |  | User |"]
        result = self.run_check(instance(deviations=rows))
        codes = [l.split(": ")[1] for l in result.stdout.splitlines()]
        self.assertEqual(codes, ["DEVIATION", "DEVIATION"])
        self.assertIn("repeats", result.stdout)
        self.assertIn("four filled fields", result.stdout)

    def test_unreadable_file_and_missing_section_exit_2(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "check", "--contract", str(self.path)], capture_output=True, text=True
        )
        self.assertEqual(result.returncode, 2)
        self.assertTrue(result.stderr)
        result = self.run_check(instance().replace("## Deviation Log", "## Other"))
        self.assertEqual(result.returncode, 2)
        self.assertIn("Deviation Log", result.stderr)

    def test_example_template_is_checkable(self):
        template = Path(__file__).resolve().parents[1] / "docs" / "Example Contracts" / "migration.md"
        result = self.run_check(template.read_text(encoding="utf-8"))
        self.assertIn(result.returncode, (0, 1))
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
