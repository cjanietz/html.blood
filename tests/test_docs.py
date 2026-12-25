"""Offline documentation controls using synthetic pages and disposable files."""

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from docs import audit, inventory, snapshot


class Links(unittest.TestCase):
    def test_links(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d).resolve()
            (root / "docs").mkdir()
            (root / "README.md").write_text(
                "[read](docs/a.md#one-1)\n~~~\n[x](missing)\n~~~"
            )
            page = root / "docs/a.md"
            page.write_text(
                '# One\n## One\n<a id="old"></a>\n[read](../README.md)\n[x](#old)'
            )
            pages = inventory(root)
            expected = snapshot(pages)
            self.assertEqual(audit(pages, expected, root), [])
            page.write_text(page.read_text().replace("README.md", "Readme.md"))
            with self.assertRaisesRegex(ValueError, "broken ../Readme.md"):
                audit(inventory(root), expected, root)
            for replacement in ["# One", "# Two", "# One\n## One\n[x](../Readme.md)"]:
                page.write_text(replacement)
                with self.assertRaisesRegex(ValueError, "lost|broken"):
                    audit(inventory(root), expected, root)
            page.unlink()
            with self.assertRaisesRegex(ValueError, "missing"):
                audit(inventory(root), expected, root)
            page.write_text("# One")
            (root / "README.md").write_text("")
            with self.assertRaisesRegex(ValueError, "unreachable"):
                audit(inventory(root), expected, root)


class Catalog(unittest.TestCase):
    def test_bad_inventory(self):
        from examples import catalog, check, unique

        with self.assertRaises(ValueError):
            unique([("bad", {}), ("bad", {})])
        for mutation in ("missing", "orphan", "selector", "assertions"):
            entries = catalog()
            item = entries["homepage"]
            if mutation == "missing":
                item["sources"].append("missing")
            if mutation == "orphan":
                del entries["homepage"]
            if mutation == "selector":
                item["selector"] = "other"
            if mutation == "assertions":
                item["assertions"]["dsl example homepage"] += 1
            with self.assertRaises(ValueError):
                check(entries)

    def test_failed_dispatch(self):
        from examples import main, execute, catalog
        from unittest.mock import patch
        import subprocess

        with patch("examples.catalog", return_value={}), patch("examples.check"):
            with self.assertRaisesRegex(ValueError, "empty"):
                main(["--all-offline"])
        with patch(
            "examples.subprocess.run",
            return_value=subprocess.CompletedProcess([], 1, "broken"),
        ):
            with self.assertRaisesRegex(ValueError, "broken"):
                execute(("homepage", catalog()["homepage"]))


if __name__ == "__main__":
    unittest.main()
