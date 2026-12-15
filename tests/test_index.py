"""Checks for the static hello page. Standard library only."""
import pathlib
import re
import unittest
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent
INDEX = ROOT / "index.html"


class TagCollector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []
        self.h1_text = ""
        self._in_h1 = False

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))
        if tag == "h1":
            self._in_h1 = True

    def handle_endtag(self, tag):
        if tag == "h1":
            self._in_h1 = False

    def handle_data(self, data):
        if self._in_h1:
            self.h1_text += data


class IndexPageTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = INDEX.read_text(encoding="utf-8")
        cls.parser = TagCollector()
        cls.parser.feed(cls.html)

    def test_heading_says_hello(self):
        self.assertEqual(self.parser.h1_text.strip(), "Hello from PPI Irlandia")

    def test_has_language_and_title(self):
        html_tags = [a for t, a in self.parser.tags if t == "html"]
        self.assertEqual(html_tags[0].get("lang"), "en")
        self.assertIn("<title>Hello from PPI Irlandia</title>", self.html)

    def test_no_scripts_iframes_or_forms(self):
        tags = {t for t, _ in self.parser.tags}
        for banned in ("script", "iframe", "form", "embed", "object"):
            self.assertNotIn(banned, tags, f"<{banned}> is not allowed")

    def test_no_external_resources(self):
        # GDPR-04: nothing loads from third parties.
        self.assertIsNone(re.search(r"(src|href)\s*=\s*[\"']?(https?:)?//", self.html))

    def test_has_restrictive_csp(self):
        csp = [a.get("content", "") for t, a in self.parser.tags
               if t == "meta" and a.get("http-equiv", "").lower() == "content-security-policy"]
        self.assertTrue(csp, "missing Content-Security-Policy meta tag")
        self.assertIn("default-src 'none'", csp[0])


if __name__ == "__main__":
    unittest.main()
