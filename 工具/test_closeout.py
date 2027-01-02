"""副本盘点的范围和只读性。"""

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
import stat
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import art_closeout


class CloseoutTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()

    def test_counts_only_task_files(self):
        for name in ("exports/a.png", "exports/take/b.png", "work.blend",
                     ".git/index", ".codex/sessions/test"):
            p = self.root / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(b"123")
        before = {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        report = art_closeout.inspect(self.root)
        self.assertEqual(report.files, 3)
        self.assertEqual(report.sizes["exports"], 6)
        self.assertEqual(sum(report.sizes.values()), 9)
        self.assertEqual(before, {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()})
        for name in (".codex/sessions", ".git", ".git/index", ".GIT/objects"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                art_closeout.inspect(self.root / name)

    def test_worktree_pointer_is_not_counted(self):
        (self.root / ".git").write_text("gitdir: ../repo", encoding="utf-8")
        report = art_closeout.inspect(self.root)
        self.assertEqual(report.files, 0)
        self.assertIsNone(report.latest)

    def test_incomplete_scan_still_reports_other_folders(self):
        source = self.root / "work.blend"
        source.write_bytes(b"abc")
        out, err = StringIO(), StringIO()
        args = ["art_closeout.py", str(self.root / ".git"), str(self.root)]
        with patch("sys.argv", args), redirect_stdout(out), redirect_stderr(err):
            self.assertEqual(art_closeout.main(), 1)
        self.assertIn(".git", err.getvalue())
        self.assertIn("1 个文件，合计 3 字节", out.getvalue())
        self.assertEqual(art_closeout.inspect(self.root).latest, source.stat().st_mtime)

    def test_skip_reparse_points(self):
        junction = SimpleNamespace(st_mode=stat.S_IFDIR, st_file_attributes=stat.FILE_ATTRIBUTE_REPARSE_POINT)
        self.assertTrue(art_closeout.redirected(junction))
        self.assertTrue(art_closeout.redirected(SimpleNamespace(st_mode=stat.S_IFLNK)))

    def test_reject_roots_and_missing_paths(self):
        with self.assertRaises(ValueError):
            art_closeout.inspect(self.root.anchor)
        with self.assertRaises(FileNotFoundError):
            art_closeout.inspect(self.root / "missing")
        self.assertEqual(art_closeout.inspect(self.root).files, 0)
