from __future__ import annotations

import importlib.util
import io
import json
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANONICAL = ROOT / ".agents" / "skills" / "prompt-optimizer" / "SKILL.md"
SCRIPT = ROOT / "scripts" / "build_skill_packages.py"

spec = importlib.util.spec_from_file_location("skill_builder", SCRIPT)
assert spec and spec.loader
skill_builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(skill_builder)


class SkillPackageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.skill_text = CANONICAL.read_text(encoding="utf-8")
        cls.metadata, cls.body = skill_builder.parse_skill(cls.skill_text)

    def test_portable_frontmatter_and_directory_name(self) -> None:
        self.assertTrue(self.skill_text.startswith("---\n"))
        self.assertEqual(self.metadata["name"], "prompt-optimizer")
        self.assertEqual(self.metadata["name"], CANONICAL.parent.name)
        self.assertLessEqual(len(self.metadata["description"]), 200)
        self.assertTrue(self.metadata["description"].endswith("."))
        self.assertTrue(self.body.strip())

    def test_skill_has_compact_full_modes_and_trigger_boundary(self) -> None:
        for phrase in (
            "When to use",
            "Do not use it merely because",
            "Choose response depth",
            "Triage readiness",
            "gap register",
            "Stress-test it",
            "Iteration",
            "Prompt rubric",
            "Score it",
            "Suggestion rules",
            "Compact mode",
            "Full diagnostic mode",
            "Do not assume web access",
            "The optimized prompt must be usable on its own",
        ):
            self.assertIn(phrase.casefold(), self.body.casefold())

    def test_standalone_export_and_host_copies_are_in_sync(self) -> None:
        expected = skill_builder.generated_files(
            self.skill_text.rstrip() + "\n", self.body
        )
        for path, content in expected.items():
            with self.subTest(path=path.relative_to(ROOT)):
                self.assertTrue(path.is_file(), f"missing generated file: {path}")
                self.assertEqual(path.read_text(encoding="utf-8"), content)

    def test_reference_and_provider_tools_are_not_assumed(self) -> None:
        for phrase in (
            "Do not assume web access",
            "Make tool-dependent instructions conditional",
            "If web access is unavailable",
        ):
            self.assertIn(phrase.casefold(), self.body.casefold())

    def test_eval_cases_are_unique_and_cover_triggers(self) -> None:
        cases_path = ROOT / "evals" / "cases.jsonl"
        cases = [
            json.loads(line)
            for line in cases_path.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        ids = [case["id"] for case in cases]
        self.assertEqual(len(cases), 16)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(sum(case["trigger"] for case in cases), 14)
        self.assertEqual(sum(not case["trigger"] for case in cases), 2)
        for case in cases:
            with self.subTest(case=case["id"]):
                self.assertTrue(case["checks"])
                self.assertIn(case["mode"], {"compact", "full", "grill", "none"})

    def test_plugin_archive_ignores_crlf_checkout(self) -> None:
        with tempfile.TemporaryDirectory(prefix="prompt-optimizer-crlf-") as tmp:
            plugin = Path(tmp) / "plugin"
            skill = plugin / "skills" / "prompt-optimizer" / "SKILL.md"
            skill.parent.mkdir(parents=True)
            skill.write_bytes(self.skill_text.replace("\n", "\r\n").encode("utf-8"))
            (plugin / "plugin.json").write_bytes(b"{}")
            original = skill_builder.PLUGIN_DIR
            skill_builder.PLUGIN_DIR = plugin
            try:
                archives = skill_builder.package_archives(self.skill_text, b"{}")
            finally:
                skill_builder.PLUGIN_DIR = original
            with zipfile.ZipFile(io.BytesIO(archives["prompt-optimizer-openai-plugin.zip"])) as z:
                packed = z.read("skills/prompt-optimizer/SKILL.md")
            self.assertEqual(packed, self.skill_text.encode("utf-8"))

    def test_grill_skill_is_valid_and_has_required_parts(self) -> None:
        path = ROOT / ".agents" / "skills" / "prompt-optimizer-grill" / "SKILL.md"
        metadata, body = skill_builder.parse_skill(
            path.read_text(encoding="utf-8"), expected="prompt-optimizer-grill"
        )
        self.assertLessEqual(len(metadata["description"]), 200)
        self.assertTrue(metadata["description"].endswith("."))
        folded = body.casefold()
        for phrase in (
            "The loop",
            "Write the best attempt",
            "Recommended:",
            "Stop asking me, just go",
            "Improves:",
            "Status line",
            "Diminishing returns",
            "Write the final prompt now",
            "Keep going",
            "Answer rubric",
            "critical failures",
            "Never invent facts",
        ):
            self.assertIn(phrase.casefold(), folded)

    def test_both_skills_embed_the_shared_rubric(self) -> None:
        rubric = (ROOT / ".agents" / "rubric" / "prompt-rubric.md").read_text(encoding="utf-8")
        weights = [
            int(w) for w in re.findall(r"^\| [A-Z][^|]+ \| (\d+) \|", rubric, re.MULTILINE)
        ]
        self.assertEqual(len(weights), 8)
        self.assertEqual(sum(weights), 100)
        for name in ("prompt-optimizer", "prompt-optimizer-grill"):
            text = (ROOT / ".agents" / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
            with self.subTest(skill=name):
                self.assertIn(rubric.rstrip(), text)

    def test_worked_examples_pass_checks_and_match_docs(self) -> None:
        examples = json.loads((ROOT / "evals" / "examples.json").read_text(encoding="utf-8"))
        doc = (ROOT / "docs" / "examples.md").read_text(encoding="utf-8")
        self.assertGreaterEqual(len(examples), 3)
        for ex in examples:
            with self.subTest(example=ex["id"]):
                prompt = ex["optimized_prompt"]
                folded = prompt.casefold()
                self.assertLessEqual(len(ex["questions"]), 3)
                for question in ex["questions"]:
                    self.assertIn("default", question.casefold())
                for phrase in ex["required"]:
                    self.assertIn(phrase.casefold(), folded)
                for phrase in ex["forbidden"]:
                    self.assertNotIn(phrase.casefold(), folded)
                for field in ("input", "optimized_prompt"):
                    self.assertIn(ex[field], doc)

    def test_check_command_is_read_only_and_passes(self) -> None:
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "--check"],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("all 3 ZIP package structures are valid", result.stdout)

    def test_build_command_writes_three_valid_archives(self) -> None:
        check = subprocess.run(
            [sys.executable, str(SCRIPT), "--check"],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(check.returncode, 0, check.stdout + check.stderr)

        with tempfile.TemporaryDirectory(prefix="prompt-optimizer-test-") as tmp:
            output = Path(tmp) / "dist"
            result = subprocess.run(
                [sys.executable, str(SCRIPT), "--outdir", str(output)],
                cwd=ROOT,
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            archives = sorted(output.glob("*.zip"))
            self.assertEqual(len(archives), 3)
            for path in archives:
                with self.subTest(package=path.name):
                    self.assertTrue(zipfile.is_zipfile(path))
                    with zipfile.ZipFile(path) as archive:
                        skill_files = [
                            name for name in archive.namelist() if name.endswith("SKILL.md")
                        ]
                        # Only the plugin also carries the grill skill.
                        extras = [n for n in skill_files if "prompt-optimizer-grill" in n]
                        self.assertEqual(len(extras), 1 if "plugin" in path.name else 0)
                        optimizer = [n for n in skill_files if n not in extras]
                        self.assertEqual(len(optimizer), 1)
                        self.assertEqual(
                            archive.read(optimizer[0]).decode("utf-8"),
                            self.skill_text.rstrip() + "\n",
                        )


if __name__ == "__main__":
    unittest.main()
