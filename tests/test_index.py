# SPDX-License-Identifier: MIT
"""Offline checks for the main branch index. No competition files are read."""

import hashlib
import json
import unittest
from pathlib import Path

from tools.version_code import resolve_version

ROOT = Path(__file__).resolve().parents[1]


def manifest(files: dict[str, bytes]) -> dict[str, str]:
    return {name: hashlib.sha256(data).hexdigest() for name, data in files.items()}


class ArchiveIndexTests(unittest.TestCase):
    def test_public_licence_boundary(self) -> None:
        self.assertIn("CC0 1.0 Universal", (ROOT / "LICENSE").read_text())
        self.assertTrue((ROOT / "LICENSE-CODE").read_text().startswith("MIT License"))
        notice = (ROOT / "NOTICE").read_text()
        for clause in ("CC0 1.0", "MIT for scripts", "respective rights holders", "Removal policy"):
            self.assertIn(clause, notice)

    def test_version_and_notes(self) -> None:
        identity, code = resolve_version((ROOT / "version.txt").read_text().strip())
        registry = json.loads((ROOT / "docs/_meta/versions.json").read_text())
        self.assertEqual(registry["current"], identity)
        self.assertEqual(
            [row["versionCode"] for row in registry["versions"] if row["id"] == identity], [code]
        )
        self.assertTrue(
            (ROOT / "CHANGELOG.md")
            .read_text()
            .rstrip()
            .endswith(f"**Version code/name: {code} / {identity}.**")
        )

    def test_maintenance_notes(self) -> None:
        base = ROOT / "docs/prompts"
        pins = (base / "verbatim.txt").read_text().splitlines()
        self.assertTrue(pins)
        for row in pins:
            relative, digest = row.split()
            file = (base / relative).resolve()
            self.assertTrue(file.is_relative_to(base))
            self.assertFalse(file.is_relative_to(base / "local"))
            self.assertEqual(hashlib.sha256(file.read_bytes()).hexdigest(), digest)

    def test_public_assets(self) -> None:
        files = {p.name: p.read_bytes() for p in (ROOT / "assets").iterdir() if p.is_file()}
        expected = json.loads((ROOT / "docs/_meta/artwork.json").read_text())
        self.assertEqual(manifest(files), expected)

    def test_synthetic_manifest_detects_changed_or_extra_files(self) -> None:
        files = {"README.md": b"Index", "one.txt": b"One", "two.txt": b"Two"}
        expected = manifest(files)
        self.assertEqual(expected, manifest(dict(reversed(files.items()))))
        self.assertNotEqual(expected, manifest({**files, "one.txt": b"Changed"}))
        self.assertNotEqual(expected, manifest({**files, "extra.txt": b""}))
