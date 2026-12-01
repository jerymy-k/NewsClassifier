import unittest

import sys
from pathlib import Path

project_root = next(
    (path for path in (Path.cwd(), *Path.cwd().parents)
     if (path / "src" / "text_cleaning.py").is_file()),
    None,
)
if project_root is None:
    raise FileNotFoundError("Could not find src/text_cleaning.py from the notebook directory.")

sys.path.insert(0, str(project_root))
from src.text_cleaning import clean_text


class CleanTextTests(unittest.TestCase):
    def test_removes_html_and_decodes_entities(self):
        self.assertEqual(
            clean_text("<p>R&amp;D&nbsp;News #39;s</p>"),
            "r d news's",
        )

    def test_removes_urls_and_special_characters(self):
        self.assertEqual(
            clean_text("Read https://example.com/a?q=1, and www.example.org/test!"),
            "read and",
        )

    def test_lowercases_and_normalizes_whitespace(self):
        self.assertEqual(
            clean_text("  Breaking--NEWS\n\t now!!!  "),
            "breaking news now",
        )


if __name__ == "__main__":
    unittest.main()
