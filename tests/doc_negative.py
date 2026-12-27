"""Fault injection for docs, using isolated copies and controlled network results."""

import json
import os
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
        with patch("toolchain.identity"), patch.object(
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
            dest = Path(d) / "checkout"
            dest.mkdir()
            empty = Path(d).resolve() / "empty"
            env = dict(os.environ, BLOOD_CACHE_DIR=str(empty), BLOOD_OFFLINE="1")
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
                    args, cwd=dest, env=env, capture_output=True, text=True, timeout=15
                )
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(marker, result.stderr)
            self.assertFalse((dest / ".blood").exists())

            # A directory, a legacy cache and another suite's contents are
            # never proof of preparation. Do not fetch anything in this test.
            import packages
            (dest / ".blood/http/pkgs").mkdir(parents=True)
            with patch.dict(os.environ, env):
                http = packages.cache_dir("http")
                graphql = packages.cache_dir("graphql")
            for scenario in ("legacy", "stale", "cross-suite", "incomplete"):
                if scenario == "stale":
                    (http.with_name(http.name + "-stale") / "v1/pkgs").mkdir(parents=True)
                if scenario == "cross-suite":
                    (graphql / "v1/pkgs").mkdir(parents=True, exist_ok=True)
                if scenario == "incomplete":
                    (http / "v1/pkgs").mkdir(parents=True, exist_ok=True)
                    (http / "v1/pkgs/.git-incomplete").write_text("missing receipt")
                result = subprocess.run(["sh", "examples/run.sh", "http"], cwd=dest, env=env,
                                        capture_output=True, text=True, timeout=20)
                self.assertNotEqual(result.returncode, 0, scenario)
                self.assertIn("sh tests/http.sh fetch", result.stderr)
            # Even same-version upstream drift must fail before any resolver call.
            lock = dest / "tests/graphql/package.lock"
            lock.write_text(lock.read_text().replace('deps: ["graphql"]', 'deps: []'))
            result = subprocess.run(["sh", "tests/graphql.sh", "fetch"], cwd=dest, env=env,
                                    capture_output=True, text=True, timeout=15)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("unreviewed input tests/graphql/package.lock", result.stderr)


if __name__ == "__main__":
    unittest.main()
