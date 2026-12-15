"""Exercise contribution attribution in an isolated, synthetic local repository."""

import importlib.util
import os
import subprocess
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "summary_history.py"
spec = importlib.util.spec_from_file_location("summary_history", SCRIPT)
history = importlib.util.module_from_spec(spec)
spec.loader.exec_module(history)


class HistoryTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.project = Path(folder.name).resolve()
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
                        GIT_COMMITTER_NAME="Build", GIT_COMMITTER_EMAIL="build@example.org",
                        GIT_COMMITTER_DATE="2025-01-01T00:00:00Z")
        self.git("init", "-q")
        self.tree = self.git("mktree")

    def git(self, *args):
        return subprocess.check_output(["git", *args], input="", text=True, env=self.env,
                                       cwd=self.project).strip()

    def commit(self, when, *parents, name="Alex", email="alex@example.org"):
        self.env.update(GIT_AUTHOR_DATE=when, GIT_AUTHOR_NAME=name, GIT_AUTHOR_EMAIL=email)
        args = [part for parent in parents for part in ("-p", parent)]
        sha = self.git("commit-tree", self.tree, *args, "-m", "private subject")
        self.git("update-ref", "HEAD", sha)
        return sha

    def collect(self, **options):
        scope = dict(project=self.project, authors=["ALEX@example.org"], start=date(2024, 3, 10),
                     end=date(2024, 3, 10), timezone="America/New_York")
        return history.collect_history(**{**scope, **options})

    def test_exact_aliases_author_dates_dst_merges_and_ref(self):
        early = self.commit("2024-03-10T04:59:59Z")
        first = self.commit("2024-03-10T05:00:00Z", early)
        other = self.commit("2024-03-10T12:00:00Z", first, name="Alex Jr", email="alex@example.org.uk")
        last = self.commit("2024-03-11T03:59:59Z", first, name="A. Example", email="alias@example.org")
        merge = self.commit("2024-03-10T16:00:00Z", other, last)
        self.commit("2024-03-11T04:00:00Z", merge)
        self.git("tag", "release/one", first)
        self.assertEqual(self.collect(authors=["alex@example.org", "a. example", "Alex"]), (
            [{"hash": first, "date": "2024-03-10"}, {"hash": last, "date": "2024-03-10"}], ""))
        self.assertEqual(self.collect(ref="release/one"), ([{"hash": first, "date": "2024-03-10"}], ""))
        self.assertEqual(self.collect(authors=["Build"])[0], [])

    def test_distinct_limitations_and_shallow_counts(self):
        unavailable = self.collect()
        sha = self.commit("2024-03-10T10:00:00Z")
        empty = self.collect(authors=["Someone else"])
        for rows, reason in [unavailable, empty, self.collect(authors=[])]:
            self.assertEqual(rows, [])
            self.assertTrue(reason)
        self.assertNotEqual(unavailable, empty)
        with patch.dict(os.environ, {"PATH": ""}):
            self.assertEqual(self.collect(), unavailable)
        (self.project / ".git" / "shallow").write_text(sha + "\n")
        rows, reason = self.collect()
        self.assertEqual(rows, [{"hash": sha, "date": "2024-03-10"}])
        self.assertIn("shallow", reason)

    def test_invalid_scopes(self):
        for options in ({"timezone": "Unknown/Zone"}, {"ref": "--all"}, {"ref": "HEAD..other"},
                        {"end": date(2024, 3, 9)}, {"authors": [""]}):
            with self.subTest(options=options), self.assertRaises(ValueError):
                self.collect(**options)
