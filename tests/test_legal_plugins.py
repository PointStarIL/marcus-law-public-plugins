"""Offline checks for the legal plugins (no network, no keys).

1. Every Python script under plugins/ compiles.
2. The office-profile schema is identical in every plugin that carries a copy.
3. No file contains a hard-coded secret or a private-infrastructure identifier.
4. The per-skill test suites that ship with the plugins pass (run in a subprocess, network mocked inside them).

Run: python3 -m unittest discover -s tests
"""
import os
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGINS = ROOT / "plugins"
SKIP = {"ivrit-transcribe", "_template-plugin"}
SCHEMA = PLUGINS / "law-office-profile" / "skills" / "cold-start-interview" / "references" / "office-profile.md"

TEXT_EXT = {".md", ".py", ".json", ".txt", ".yml", ".yaml", ".js", ".sh", ".bat", ".ps1", ".toml", ".cfg", ".ini"}


def legal_plugins():
    return sorted(p for p in PLUGINS.iterdir() if p.is_dir() and p.name not in SKIP)


def text_files():
    for pdir in legal_plugins():
        for f in pdir.rglob("*"):
            if f.is_file() and f.suffix.lower() in TEXT_EXT:
                yield f


class TestScriptsCompile(unittest.TestCase):
    def test_all_python_compiles(self):
        bad = []
        for pdir in legal_plugins():
            for f in pdir.rglob("*.py"):
                try:
                    compile(f.read_text(encoding="utf-8"), str(f), "exec")
                except SyntaxError as e:
                    bad.append(f"{f.relative_to(ROOT)}: {e}")
        self.assertEqual(bad, [])


class TestOfficeProfileCopies(unittest.TestCase):
    def test_copies_identical(self):
        ref = SCHEMA.read_bytes()
        diff = []
        for pdir in legal_plugins():
            copy = pdir / "references" / "office-profile.md"
            if copy.exists() and copy.read_bytes() != ref:
                diff.append(str(copy.relative_to(ROOT)))
        self.assertEqual(diff, [], "office-profile.md must match the copy in law-office-profile")

    def test_dependent_plugins_have_copy(self):
        missing = []
        for pdir in legal_plugins():
            if pdir.name in {"law-office-profile", "handoff-prompt"}:
                continue
            if not (pdir / "references" / "office-profile.md").exists():
                missing.append(pdir.name)
        self.assertEqual(missing, [])


class TestNoSecretsOrPrivateIds(unittest.TestCase):
    PATTERNS = [
        (r"rpa_[A-Za-z0-9]{10,}", "RunPod key"),
        (r"sk-[A-Za-z0-9]{20,}", "API key"),
        (r"(?i)(api[_-]?key|secret|token)\s*=\s*[\"'][A-Za-z0-9]{16,}[\"']", "hard-coded key"),
        (r"192\.168\.\d+\.\d+", "LAN address"),
        (r"(?i)marcus-law\.co\.il", "office domain"),
        (r"מרכוס", "office name"),
        (r"(?i)C:\\Users\\(?!<)", "personal Windows path"),
        (r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", "account/org UUID"),
        (r"—", "em dash"),
    ]

    def test_clean(self):
        hits = []
        for f in text_files():
            txt = f.read_text(encoding="utf-8", errors="ignore")
            for pat, label in self.PATTERNS:
                if re.search(pat, txt):
                    hits.append(f"{f.relative_to(ROOT)}: {label}")
        self.assertEqual(hits, [])


class TestBundledSkillTests(unittest.TestCase):
    def test_bundled_suites(self):
        files = sorted(t for pdir in legal_plugins() for t in pdir.rglob("tests/test_*.py"))
        self.assertTrue(files)
        for f in files:
            with self.subTest(suite=str(f.relative_to(ROOT))):
                r = subprocess.run(
                    [sys.executable, f.name], cwd=str(f.parent),
                    capture_output=True, text=True, timeout=300,
                )
                self.assertEqual(r.returncode, 0, r.stdout[-2000:] + r.stderr[-2000:])


if __name__ == "__main__":
    unittest.main()
