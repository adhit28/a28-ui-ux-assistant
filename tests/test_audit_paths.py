"""Exercise evidence handling without launching a browser."""

import importlib.util
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "ui_audit.py"
spec = importlib.util.spec_from_file_location("ui_audit", SCRIPT)
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)


class EvidenceTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.base = Path(folder.name).resolve()

    def test_default_directories_are_private_and_unique(self):
        with patch.object(tempfile, "gettempdir", return_value=str(self.base)):
            first = audit.evidence_directory(None, ["mobile"])
            second = audit.evidence_directory(None, ["mobile"])
        self.assertNotEqual(first, second)
        for folder in (first, second):
            self.assertEqual(folder.parent, self.base)
            self.assertTrue(folder.is_dir())
            self.assertEqual(folder.stat().st_mode & 0o077, 0)

    def test_rejects_temp_inside_worktree(self):
        (self.base / ".git").touch()
        with patch.object(tempfile, "gettempdir", return_value=str(self.base)):
            with self.assertRaises(ValueError):
                audit.evidence_directory(None, ["mobile"])
        self.assertEqual(len(list(self.base.iterdir())), 1)

    def test_explicit_directories_protect_existing_evidence(self):
        for name in ("report.json", "mobile.png"):
            with self.subTest(name=name):
                folder = self.base / name
                self.assertEqual(audit.evidence_directory(folder, ["mobile"]), folder)
                target = folder / name
                target.write_text("prior")
                with self.assertRaises(FileExistsError):
                    audit.evidence_directory(folder, ["mobile"])
                self.assertEqual(target.read_text(), "prior")

    def test_dangling_link_is_preserved(self):
        link = self.base / "mobile.png"
        link.symlink_to("missing")
        with self.assertRaises(FileExistsError):
            audit.evidence_directory(self.base, ["mobile"])
        self.assertTrue(link.is_symlink())
