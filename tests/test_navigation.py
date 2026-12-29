"""Exercise branch navigation with local names only. No archive access is needed."""

import json
import re
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


def handout(event: str, filename: str) -> str:
    for part in (event, filename):
        if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]*", part):
            raise ValueError("Expected one path component")
    return f"releases/download/handouts-{event}/{filename}"


class NavigationTests(unittest.TestCase):
    def test_handout_is_separate_from_index_release(self) -> None:
        page = (ROOT / "README.md").read_text()
        version = (ROOT / "version.txt").read_text().strip()
        self.assertIn(f"Index version **{version}**", page)
        tag = json.loads((ROOT / "docs/_meta/status.json").read_text())["releaseTag"]
        self.assertTrue(tag.startswith("handouts-"))
        self.assertIn(f"/releases/tag/{tag}", page)
        self.assertNotIn(f"/releases/tag/v{version}", page)
        self.assertIn("handouts-<competition>", page)
        self.assertIn("index.json", page)
        self.assertIn("release_track: custom", (ROOT / "atelier.yaml").read_text())
        name = handout("4-Example", "sample.txt")
        self.assertEqual(name, "releases/download/handouts-4-Example/sample.txt")
        self.assertNotIn(f"/v{version}/", name)
        for part in ("..", "a/b", "%2e%2e", ".git", "https://example.org", "a\\b"):
            with self.assertRaises(ValueError):
                handout(part, "sample.txt")
            with self.assertRaises(ValueError):
                handout("4-Example", part)

    def test_index_links_stay_in_the_index(self) -> None:
        page = (ROOT / "README.md").read_text()
        paths = re.findall(r"\]\(([^)]+)\)", page)
        self.assertIn("assets/ctf-dabadaba-saves.svg", paths)
        self.assertIn('alt="Atelier Saves archive disk"', page)
        self.assertIn("competition branch, the commit", page)
        self.assertIn("release tag and asset name", page)
        for target in paths:
            url = urlsplit(target)
            if url.scheme:
                self.assertEqual(url.scheme, "https")
                continue
            path = (ROOT / unquote(url.path)).resolve()
            self.assertTrue(path.is_relative_to(ROOT) and path.is_file(), target)
