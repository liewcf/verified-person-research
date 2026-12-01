"""Exercise validator failures against disposable copies of the package."""

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SOURCE = Path(__file__).resolve().parents[1]


class ValidatorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "package"
        self.root.mkdir()
        # Exercise the standalone package without copying local reports or optional evidence.
        for name in (
            "SKILL.md",
            "README.md",
            "RELEASES.md",
            "CONTEXT.md",
            "VERIFICATION.md",
            "references/mode-policy.md",
            "references/verification-policy.md",
            "references/report-template.md",
            "references/search-playbook.md",
            "evals/evals.json",
            "evals/trigger-eval.json",
            "scripts/validate.py",
        ):
            destination = self.root / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(SOURCE / name, destination)

    def validate(self):
        return subprocess.run(
            [sys.executable, "-B", "scripts/validate.py"],
            cwd=self.root,
            text=True,
            capture_output=True,
            check=False,
        )

    def assert_failure(self, expected):
        result = self.validate()
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn(expected, result.stdout)
        self.assertNotIn("Traceback", result.stderr)

    def update_json(self, relative_path, change):
        path = self.root / relative_path
        document = json.loads(path.read_text(encoding="utf-8"))
        change(document)
        path.write_text(json.dumps(document), encoding="utf-8")

    def test_valid_package(self):
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_missing_frontmatter_reports_failure(self):
        (self.root / "SKILL.md").write_text("No metadata here\n", encoding="utf-8")
        self.assert_failure("SKILL.md is missing YAML front matter")

    def test_invalid_and_missing_modes_report_failure(self):
        def change(document):
            document["evals"][0]["mode"] = []
            del document["evals"][1]["mode"]

        self.update_json("evals/evals.json", change)
        result = self.validate()
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("evaluation 0 has an invalid mode", result.stdout)
        self.assertIn("evaluation 1 has an invalid mode", result.stdout)
        self.assertNotIn("Traceback", result.stderr)

    def test_invalid_trigger_mode_reports_failure(self):
        self.update_json("evals/trigger-eval.json", lambda cases: cases[0].update(expected_mode={}))
        self.assert_failure("positive case must declare a valid expected_mode")

    def test_duplicate_trigger_query_reports_failure(self):
        def change(cases):
            cases[1]["query"] = cases[0]["query"]

        self.update_json("evals/trigger-eval.json", change)
        self.assert_failure("duplicate query")

    def test_repository_requires_evidence_but_package_can_omit_it(self):
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        (self.root / ".git").mkdir()
        self.assert_failure("repository is missing its release evidence directory")


if __name__ == "__main__":
    unittest.main()
