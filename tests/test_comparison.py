"""Offline regression checks for the optional comparison report."""

import base64
import io
import json
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

from PIL import Image, PngImagePlugin


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "generate_comparison.py"


class ComparisonTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.base = Path(folder.name).resolve()
        self.folder = self.base / "shop"
        self.folder.mkdir()
        self.root = self.base / "shop-reports"
        self.output = self.root / "ui-comparison" / date.today().isoformat() / "comparison.html"
        metadata = PngImagePlugin.PngInfo()
        metadata.add_text("Comment", "private fixture metadata")
        for name, color in [("old.png", "red"), ("new.png", "blue")]:
            Image.new("RGB", (20, 10), color).save(self.folder / name, pnginfo=metadata)

    def generate(self, *extra, after="new.png", auto=False):
        output = [] if auto else ["--out", str(self.output)]
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--title", "Sample", *output,
             "--pair", "Phone", "old.png", after, "--change", "Spacing",
             "--check", "Rendered", *extra],
            cwd=self.folder, capture_output=True, text=True,
        )

    def test_approval_required(self):
        result = self.generate()
        self.assertIn("--approved", result.stderr)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(self.root.exists())

    def test_bad_pairs_leave_no_output(self):
        Image.new("RGB", (21, 10)).save(self.folder / "wrong.png")
        (self.folder / "bad.png").write_bytes(b"invalid")
        for name in ("wrong.png", "bad.png", "missing.png"):
            with self.subTest(name=name):
                self.assertNotEqual(self.generate("--approved", after=name).returncode, 0)
                self.assertFalse(self.root.exists())
        duplicate = self.generate("--approved", "--pair", "phone", "old.png", "new.png")
        self.assertNotEqual(duplicate.returncode, 0)
        self.assertFalse(self.root.exists())

    def test_notes_are_inert_and_png_metadata_is_removed(self):
        note = "</script><script>throw 123</script>"
        result = self.generate("--approved", "--limit", note)
        self.assertEqual(result.returncode, 0, result.stderr)
        page = self.output.read_text(encoding="utf-8")
        self.assertNotIn(note, page)
        self.assertNotIn(str(self.folder), page)
        payload = page.split('type="application/json">', 1)[1].split("</script>", 1)[0]
        data = json.loads(payload)
        self.assertEqual(data["limits"], [note])
        for key, color in [("before", (255, 0, 0)), ("after", (0, 0, 255))]:
            raw = base64.b64decode(data["views"][0][key].split(",", 1)[1])
            with Image.open(io.BytesIO(raw)) as image:
                self.assertEqual(image.size, (20, 10))
                self.assertEqual(image.getpixel((0, 0)), color)
                self.assertNotIn("Comment", image.info)

    def test_one_external_tree_for_repeat_runs_and_worktrees(self):
        (self.folder / ".git").write_text("gitdir: elsewhere")
        nested = self.folder / "frontend"
        nested.mkdir()
        (nested / ".git").mkdir()
        previous = self.root / "qa" / "history.html"
        previous.parent.mkdir(parents=True)
        previous.write_text("preserve")
        before = set(self.folder.rglob("*"))
        reports = []
        for directory in (self.folder, nested):
            result = self.generate("--approved", "--project-root", str(directory), auto=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            path = Path(result.stdout.strip())
            self.assertEqual(path.parent, self.output.parent)
            self.assertTrue(path.is_file())
            reports.append(path)
        self.assertNotEqual(*reports)
        self.assertEqual(previous.read_text(), "preserve")
        self.assertEqual(set(self.folder.rglob("*")), before)
        self.assertEqual(set(self.base.iterdir()), {self.root, self.folder})

    def test_established_external_layout_is_reused(self):
        reports = self.base / "Review Archive"
        current = reports / "Release A"
        current.mkdir(parents=True)
        self.output = current / "Filters.html"
        result = self.generate("--approved", "--reports-dir", str(reports))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(Path(result.stdout.strip()), self.output)
        result = self.generate("--approved", "--reports-dir", str(current), auto=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(Path(result.stdout.strip()).parent, current)
        self.assertEqual(list(reports.iterdir()), [current])
        self.assertFalse(self.root.exists())

    def test_rejects_in_project_and_unmanaged_output(self):
        for parent in [self.folder, self.folder / "docs", self.base / "other"]:
            self.output = parent / "comparison.html"
            result = self.generate("--approved")
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(self.output.exists())
        self.assertFalse(self.root.exists())

    def test_rejects_unsafe_report_roots_and_escapes(self):
        archive = self.base / "archive"
        archive.mkdir()
        repo = archive / "checkout"
        repo.mkdir()
        (repo / ".git").touch()
        (archive / "alias").symlink_to(self.folder, target_is_directory=True)
        for root, parent in [(archive, repo), (archive, archive / "alias"),
                             (archive, archive / ".." / "shop"), (self.folder, self.folder),
                             (self.base, self.base), (repo, repo)]:
            with self.subTest(root=root, parent=parent):
                self.output = parent / "report.html"
                result = self.generate("--approved", "--reports-dir", str(root))
                self.assertNotEqual(result.returncode, 0)
                self.assertFalse(self.output.exists())
        self.root.symlink_to(self.folder, target_is_directory=True)
        self.assertNotEqual(self.generate("--approved", auto=True).returncode, 0)
        self.assertFalse((self.folder / "ui-comparison").exists())

    def test_details_bind_by_label_and_are_inert(self):
        note = "</script><script>throw 123</script>"
        result = self.generate("--approved", "--pair", "Wide", "old.png", "new.png",
                               "--view", "PHONE", "Inbox", "mobile",
                               "--view-change", "Phone", "First", "--view-change", "Phone", note,
                               "--view-check", "Wide", "Keyboard")
        self.assertEqual(result.returncode, 0, result.stderr)
        page = self.output.read_text()
        self.assertNotIn(note, page)
        data = json.loads(page.split('type="application/json">', 1)[1].split("</script>", 1)[0])
        phone, wide = data["views"]
        self.assertEqual((phone["page"], phone["device"], phone["height"]), ("Inbox", "Mobile", 10))
        self.assertEqual(phone["changes"], ["First", note])
        self.assertNotIn("checks", phone)
        self.assertEqual(wide["checks"], ["Keyboard"])
        self.assertNotIn("changes", wide)
        self.assertEqual(data["changes"], ["Spacing"])

    def test_captions_are_optional_and_safe(self):
        note = "</script><script>throw 123</script>"
        result = self.generate("--approved", "--captions", "PHONE", note, "Visible")
        self.assertEqual(result.returncode, 0, result.stderr)
        page = self.output.read_text()
        self.assertNotIn(note, page)
        data = json.loads(page.split('type="application/json">', 1)[1].split("</script>", 1)[0])
        self.assertEqual(data["views"][0]["captions"], {"before": note, "after": "Visible"})

    def test_invalid_details_create_no_reports(self):
        view = ["--view", "Phone", "Inbox", "Mobile"]
        captions = ["--captions", "Phone", "First", "Second"]
        for options in [captions * 2, ["--captions", "Other", "Before", "After"],
                        captions[:-1] + [" "], view + view, view[:-1] + ["unknown"], ["--view", "Other", "Inbox", "Mobile"],
                        ["--view-change", "Missing", "Text"], ["--view-check", "Phone", " "]]:
            with self.subTest(options=options):
                result = self.generate("--approved", *options)
                self.assertNotEqual(result.returncode, 0)
                self.assertFalse(self.root.exists())

    def test_existing_output_is_preserved(self):
        self.output.parent.mkdir(parents=True)
        self.output.write_text("existing work")
        self.assertNotEqual(self.generate("--approved").returncode, 0)
        self.assertEqual(self.output.read_text(), "existing work")


if __name__ == "__main__":
    unittest.main()
