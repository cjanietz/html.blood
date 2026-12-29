"""Release controls in disposable inputs. No repository write access required."""
import copy
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, "tools")
import stable


class Contract(unittest.TestCase):
    def test_git_lock(self):
        from git_lock import check
        url = "https://github.com/cjanietz/html.blood.git"
        rev = "a" * 40
        text = f"""Lock {{ deps: [ LockedDep {{
        name: "html_dsl"
        url: "{url}"
        version: "2.1.0"
        commit: "{rev}"
        hash: "blake3:{'a' * 64}"
        }} ] }}"""
        check(text, url, rev, "sha")
        for changed in (text.replace(url, "file://local"), text.replace(rev, "b" * 40),
                        text.replace("]", "LockedDep {{}} ]"), text.replace("hash:", "caps: [.Fs]")):
            with self.assertRaises(ValueError):
                check(changed, url, rev, "sha")

    def test_api(self):
        original = json.loads(stable.BASELINE.read_text())
        self.assertEqual(len(stable.compare(original, original)) + len(original), 1782)
        current = stable.approved()
        self.assertEqual([k for k in current if current[k] != original[k]], ["html_dsl_http.into_safe_html"])
        with self.assertRaisesRegex(ValueError, "into_safe_html"):
            stable.compare(original)
        self.assertEqual(len(stable.compare(current)) + len(current), 1782)
        original = current
        for key, change in [
            ("html_dsl_http.into_safe_html", lambda row: row.__setitem__(1, row[1].replace("html.Html", "str"))),
            ("html_dsl.Html.take", lambda row: row.__setitem__(1, row[1].replace("move ", ""))),
            ("html_dsl.RenderError", lambda row: row[2].__setitem__(0, "Different")),
            ("html_dsl.Builder", lambda row: row.__setitem__(0, "unclassified")),
            ("html_dsl.RenderLimits", lambda row: row[2].__setitem__(0, row[2][0] + " = 7")),
        ]:
            changed = copy.deepcopy(original)
            change(changed[key])
            with self.assertRaisesRegex(ValueError, key):
                stable.compare(changed)
        changed = copy.deepcopy(original)
        key = "html_dsl.LimitedBuilder.new"
        changed[key][1] = changed[key][1].replace("= 0", "= 1")
        with self.assertRaisesRegex(ValueError, key):
            stable.compare(changed)
        del original["html_dsl.version"]
        with self.assertRaisesRegex(ValueError, "html_dsl.version"):
            stable.compare(original)

    def test_reference_selection(self):
        import reference_core as ref
        import subprocess
        listing = subprocess.check_output(["git", "ls-tree", "-r", ref.BASE])
        names = ref.select(ref.TREE, listing)
        self.assertEqual(len(names), 42)
        self.assertTrue(all("/" not in name or name == ref.COMPONENT for name in names))
        for tree, data in [("0" * 40, listing), (ref.TREE, listing.replace(b"package.blood", b"package.lock")),
                           (ref.TREE, listing.replace(b"100644 blob", b"120000 blob")),
                           (ref.TREE, listing + b"100644 blob injected\textra.blood\n")]:
            with self.assertRaises(ValueError):
                ref.select(tree, data)

    def test_release_inputs(self):
        import readiness
        readiness.release_inputs()
        for name, old, new in [
            ("http/package.blood", b"caps: []", b"caps: [.Fs]"),
            ("lib.blood", b'"2.1.0"', b'"2.1.0" + "rc"'),
            ("package.blood", b"2.1.0", b"0.1.0"),
            ("tests/http/package.lock", b"0.1.0", b"0.1.1"),
            ("tests/graphql/package.lock", b"0.1.1", b"0.1.2"),
            ("tests/graphql/package.lock", b"30fbbfd4", b"30fbbfd5"),
            ("tests/graphql/package.lock", b'deps: ["graphql"]', b'deps: []'),
            ("tests/graphql/package.blood.example", b"74f0b71f", b"74f0b71e"),
            ("tests/http/package.lock", b"v0.0.26", b"v0.0.25"),
            ("tests/http/package.lock", b'deps: ["html", "schedule", "tls", "tls.io"]',
             b'deps: ["html", "schedule", "tls"]'),
            ("tests/experiments/package.lock", b"blake3:164", b"blake3:165"),
            ("tests/http/workspace.blood.example", b".Clock", b".Clock, .Net"),
            ("tests/experiments/granted.blood.example", b"caps: []", b"caps: [.Fs]"),
            ("tests/http/package.blood.example", b"deps: [", b'deps: [Dep { name: "extra" }'),
        ]:
            with self.assertRaisesRegex(ValueError, name):
                readiness.release_inputs(lambda p: p.read_bytes().replace(old, new)
                                         if str(p) == name else p.read_bytes())

    def test_versions(self):
        from tempfile import TemporaryDirectory
        import doc_checks
        with TemporaryDirectory() as work:
            root = Path(work)
            for name in ("package.blood", "http/package.blood", "lib.blood",
                         "docs/compatibility.md", "README.md", "CHANGELOG.md",
                         "tailwind/package.blood", "tailwind/lib.blood",
                         "tailwind_build/package.blood", "tailwind_build/lib.blood",
                         "tailwind_http/package.blood", "tailwind_http/lib.blood"):
                dest = root / name
                dest.parent.mkdir(exist_ok=True)
                dest.write_text(Path(name).read_text())
            doc_checks.versions(root)
            for name in ("lib.blood", "http/package.blood", "tailwind_http/package.blood"):
                p = root / name
                original = p.read_text()
                p.write_text(original.replace("2.1.0", "0.1.0"))
                with self.assertRaisesRegex(ValueError, name):
                    doc_checks.versions(root)
                p.write_text(original)


class Distribution(unittest.TestCase):
    def test_notices(self):
        import distribution as d
        files = {name: Path(name).read_bytes() for name in d.NOTICES}
        d.notices(files)
        del files["NOTICE"]
        with self.assertRaisesRegex(ValueError, "NOTICE"):
            d.notices(files)

    def test_deleted_material(self):
        import distribution as d
        from tempfile import TemporaryDirectory
        import os
        for path, content in [("openspec/test", "local"), ("other", "ghp_" + "Z" * 36)]:
            with TemporaryDirectory() as work:
                old = Path.cwd()
                try:
                    os.chdir(work)
                    d.git("init", "-q")
                    Path(path).parent.mkdir(exist_ok=True)
                    Path(path).write_text(content)
                    d.git("add", "-f", path)
                    for step in ("initial", "delete"):
                        if step == "delete":
                            d.git("rm", path)
                        d.git("-c", "user.name=Fixture", "-c", "user.email=test@example.org",
                              "-c", "commit.gpgsign=false", "commit", "-qm", step)
                    with self.assertRaisesRegex(ValueError, path) as err:
                        d.history("HEAD")
                    self.assertNotIn(content + "\n", str(err.exception))
                    if path == "other":
                        self.assertNotIn(content, str(err.exception))
                finally:
                    os.chdir(old)

    def test_archives(self):
        import distribution as d
        import tempfile
        import zipfile
        import subprocess
        with tempfile.TemporaryDirectory() as work:
            for name in ("LICENSE", "../LICENSE", "build/cache", "changed", "missing"):
                path = Path(work) / "dist.zip"
                data = Path("LICENSE").read_bytes()
                oid = subprocess.check_output(["git", "hash-object", "--stdin"], input=data).decode().strip()
                expected = {"LICENSE": (False, oid)}
                with zipfile.ZipFile(path, "w") as archive:
                    archive.writestr("source/", "")
                    if name != "missing":
                        if name == "changed":
                            archive.writestr("source/LICENSE", data + b"x")
                        else:
                            archive.writestr("source/" + name, data)
                if name == "LICENSE":
                    d.compare_archive(path, expected)
                else:
                    with self.assertRaises(ValueError):
                        d.compare_archive(path, expected)


class Decisions(unittest.TestCase):
    def test_interrupted_tag(self):
        import release
        import tempfile
        import subprocess
        with tempfile.TemporaryDirectory() as work:
            def git(*args):
                return subprocess.check_output(["git", "-C", work, "-c", "user.name=Fixture",
                    "-c", "user.email=test@example.org", "-c", "commit.gpgsign=false",
                    "-c", "tag.gpgsign=false", *args], text=True).strip()
            git("init", "-q", "-b", "main")
            git("commit", "-qm", "test", "--allow-empty")
            sha = git("rev-parse", "HEAD")
            self.assertEqual(release.tag_action(sha, sha, None, False), "tag")
            git("tag", "-a", "v2.1.0", "-m", "stable")
            original = git("rev-parse", "v2.1.0")
            tag = dict(type=git("cat-file", "-t", "v2.1.0"), commit=git("rev-parse", "v2.1.0^{}"))
            self.assertEqual(release.tag_action(sha, sha, tag, False), "publish")
            self.assertEqual(release.tag_action(sha, sha, tag, True), "verify")
            git("commit", "-qm", "change", "--allow-empty")
            other = git("rev-parse", "main")
            for candidate, main, ref in [(other, other, tag), (sha, other, tag),
                                         (sha, sha, dict(tag, type="commit"))]:
                with self.assertRaises(ValueError):
                    release.tag_action(candidate, main, ref, False)
            self.assertEqual(git("rev-parse", "v2.1.0"), original)

    def test_destinations(self):
        from doc_checks import local_urls, DESTINATIONS
        staged = sum(DESTINATIONS.values(), [])
        other = staged[0] + "/unrelated"
        self.assertEqual(local_urls(staged + [other]), [other])
        with self.assertRaises(ValueError):
            local_urls(staged[:-1])

    def test_review(self):
        import release
        import tempfile
        from unittest.mock import patch
        import readiness
        ident = dict(revision="sha")
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            checks = {}
            for key in release.CHECKS["remote"]:
                p = root / ("remote-" + key + ".log")
                p.write_text("test " + key)
                checks[key] = dict(status="passed", sha256=release.digest(p))
            runs = [dict(id=i, event=e, sha="sha", branch="main", conclusion="success",
                         seeds=readiness.TIERS[e], jobs=dict.fromkeys(release.JOBS, "success"),
                         artifacts=["evidence-" + k for k in release.JOBS], remote_install=True)
                    for i, e in enumerate(("push", "workflow_dispatch"), 1)]
            review = dict(identity=ident, repository="cjanietz/html.blood", private_reporting=True,
                          destinations=release.DESTINATIONS["remote"], reviewer="test",
                          main="sha", checks=checks, runs=runs)
            def verify(**changes):
                release.observations("remote", dict(review, **changes), ident, root)
            verify()
            for flag in (False, None):
                with self.assertRaisesRegex(ValueError, "reporting"):
                    verify(private_reporting=flag)
            for change in (dict(sha="other"), dict(jobs={}), dict(conclusion="cancelled"),
                           dict(artifacts=[]), dict(seeds=1), dict(remote_install=False)):
                with self.assertRaises(ValueError):
                    verify(runs=[dict(runs[0], **change), runs[1]])
            p.write_text("modified")
            with self.assertRaisesRegex(ValueError, "changed"):
                verify()
            with patch.object(readiness, "OUT", root):
                (root / "release").mkdir()
                for stage in release.STAGES:
                    (root / "release" / (stage + ".json")).touch()
                (root / "summary.json").touch()
                readiness.invalidate()
                self.assertFalse(list(root.rglob("*.json")))


if __name__ == "__main__":
    unittest.main()
