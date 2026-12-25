"""Fault injection for docs, using isolated copies and controlled network results."""

import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import api_reference as api
import doc_checks as checks
from docs import ROOT, inventory


class Evidence(unittest.TestCase):
    def test_api_drift(self):
        with tempfile.TemporaryDirectory() as d:
            for file, old, new, name in [
                ("html", "move v: Html", "v: Html", "Html.take"),
                (
                    "errors",
                    "- \x60InvalidContext\x60",
                    "- \x60Other\x60",
                    "RenderError",
                ),
                ("limits", "- \x60OutputBytes\x60\n", "", "LimitKind"),
            ]:
                path = Path(d) / file
                body = (api.OUT / (file + ".md")).read_text()
                changed = body.replace(old, new, 1)
                path.write_text(changed)
                with self.assertRaisesRegex(ValueError, name):
                    api.compare(path, body)
                self.assertEqual(path.read_text(), changed)

    def test_compiler_input(self):
        with patch.object(
            api.subprocess,
            "check_output",
            return_value=b'{"sigs": [], "ok":true,"count":0}',
        ):
            with self.assertRaisesRegex(ValueError, "incomplete"):
                api.inspect("html_dsl")
        with self.assertRaises(ValueError):
            list(api.members("Field(Vec<str>"))

    def test_excerpts(self):
        for body in ["missing", "same"]:
            with self.assertRaisesRegex(ValueError, "excerpt"):
                checks.excerpt(body, "same\nsame", "example")
        for key in ["docs/limits.md", "docs/getting-started.md"]:
            pages = inventory()
            blocks = pages[key][2]
            kind, body, line = blocks[-1]
            blocks[-1] = (kind, body + " changed", line)
            with self.assertRaisesRegex(ValueError, "excerpt|HTML mismatch"):
                checks.snippets(pages)

    def test_procedure(self):
        pages = inventory()
        expected = json.loads((ROOT / "tools/procedures.json").read_text())
        self.assertEqual(checks.procedures(pages), expected)
        for command in ["cd elsewhere", "sh examples/run.sh typo"]:
            blocks = pages["docs/installation.md"][2]
            blocks[0] = ("sh", command, blocks[0][2])
            self.assertNotEqual(checks.procedures(pages), expected)

    def test_protections(self):
        index = json.loads((ROOT / "tests/security.json").read_text())
        with self.assertRaisesRegex(ValueError, "security"):
            checks.security(index, {"security": dict(index, text={})})

    def test_links(self):
        def fake(*args, **kwargs):
            self.assertLessEqual(kwargs["timeout"], 60)
            return subprocess.CompletedProcess(args, code, "", "controlled")

        url = "https://example.invalid/"
        for code in (22, 28):
            with self.assertRaisesRegex(ValueError, url):
                checks.probe(url, fake)
        code = 0
        self.assertEqual(checks.probe(url, fake), url)

    def test_preparation(self):
        with tempfile.TemporaryDirectory() as d:
            dest = Path(d)
            for name in ("examples", "http", "tests", "tools", "docs"):
                shutil.copytree(ROOT / name, dest / name)
            for p in ROOT.glob("*.blood"):
                if p.is_file():
                    shutil.copyfile(p, dest / p.name)
            for args, marker in [
                (["sh", "tests/reference-http.sh"], "tests/http.sh fetch"),
                (["sh", "examples/run.sh", "tasks"], "htmx-browser.sh fetch"),
                (["sh", "examples/run.sh", "graphql"], "graphql.sh fetch"),
            ]:
                result = subprocess.run(
                    args, cwd=dest, capture_output=True, text=True, timeout=15
                )
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(marker, result.stderr)
            self.assertFalse((dest / ".blood").exists())


if __name__ == "__main__":
    unittest.main()
