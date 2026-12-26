import tempfile
import unittest
from pathlib import Path
from orbitlink import extract_links, check_directory


class OrbitLinkTests(unittest.TestCase):
    def test_finds_missing_relative_link(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "index.html").write_text('<a href="missing.html">Missing</a>', encoding="utf-8")
            findings = check_directory(root)
            self.assertEqual(len(findings), 1)
            self.assertEqual(findings[0]["link"], "missing.html")

    def test_extracts_href_and_src(self) -> None:
        links = extract_links('<a href="a.html"><img src="b.png"></a>')
        self.assertEqual(links, ["a.html", "b.png"])


if __name__ == "__main__":
    unittest.main()
