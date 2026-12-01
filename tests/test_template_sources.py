import re
import subprocess
import sys
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt


class TemplateSourcesTests(unittest.TestCase):
    def test_published_guide_matches_catalog(self):
        root = Path(__file__).resolve().parents[1]
        rendered = subprocess.check_output(
            [sys.executable, root / "scripts/render-template-sources.py"],
            text=True, encoding="utf-8",
        )
        self.assertEqual((root / "TEMPLATE-SOURCES.md").read_text(encoding="utf-8"), rendered,
                         "Regenerate TEMPLATE-SOURCES.md with scripts/render-template-sources.py")

    def test_local_source_links_resolve_in_the_checkout(self):
        root = Path(__file__).resolve().parents[1]
        guide = (root / "TEMPLATE-SOURCES.md").read_text(encoding="utf-8")
        markdown = MarkdownIt()
        for block in markdown.parse(guide):
            for token in block.children or []:
                if token.type != "link_open":
                    continue
                url = urlsplit(token.attrs["href"])
                if url.scheme or url.netloc:
                    continue
                with self.subTest(link=token.attrs["href"]):
                    target = root / unquote(url.path)
                    self.assertTrue(target.is_file())
                    if url.fragment:
                        headings = re.findall(r"^#{1,6} (.+)$", target.read_text(encoding="utf-8"), re.M)
                        anchors = [re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings]
                        self.assertIn(unquote(url.fragment), anchors)
