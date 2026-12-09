from __future__ import annotations

import importlib.util
import io
import json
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
        self.assertEqual(len(cases), 10)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(sum(case["trigger"] for case in cases), 8)
        self.assertEqual(sum(not case["trigger"] for case in cases), 2)
        for case in cases:
            with self.subTest(case=case["id"]):
                self.assertTrue(case["checks"])
                self.assertIn(case["mode"], {"compact", "full", "none"})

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
                        self.assertEqual(len(skill_files), 1)
                        self.assertEqual(
                            archive.read(skill_files[0]).decode("utf-8"),
                            self.skill_text.rstrip() + "\n",
                        )


if __name__ == "__main__":
    unittest.main()
