"""Exercise opt-in, evidence and safe output for the summary generator."""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch

from PIL import Image


SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
with patch.object(sys, "path", [str(SCRIPTS), *sys.path]):
    import generate_improvement_summary as summary


class SummaryTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name).resolve()
        self.project = self.base / "example"
        self.project.mkdir()
        self.root = self.base / "example-reports"
        self.brief = self.base / "brief.json"
        self.data = dict(project="Example", author="Alex", authors=["private@example.org"],
                         start="2025-02-01", end="2025-02-28", summary="Fewer steps.",
                         groups=[dict(title="Review", text="Review orders in one place.")])

    def generate(self, *options, approved=True):
        self.brief.write_text(json.dumps(self.data))
        args = [sys.executable, "-B", str(SCRIPTS / "generate_improvement_summary.py"),
                "--input", str(self.brief), *options]
        if approved:
            args.append("--approved")
        return subprocess.run(args, cwd=self.project, capture_output=True, text=True)

    def payload(self, page):
        return json.loads(page.split('type="application/json">', 1)[1].split("</script>", 1)[0])

    def test_opt_in_external_output_and_missing_sources(self):
        self.assertNotEqual(self.generate(approved=False).returncode, 0)
        self.assertFalse(self.root.exists())
        note = "</script><script>throw 123</script>"
        self.data["summary"] = note
        self.data["groups"][0]["pairs"] = [dict(label="Lost", before="missing.png")]
        result = self.generate()
        self.assertEqual(result.returncode, 0, result.stderr)
        path = Path(result.stdout.strip())
        self.assertEqual(path.parent, self.root / "improvement-summary" / date.today().isoformat())
        self.assertEqual(list(self.root.rglob("*.html")), [path])
        self.assertFalse(path.stat().st_mode & 0o077)
        page = path.read_text()
        for sensitive in (note, str(self.base), "private@example.org", "missing.png"):
            self.assertNotIn(sensitive, page)
        data = self.payload(page)
        self.assertEqual(data["summary"], note)
        self.assertTrue(data["historyNote"] and data["notes"])
        self.assertFalse(data["views"] or data["releases"] or data["remaining"])
        self.assertEqual([row["status"] for row in data["checks"]], ["unknown", "unknown"])

    def test_flat_parent_and_existing_archive(self):
        archive = self.base / "archive"
        archive.mkdir()
        (self.project / ".git").mkdir()
        nested = self.project / "client"
        nested.mkdir()
        for directory, output in ((self.base, self.base / "weekly.html"),
                                  (archive, archive / "updates" / "weekly.html")):
            args = ("--project-root", str(nested), "--reports-dir", str(directory), "--out", str(output))
            result = self.generate(*args)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(Path(result.stdout.strip()), output)
            original = output.read_bytes()
            self.assertNotEqual(self.generate(*args).returncode, 0)
            self.assertEqual(output.read_bytes(), original)
        alias = self.base / "alias"
        alias.symlink_to(self.project, target_is_directory=True)
        for parent in (self.project, alias, nested, self.base / "another-project"):
            output = parent / "new.html"
            result = self.generate("--reports-dir", str(self.base), "--out", str(output))
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(output.exists())
        self.assertFalse(self.root.exists())

    def render_history(self):
        rows = [{"hash": character * 40, "date": "2025-02-10"} for character in "abc"]
        self.brief.write_text(json.dumps(self.data))
        args = summary.report_parser("test").parse_args(["--approved", "--project-root", str(self.project)])
        args.input = self.brief
        with patch.object(summary, "collect_history", return_value=(rows, "")), patch("builtins.print"):
            return self.payload(summary.make_report(args))

    def test_only_reviewed_release_membership_and_titles(self):
        self.data["groups"][0]["commits"] = ["aaaaaaaa", "bbbbbbbb"]
        self.data["commitTitles"] = {"aaaaaaaa": "Reviewed title"}
        release = dict(date="2025-02-12", title="First", text="Orders", source="Release log",
                       commits=["aaaaaaaa", "bbbbbbbb"])
        self.data["releases"] = [release]
        data = self.render_history()
        self.assertEqual(data["commitCount"], 3)
        self.assertEqual([row["title"] for row in data["releases"][0]["commits"]],
                         ["Reviewed title", "Review"])
        self.assertEqual([row["hash"] for row in data["remaining"]], ["c" * 40])
        for invalid in (["aaaaaaaa", "aaaaaaaa"], ["ffffffff"], ["a"]):
            release["commits"] = invalid
            with self.assertRaises(ValueError):
                self.render_history()

    def test_invalid_inputs_leave_no_report(self):
        for row in (dict(kind="test", status="verified"),
                    dict(kind="deployment", status="verified", source="Job 5"),
                    dict(kind="browser", status="failed"),
                    dict(kind="test", status="skipped", count=9, metric="Passed"),
                    dict(kind="other", status="successful")):
            self.data["checks"] = [dict(text="Check", **row)]
            self.assertNotEqual(self.generate().returncode, 0)
        self.data.pop("checks")
        for name, width in [("a.png", 320), ("b.png", 390)]:
            Image.new("RGB", (width, 640)).save(self.base / name)
        pair = dict(label="Phone", before="a.png", after="b.png", captions=dict(before="Old", after="New"))
        self.data["groups"][0]["pairs"] = [pair]
        self.assertNotEqual(self.generate().returncode, 0)
        pair.update(after="a.png", captions={"before": "Old"})
        self.assertNotEqual(self.generate().returncode, 0)
        self.assertFalse(self.root.exists())

    def test_text_only_without_git_or_pillow(self):
        self.brief.write_text(json.dumps(self.data))
        result = subprocess.run([sys.executable, "-B", "-S", str(SCRIPTS / "generate_improvement_summary.py"),
                                 "--approved", "--input", str(self.brief)], cwd=self.project,
                                env={**os.environ, "PATH": ""}, text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(self.payload(Path(result.stdout.strip()).read_text())["historyNote"])


if __name__ == "__main__":
    unittest.main()
