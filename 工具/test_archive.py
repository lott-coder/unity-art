"""Check that a documentation checkout cannot hide unregistered broken links."""
from pathlib import Path
import subprocess
import tempfile
import unittest

import art
import art_archive


class ArchiveTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve()
        self.catalog = self.root / art_archive.CATALOG
        self.catalog.parent.mkdir()
        self.file = self.root / "项目/山城/制作/水面.png"
        self.file.parent.mkdir(parents=True)
        self.page = self.root / "README.md"
        self.page.write_text("[水面](项目/山城/制作/水面.png)", encoding="utf-8")

    def test_only_exact_entries_in_docs_mode(self):
        self.catalog.write_text(art_archive.HEADER + "\n项目/山城/制作/水面.png\t1\t" + "a"*64 + "\n",
                                encoding="utf-8")
        body = self.page.read_text(encoding="utf-8") + "[拼错](项目/山城/制作/水.png)"
        issues = []
        list(art.local_links(self.root, self.page, body, issues))
        self.assertEqual(len(issues), 2)
        stats = art.CheckStats()
        issues = []
        list(art.local_links(self.root, self.page, body, issues, stats=stats,
                             catalog=art_archive.read_catalog(self.root)))
        self.assertEqual(stats.local_only, 1)
        self.assertEqual(len(issues), 1)
        self.assertIn("水.png", issues[0])

    def test_reject_unsafe_entries(self):
        for name in ["项目/山城/../水.png", "项目/山城/README.md", "项目/山城/运行.log",
                     "/外部/水.png", "示例/实作/双斩.mp4", "示例/夜巡电台-票签交接.mp4"]:
            with self.subTest(name=name):
                self.catalog.write_text(art_archive.HEADER + "\n" + name + "\t1\t" + "f"*64 + "\n",
                                        encoding="utf-8")
                with self.assertRaises(ValueError):
                    art_archive.read_catalog(self.root)

    def test_local_demos_and_tracked_example_have_distinct_scope(self):
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        folder = self.root / "示例"
        folder.mkdir()
        for name in ("逆潮.mp4", "双斩.mp4"):
            (folder / name).write_bytes(b"video")
        self.page.write_text("[旧](示例/逆潮.mp4) [新](示例/双斩.mp4)", encoding="utf-8")
        rows = list(art_archive.entries(self.root))
        self.assertEqual(art_archive.parse_catalog(self.root, rows), {folder / "逆潮.mp4"})
        subprocess.run(["git", "add", "-f", "--", "示例/逆潮.mp4"], cwd=self.root, check=True)
        self.assertEqual(list(art_archive.entries(self.root)), [art_archive.HEADER])

    def test_catalog_detects_changed_bytes_and_missing_original(self):
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        self.file.write_bytes(b"1")
        old = list(art_archive.entries(self.root))
        self.assertEqual(len(old), 2)
        self.file.write_bytes(b"2")
        self.assertNotEqual(old, list(art_archive.entries(self.root)))
        self.file.unlink()
        with self.assertRaises(ValueError):
            list(art_archive.entries(self.root))

    def test_project_ignores_media_but_keeps_records(self):
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        (self.root / ".gitignore").write_bytes((art.ROOT / ".gitignore").read_bytes())
        for path in ["项目/山城/项目卡.md", "项目/山城/制作/接入.md", "项目/本地原件.tsv",
                     "工具/校验.py", "项目/山城/制作/模型.blend", "项目/山城/制作/试片.png",
                     "项目/山城/制作/副本/data.asset", "项目/山城/制作/取帧.py", "实战.mp4"]:
            ignored = subprocess.run(["git", "check-ignore", "-q", "--", path], cwd=self.root)
            self.assertEqual(ignored.returncode, int(path.endswith((".md", ".tsv", "校验.py"))), path)
