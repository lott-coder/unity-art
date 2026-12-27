"""只在临时目录构造小型 SVG，核对结构提示与读取范围。"""

from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys
import unittest
from unittest.mock import patch

from art_svg import inspect_svg


class SvgInspection(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "角色.svg"

    def inspect(self, source):
        self.path.write_bytes(source.encode("utf-8"))
        result = inspect_svg(self.path)
        self.assertEqual(self.path.read_bytes(), source.encode("utf-8"))
        self.assertIn(str(self.path), result)
        self.assertEqual(len(result.splitlines()), 1)
        return result

    def test_image_wrapper_is_a_hint_without_data(self):
        result = self.inspect('<svg><image href="data:image/png;base64,SECRET"/></svg>')
        self.assertIn("正文独立路径 0", result)
        self.assertIn("嵌入图像 1", result)
        self.assertIn("需检查", result)
        self.assertNotIn("SECRET", result)
        self.assertNotIn("data:", result)

    def test_paths_and_other_shapes(self):
        result = self.inspect('''<svg xmlns="http://www.w3.org/2000/svg">
            <g><path d="M0 0Z"/><a><path d="M1 2Z"/></a></g>
            <path/><path d="  "/><path d="none"/>
            <rect/><circle/><ellipse/><line/><polygon/><polyline/></svg>''')
        self.assertIn("正文独立路径 2，其他矢量图元 6", result)
        self.assertNotIn("合格", result)

    def test_mixed_art_and_links_are_not_resolved(self):
        source = '''<s:svg xmlns:s="http://www.w3.org/2000/svg"
                           xmlns:xlink="http://www.w3.org/1999/xlink">
            <s:image href="https://example.invalid/secret.png"/>
            <s:image xlink:href="relative.png"/>
            <s:image xlink:href="DATA:image/png;base64,SECRET"/>
            <s:path d="M0 0Z"/><s:use href="other.svg#id"/></s:svg>'''
        self.path.write_bytes(source.encode("utf-8"))
        with patch.object(Path, "open", autospec=True, side_effect=Path.open) as opened, \
                patch("urllib.request.urlopen") as fetch:
            result = inspect_svg(self.path)
        opened.assert_called_once_with(self.path, "rb")
        fetch.assert_not_called()
        self.assertIn("正文独立路径 1", result)
        self.assertIn("嵌入图像 1，外链图像 2，use 1（未展开）", result)
        for snippet in ("example.invalid", "relative.png", "other.svg", "SECRET"):
            self.assertNotIn(snippet, result)

    def test_definitions_and_instances_are_not_direct_paths(self):
        result = self.inspect('''<svg>
            <defs><g><path d="M1 2Z"/><image href="ref.png"/></g></defs>
            <symbol id="s"><path d="M1 2Z"/></symbol>
            <clipPath><path d="M1 2Z"/></clipPath><mask><circle/></mask>
            <g><use href="#s"/><use href="#s"/></g></svg>''')
        self.assertIn("正文独立路径 0，其他矢量图元 0", result)
        self.assertIn("外链图像 1，use 2", result)
        self.assertIn("需检查", result)

    def test_invalid_xml_non_svg_and_entities(self):
        for source in ("", "<svg>", "<html/>", '<svg xmlns="urn:other"/>',
                       '<!DOCTYPE svg [<!ENTITY x "SECRET">]><svg>&x;</svg>'):
            with self.subTest(source=source):
                self.path.write_bytes(source.encode("utf-8"))
                with self.assertRaises(ValueError) as caught:
                    inspect_svg(self.path)
                self.assertNotIn("SECRET", str(caught.exception))

    def test_io_errors_are_not_treated_as_svg_content(self):
        with self.assertRaises(FileNotFoundError):
            inspect_svg(self.path)

    def test_cli_reports_each_source_and_propagates_failures(self):
        self.path.write_text('<svg><image href="ref.png"/></svg>', encoding="utf-8")
        cli = Path(__file__).with_name("art.py")
        cmd = [sys.executable, "-B", "-X", "utf8", str(cli), "inspect-svg"]
        good = subprocess.run([*cmd, str(self.path)], capture_output=True, encoding="utf-8")
        self.assertEqual(good.returncode, 0, good.stderr)
        self.assertIn("需检查是否仅包裹图像", good.stdout)
        bad = subprocess.run([*cmd, str(self.path.with_name("缺件.svg")), str(self.path)],
                             capture_output=True, encoding="utf-8")
        self.assertEqual(bad.returncode, 1)
        self.assertIn("缺件.svg", bad.stderr)
        self.assertIn("外链图像 1", bad.stdout)
