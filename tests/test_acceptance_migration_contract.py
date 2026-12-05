"""Requirement tests for SYSP_REQ_MIGRATION_CONTRACT and SYSP_REQ_MIGRATION_MAP, written from the specification alone."""

import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "docs" / "Example Contracts"
OWN = ROOT / "docs" / "Syspilot Development Contracts"
SETUP = ROOT / "docs" / "Syspilot Contracts" / "setup.md"
SCRIPT = ROOT / ".github" / "skills" / "syspilot.migration-map" / "scripts" / "migration_map.py"

NINE_ACTORS = {
    "Admin", "Architect", "Developer", "Project Manager", "Quality",
    "Release", "Research", "Technical Writer", "Tester",
}
PHASES = [
    "feasibility", "judge", "map and rules", "stress test",
    "translat", "compile", "run and match behavior", "post-parity",
]


def read(path):
    return path.read_text(encoding="utf-8").replace("\r\n", "\n")


def table_rows(text, header_start):
    """Rows (cell lists) of the first table whose header line starts with header_start."""
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if line.startswith(header_start):
            rows = []
            for row in lines[index + 2:]:
                if not row.startswith("|"):
                    break
                rows.append([cell.strip() for cell in row.strip().strip("|").split("|")])
            return rows
    raise AssertionError(f"no table starting with {header_start!r}")


def canonical_template(text):
    return text.split("## Canonical Template", 1)[1]


class MigrationContractFilesTest(unittest.TestCase):
    """SYSP_VC_MIGRATION_CONTRACT_1"""

    def test_both_copies_exist_and_are_identical(self):
        self.assertEqual(read(EXAMPLE / "migration.md"), read(OWN / "migration.md"))

    def test_both_registries_list_it(self):
        for folder in (EXAMPLE, OWN):
            with self.subTest(folder=folder.name):
                text = read(folder / "index.md")
                self.assertRegex(text, r"(?m)^migration$")

    def test_development_registry_links_it_in_the_list(self):
        self.assertIn("(migration.md)", read(OWN / "index.md"))

    def test_setup_selection_lists_it_optional_with_dependencies(self):
        row = next(line for line in read(SETUP).splitlines() if "`migration.md`" in line)
        self.assertIn("optional", row)
        self.assertIn("Contract Documents", row)
        self.assertIn("Change Process", row)


class MigrationContractPhasesTest(unittest.TestCase):
    """SYSP_VC_MIGRATION_CONTRACT_2 and _3"""

    def setUp(self):
        self.text = read(EXAMPLE / "migration.md")
        self.template = canonical_template(self.text)
        self.rows = table_rows(self.template, "| Artifact or gate")

    def test_eight_phase_rows_and_eight_user_gates(self):
        gates = [r for r in self.rows if r[0].startswith("Gate ")]
        phases = [r for r in self.rows if r[0].startswith("Phase ")]
        self.assertEqual([r[0][:6] for r in gates], [f"Gate {n}" for n in range(8)])
        self.assertEqual([r[0][:7] for r in phases], [f"Phase {n}" for n in range(8)])
        for gate in gates:
            self.assertEqual(gate[2], "User", gate)

    def test_phases_are_named_in_order(self):
        positions = [self.text.lower().index(name, self.text.index("## Phases And Gates")) for name in PHASES]
        self.assertEqual(positions, sorted(positions))

    def test_each_phase_row_follows_its_gate_row(self):
        names = [r[0] for r in self.rows]
        for n in range(8):
            gate = next(i for i, name in enumerate(names) if name.startswith(f"Gate {n}"))
            self.assertTrue(names[gate + 1].startswith(f"Phase {n}"), names[gate:gate + 2])

    def test_contract_release_replaces_no_gate(self):
        section = self.text.split("## Phases And Gates", 1)[1].split("\n## ", 1)[0]
        self.assertRegex(section, r"(?s)Contract release.{0,40}never replaces a phase gate")

    def test_contract_release_is_not_a_phase_gate_row(self):
        for row in self.rows:
            if row[0] == "Contract release":
                self.assertFalse(row[0].startswith("Gate"))

    def test_each_of_the_nine_actors_owns_a_row_and_no_other_owner_but_user(self):
        owners = {r[2] for r in self.rows}
        self.assertTrue(NINE_ACTORS <= owners, NINE_ACTORS - owners)
        self.assertEqual(owners - NINE_ACTORS, {"User"})

    def test_no_tenth_role_card(self):
        for folder in ("Syspilot Actors", "Example Actors", "Syspilot Development Actors"):
            cards = {p.stem for p in (ROOT / "docs" / folder).glob("*.md")} - {"index"}
            self.assertEqual(cards, NINE_ACTORS, folder)

    def test_no_migration_actor_card_exists_anywhere(self):
        found = [p for p in (ROOT / "docs").rglob("*.md") if "migration" in p.stem.lower() and "Actor" in str(p.parent)]
        self.assertEqual(found, [])


class MigrationContractContentTest(unittest.TestCase):
    """SYSP_VC_MIGRATION_CONTRACT_4 and _5"""

    def setUp(self):
        self.text = read(EXAMPLE / "migration.md")
        self.lower = self.text.lower()

    def test_standing_rules_present(self):
        for fragment in (
            "read-only inside a phase loop",
            "adversarial, separate and read-only",
            "same failure appears twice more",
            "the old code is the specification",
            "most conservative form",
            "`TODO(port):`",
            "expensive operations run only in their phase",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment.lower(), self.lower)

    def test_old_code_stays_runnable_until_matching_is_done(self):
        self.assertRegex(self.lower, r"stays runnable until behavior matching is done")

    def test_judge_is_validated_against_original_and_defective_variants(self):
        self.assertIn("original code", self.lower)
        self.assertIn("defective variants", self.lower)

    def test_change_relation_stated(self):
        section = self.text.split("## Relation To Change", 1)[1].split("\n## ", 1)[0]
        self.assertIn("its own owner and gates", section)
        self.assertIn("changes no phase or gate", section)

    def test_templates_deviation_log_and_four_result_values(self):
        for heading in ("## Rulebook Template", "## Gap Inventory Template", "## Deviation Log"):
            self.assertIn(heading, self.text)
        for value in ("passed", "failed", "unsupported", "not verified"):
            self.assertIn(f"`{value}`", self.text)

    def test_gap_inventory_has_fixed_columns(self):
        for column in ("file", "symbol", "source_construct", "classification", "target_translation", "evidence", "status"):
            self.assertIn(f"| `{column}` |", self.text)

    def test_names_kit_with_licence_name_and_url(self):
        for folder in (EXAMPLE, OWN):
            text = read(folder / "migration.md")
            self.assertIn("Code Migration Kit", text)
            self.assertIn("Apache License, Version 2.0", text)
            self.assertIn("https://www.apache.org/licenses/LICENSE-2.0", text)

    def test_notice_and_full_licence_text_present(self):
        self.assertIn("Code Migration Kit", read(ROOT / "NOTICE"))
        licence = read(ROOT / "LICENSES" / "Apache-2.0.txt")
        self.assertIn("Apache License", licence)
        self.assertIn("Version 2.0", licence)
        self.assertIn("END OF TERMS AND CONDITIONS", licence)

    def test_repository_licence_stays_mit(self):
        self.assertIn("MIT License", read(ROOT / "LICENSE"))

    def test_left_out_parts_have_a_reason_and_are_not_part_of_the_example(self):
        section = self.text.split("## Left Out", 1)[1].split("\n## ", 1)[0]
        bullets = [line for line in section.splitlines() if line.startswith("- ")]
        self.assertGreaterEqual(len(bullets), 7)
        for bullet in bullets:
            self.assertIn(":", bullet, bullet)
        # The source mapping names the kit paths and says they are left out; that is the one other place.
        mapping = self.text.split("## Source And Licence", 1)[1].split("\n## ", 1)[0]
        body = self.text.replace(section, "").replace(mapping, "")
        for artefact in ("settings.json", "build_daemon", "queue_runner", "cost-log", "approvals.tsv", "depmap_"):
            with self.subTest(artefact=artefact):
                self.assertNotIn(artefact, body)

    def test_no_left_out_file_shipped_beside_the_contract(self):
        for folder in (EXAMPLE, OWN):
            names = {p.name for p in folder.iterdir()}
            for banned in ("settings.json", "build_daemon.sh", "queue_runner.mjs", "cost-log.tsv", "approvals.tsv"):
                self.assertNotIn(banned, names)

    def test_contract_is_english_ascii_free_of_adopter_specifics(self):
        for term in ("hubertusgbecker", "enthali"):
            self.assertNotIn(term, self.text)


class MigrationContractManifestFactsTest(unittest.TestCase):
    """SYSP_VC_MIGRATION_CONTRACT_6"""

    def test_manifest_names_the_facts_in_both_copies(self):
        for folder in (EXAMPLE, OWN):
            with self.subTest(folder=folder.name):
                text = read(folder / "migration.md")
                section = text.split("## Evidence Manifest", 1)[1].split("\n## ", 1)[0].lower()
                for fact in ("source language", "target language", "migration mode", "environment", "toolchain", "licence"):
                    self.assertIn(fact, section)

    def test_template_has_an_entry_place_for_each_fact(self):
        template = canonical_template(read(EXAMPLE / "migration.md"))
        facts = template.split("## Migration Facts", 1)[1].split("\n## ", 1)[0]
        for cell in ("Source language", "Target language", "Migration mode", "Environment item", "Generated artifact"):
            self.assertIn(f"| {cell}", facts)
        self.assertIn("| Licence |", facts)
        self.assertIn("| Version |", facts)


class MigrationContractRuleFiveProofTest(unittest.TestCase):
    """SYSP_VC_MIGRATION_CONTRACT_8"""

    def rule_five(self, folder):
        text = read(folder / "migration.md")
        start = text.index("5. **Expensive operations run only in their phase.**")
        return text[start:].split("\n6. ", 1)[0]

    def test_rule_names_classes_timing_prover_reader_validity_and_waiver(self):
        for folder in (EXAMPLE, OWN):
            with self.subTest(folder=folder.name):
                rule = self.rule_five(folder)
                lowered = rule.lower()
                for word in ("compilers", "long test runs", "mutating version control"):
                    self.assertIn(word, lowered)
                self.assertIn("before the Gate 3 request", rule)
                self.assertIn("before the first phase 6 fix loop", rule)
                self.assertRegex(rule, r"The Admin proves")
                self.assertRegex(rule, r"Quality reads the row")
                self.assertIn("Evidence Manifest row", rule)
                self.assertRegex(lowered, r"holds only at the time of the probe")
                self.assertIn("Deviation Log entry", rule)
                self.assertIn("`not verified`", rule)
                self.assertRegex(lowered, r"silent omission is an error")

    def test_block_must_refuse_by_effect_and_second_proof_shows_lift_and_return(self):
        for folder in (EXAMPLE, OWN):
            with self.subTest(folder=folder.name):
                rule = " ".join(self.rule_five(folder).split())
                self.assertIn("only if it refuses the class by its effect", rule)
                self.assertIn("refuses only by command name is no block", rule)
                self.assertIn("names the bypass tried", rule)
                self.assertIn("compiler block lifts for the build owner in phase 5 and returns after it", rule)

    def test_gate_3_phase_6_and_admin_rows_name_the_proof(self):
        for folder in (EXAMPLE, OWN):
            with self.subTest(folder=folder.name):
                text = read(folder / "migration.md")
                rows = {r[0]: r for r in table_rows(canonical_template(text), "| Artifact or gate")}
                self.assertIn("standing rule 5", rows["Gate 3: start stress test"][3])
                self.assertIn("Admin's proof", rows["Gate 3: start stress test"][3])
                admin = rows["Infrastructure and tool arrangements"][3]
                self.assertIn("before Gate 3 and before the first phase 6 fix loop", admin)
                procedure = text.split("### Phase 6", 1)[1].split("### Phase 7", 1)[0]
                self.assertRegex(procedure, r"Before the first fix loop, the Admin proves the standing rule 5 blocks")

    def test_gate_stays_the_users_and_text_names_no_tool(self):
        for folder in (EXAMPLE, OWN):
            with self.subTest(folder=folder.name):
                text = read(folder / "migration.md")
                rows = {r[0]: r for r in table_rows(canonical_template(text), "| Artifact or gate")}
                self.assertEqual(rows["Gate 3: start stress test"][2], "User")
                rule = self.rule_five(folder)
                self.assertIn("does not replace it", rule)
                for tool in ("settings.json", "copilot", "claude", "vs code", "vscode", "sandbox", "hooks"):
                    self.assertNotIn(tool, rule.lower())


class MigrationContractStatisticsItemTest(unittest.TestCase):
    """SYSP_REQ_CONTRACT_STATISTICS_CLOSURE: the Migration Contract closes with the statistics checklist item."""

    def test_closure_checklist_names_the_statistics_skill_in_both_copies(self):
        for folder in (EXAMPLE, OWN):
            with self.subTest(folder=folder.name):
                text = canonical_template(read(folder / "migration.md"))
                self.assertRegex(text, r"- \[ \] .*`syspilot\.contract-statistics` skill")
                self.assertNotRegex(text, r"\|[^|\n]*statistics[^|\n]*\|")


class MigrationContractProceduresTest(unittest.TestCase):
    """Phase Procedures, from the User's second validation: one procedure per phase row."""

    def test_every_phase_row_has_a_procedure_heading_in_order(self):
        text = read(EXAMPLE / "migration.md")
        phases = [r for r in table_rows(canonical_template(text), "| Artifact or gate") if r[0].startswith("Phase ")]
        section = text.split("## Phase Procedures", 1)[1].split("\n## ", 1)[0]
        headings = re.findall(r"(?m)^### Phase (\d):", section)
        self.assertEqual(headings, [str(n) for n in range(len(phases))])
        self.assertEqual(len(phases), 8)


class MigrationMapCliTest(unittest.TestCase):
    """SYSP_REQ_MIGRATION_MAP, adversarial inputs beyond the Developer's tests."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)

    def write(self, name, content):
        path = self.dir / name
        path.write_bytes(content.encode())
        return path

    def run_cli(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True)

    def order(self, edges, *extra, out="out"):
        return self.run_cli("order", "--edges", self.write("edges.tsv", edges), "--out", self.dir / out, *extra)

    def test_chain_puts_dependencies_first(self):
        result = self.order("from\tto\na\tb\nb\tc\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        lines = read(self.dir / "out" / "order.txt").splitlines()
        self.assertEqual(lines[0], "# migration order: one batch per line, dependencies first")
        self.assertEqual(lines[1:], ["c", "b", "a"])

    def test_independent_batches_ordered_by_first_path(self):
        self.order("from\tto\nz\ty\nb\ta\n")
        lines = read(self.dir / "out" / "order.txt").splitlines()[1:]
        self.assertLess(lines.index("a"), lines.index("b"))
        self.assertLess(lines.index("y"), lines.index("z"))

    def test_cycle_is_one_sorted_batch_and_one_cycles_line(self):
        self.order("from\tto\nc\ta\na\tb\nb\tc\nd\ta\n")
        order = read(self.dir / "out" / "order.txt").splitlines()[1:]
        self.assertEqual(order, ["a\tb\tc", "d"])
        cycles = read(self.dir / "out" / "cycles.txt").splitlines()
        self.assertEqual(cycles, ["# strongly connected components > 1 file: 1", "a\tb\tc"])

    def test_self_edge_is_not_a_cycle(self):
        self.order("from\tto\na\ta\n")
        self.assertEqual(read(self.dir / "out" / "cycles.txt").splitlines(), ["# strongly connected components > 1 file: 0"])

    def test_duplicate_edges_count_once_and_output_is_byte_identical(self):
        self.order("from\tto\na\tb\na\tb\n", out="one")
        self.order("from\tto\na\tb\na\tb\n", out="two")
        for name in ("order.txt", "cycles.txt"):
            self.assertEqual((self.dir / "one" / name).read_bytes(), (self.dir / "two" / name).read_bytes())

    def test_isolated_node_from_nodes_file_is_in_the_order(self):
        nodes = self.write("nodes.txt", "a\nb\nlonely\n")
        self.order("from\tto\na\tb\n", "--nodes", nodes)
        self.assertIn("lonely", read(self.dir / "out" / "order.txt"))

    def test_unlisted_edge_node_with_nodes_fails_without_output(self):
        nodes = self.write("nodes.txt", "a\n")
        result = self.order("from\tto\na\tb\n", "--nodes", nodes)
        self.assertNotEqual(result.returncode, 0)
        self.assertTrue(result.stderr.strip())
        self.assertFalse((self.dir / "out").exists() and any((self.dir / "out").iterdir()))

    def test_group_cycle_reported_separately(self):
        groups = self.write("groups.tsv", "a\tG1\nb\tG2\nc\tG1\n")
        self.order("from\tto\na\tb\nb\tc\n", "--groups", groups)
        self.assertEqual(read(self.dir / "out" / "cycles.txt").splitlines(), ["# strongly connected components > 1 file: 0"])
        group = read(self.dir / "out" / "group-cycles.txt").splitlines()
        self.assertEqual(group[0], "# strongly connected components > 1 group: 1")
        self.assertEqual(len(group), 2)

    def test_group_edges_inside_one_group_are_ignored(self):
        groups = self.write("groups.tsv", "a\tG\nb\tG\n")
        self.order("from\tto\na\tb\nb\ta\n", "--groups", groups)
        self.assertEqual(read(self.dir / "out" / "group-cycles.txt").splitlines(), ["# strongly connected components > 1 group: 0"])

    def test_groups_file_without_header_gives_the_group_cycles(self):
        edges = "from\tto\na1\tb1\nb2\ta2\n"
        self.order(edges, "--groups", self.write("groups.tsv", "a1\tA\na2\tA\nb1\tB\nb2\tB\n"))
        self.assertEqual(
            read(self.dir / "out" / "group-cycles.txt"), "# strongly connected components > 1 group: 1\nA\tB\n"
        )

    def test_node_missing_from_groups_fails(self):
        groups = self.write("groups.tsv", "a\tG\n")
        result = self.order("from\tto\na\tb\n", "--groups", groups)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.dir / "out" / "order.txt").exists())

    def test_bad_edge_inputs_fail_without_output(self):
        cases = {
            "missing header": "a\tb\n",
            "one column": "from\tto\na\n",
            "empty file": "",
        }
        for name, content in cases.items():
            with self.subTest(case=name):
                result = self.order(content)
                self.assertNotEqual(result.returncode, 0)
                self.assertTrue(result.stderr.strip())
                self.assertFalse((self.dir / "out" / "order.txt").exists())

    def test_missing_edges_file_fails(self):
        result = self.run_cli("order", "--edges", self.dir / "nope.tsv", "--out", self.dir / "out")
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.dir / "out" / "order.txt").exists())

    def manifest(self, order_text, *subs, out="manifest.tsv"):
        order = self.write("order.txt", order_text)
        args = ["manifest", "--order", order, "--out", self.dir / out]
        for sub in subs:
            args += ["--sub", sub]
        return self.run_cli(*args)

    def test_manifest_follows_order_skips_comments_and_applies_subs_in_order(self):
        result = self.manifest("# header\n\nsrc/a.py\nsrc/b.py\n", "src/=out/", ".py=.rs")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            read(self.dir / "manifest.tsv").splitlines(),
            ["source\ttarget", "src/a.py\tout/a.rs", "src/b.py\tout/b.rs"],
        )

    def test_contract_sub_example_and_overlapping_rules(self):
        self.manifest("src/a.py\n", "src/=lib/", ".py=.go")
        self.assertEqual(read(self.dir / "manifest.tsv").splitlines()[1], "src/a.py\tlib/a.go")
        self.manifest("src/a.py\n", ".py=.go", "src/=lib/", "lib/=src/")
        self.assertEqual(read(self.dir / "manifest.tsv").splitlines()[1], "src/a.py\tsrc/a.go")

    def test_manifest_refuses_unchanged_target(self):
        result = self.manifest("a.py\nb.txt\n", ".py=.rs")
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.dir / "manifest.tsv").exists())

    def test_manifest_bad_sub_fails(self):
        for sub in ("nosign", "=x"):
            with self.subTest(sub=sub):
                result = self.manifest("a.py\n", sub)
                self.assertNotEqual(result.returncode, 0)
                self.assertTrue(result.stderr.strip())
                self.assertFalse((self.dir / "manifest.tsv").exists())

    def test_manifest_missing_order_fails(self):
        result = self.run_cli("manifest", "--order", self.dir / "nope", "--out", self.dir / "m.tsv", "--sub", "a=b")
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.dir / "m.tsv").exists())

    def test_script_uses_standard_library_only(self):
        imports = set(re.findall(r"(?m)^\s*(?:import|from)\s+([A-Za-z_][\w]*)", read(SCRIPT)))
        self.assertTrue(imports <= set(sys.stdlib_module_names) | {"__future__"}, imports - set(sys.stdlib_module_names))


if __name__ == "__main__":
    unittest.main()
