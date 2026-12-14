"""Offline regression checks for the optional comparison report."""

import base64
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image, PngImagePlugin


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "generate_comparison.py"


class ComparisonTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        self.output = self.folder / "comparison.html"
        metadata = PngImagePlugin.PngInfo()
        metadata.add_text("Comment", "private fixture metadata")
        for name, color in [("old.png", "red"), ("new.png", "blue")]:
            Image.new("RGB", (20, 10), color).save(self.folder / name, pnginfo=metadata)

    def generate(self, *extra, after="new.png"):
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--title", "Sample", "--out", str(self.output),
             "--pair", "Phone", "old.png", after, "--change", "Spacing",
             "--check", "Rendered", *extra],
            cwd=self.folder, capture_output=True, text=True,
        )

    def test_approval_required(self):
        result = self.generate()
        self.assertIn("--approved", result.stderr)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(self.output.exists())

    def test_bad_pairs_leave_no_output(self):
        Image.new("RGB", (21, 10)).save(self.folder / "wrong.png")
        (self.folder / "bad.png").write_bytes(b"invalid")
        for name in ("wrong.png", "bad.png", "missing.png"):
            with self.subTest(name=name):
                self.assertNotEqual(self.generate("--approved", after=name).returncode, 0)
                self.assertFalse(self.output.exists())
        duplicate = self.generate("--approved", "--pair", "phone", "old.png", "new.png")
        self.assertNotEqual(duplicate.returncode, 0)
        self.assertFalse(self.output.exists())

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

    def test_existing_output_is_preserved(self):
        self.output.write_text("existing work")
        self.assertNotEqual(self.generate("--approved").returncode, 0)
        self.assertEqual(self.output.read_text(), "existing work")


if __name__ == "__main__":
    unittest.main()
