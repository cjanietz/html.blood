"""Audit reachable Git objects and compare downloaded source archives without extraction."""
from hashlib import sha256
from pathlib import Path
import re
import stat
import subprocess
import sys
import tarfile
import zipfile

from measure import BASE, require
from readiness import M12

NOTICES = {
    "LICENSE": "f670f548ddeb27c95b3d97c4cabd12096e88de59906cb41aa0516324bc568c67",
    "NOTICE": "6e00120af2b87b1aa255a9bd105cdf793ed50ebf3c42f703126a6097e834e6b1",
}
PRIVATE = re.compile(r"(^|/)(\.?openspec|\.blood|\.tools|build|dist|coverage|\.agents|\.codex|\.claude|\.github/prompts/opsx-[^/]*)(/|$)")
SENSITIVE = re.compile(rb"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----|gh[pousr]_[\w]{32,}|github_pat_\w{50,}|AKIA[A-Z0-9]{16}|https?://[^/\s:]+:[^/\s]+@|/(?:Users|Volumes|home)/[\w.-]+/|(?i:(?:password|api_key|secret|token)\s*=\s*['\"][\w/+.-]{16,})")


def git(*args):
    return subprocess.check_output(["git", *args])


def notices(files):
    for name, digest in NOTICES.items():
        require(name in files and sha256(files[name]).hexdigest() == digest, f"review {name}")


def history(rev):
    seen = set()
    commits = git("rev-list", rev).decode().splitlines()
    with subprocess.Popen(["git", "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE) as cat:
        for commit in commits:
            require(not SENSITIVE.search(git("show", "-s", "--format=%B", commit)), commit)
            for entry in git("ls-tree", "-rz", commit).split(b"\0")[:-1]:
                meta, raw = entry.split(b"\t", 1)
                mode, kind, oid = meta.split()
                path = raw.decode()
                where = f"{commit} {path}"
                require(mode in (b"100644", b"100755") and kind == b"blob", "mode " + where)
                require(not PRIVATE.search(path) and not re.search(r"(^|/)\.env(?!\.example$)(\.|$)", path),
                        "local artifact " + where)
                if (oid, path) in seen:
                    continue
                seen.add((oid, path))
                cat.stdin.write(oid + b"\n")
                cat.stdin.flush()
                size = int(cat.stdout.readline().split()[2])
                require(size < 2**20, "review large object " + where)
                data = cat.stdout.read(size + 1)
                require(b"\0" not in data and not SENSITIVE.search(data), "review content " + where)
                if Path(path).name.startswith(("package.", "workspace.")):
                    require(not re.search(rb"file://|\.\./|\.Path\s*\{", data), "dependency override " + where)
        cat.stdin.close()
    require(cat.returncode == 0, "git cat-file failed")
    print("Reviewed", len(commits), "commits and", len(seen), "path/object pairs")


def export(rev):
    records = git("ls-tree", "-rz", rev).split(b"\0")[:-1]
    result = {}
    for entry in records:
        meta, raw = entry.split(b"\t", 1)
        mode, kind, oid = meta.split()
        require(kind == b"blob" and mode in (b"100644", b"100755"), raw)
        result[raw.decode()] = (mode == b"100755", oid.decode())
    return result


def compare_archive(path, expected):
    remaining = expected.copy()
    prefix = None

    def check(name, directory, executable, data):
        nonlocal prefix
        parts = name.rstrip("/").split("/")
        require(not set(parts) & {"", ".", ".."} and "\\" not in name, "unsafe path " + name)
        prefix = prefix or parts[0]
        require(parts[0] == prefix, "multiple archive roots")
        rel = "/".join(parts[1:])
        if directory:
            require(not rel or any(p.startswith(rel + "/") for p in expected), "extra directory " + rel)
            return
        require(rel in remaining, "extra or duplicate " + rel)
        oid = subprocess.check_output(["git", "hash-object", "--stdin"], input=data).decode().strip()
        require((executable, oid) == remaining.pop(rel), "content or mode changed " + rel)

    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as archive:
            for item in archive.infolist():
                mode = item.external_attr >> 16
                require(stat.S_IFMT(mode) in (0, stat.S_IFREG, stat.S_IFDIR) and item.file_size < 2**20, item.filename)
                check(item.filename, item.is_dir(), bool(mode & 0o111), archive.read(item))
    else:
        with tarfile.open(path) as archive:
            for item in archive:
                require((item.isdir() or item.isfile()) and item.size < 2**20, item.name)
                check(item.name, item.isdir(), bool(item.mode & 0o111),
                      None if item.isdir() else archive.extractfile(item).read())
    require(not remaining, "missing " + ", ".join(sorted(remaining)))


def audit(rev):
    for base in (BASE, M12):
        git("merge-base", "--is-ancestor", base, rev)
    history(rev)
    notices({name: git("show", f"{rev}:{name}") for name in NOTICES})
    required = {"tests/http/package.lock", "tests/experiments/package.lock", "tests/graphql/package.lock",
                "tools/adapter-api.json", "tools/adapter-api-v2.json", "tools/stable-api.json",
                "tests/verify.sh", ".github/workflows/ci.yml", "svg_elements.blood"}
    require(required <= export(rev).keys(), "missing public inputs")


if __name__ == "__main__":
    action, revision, *archives = sys.argv[1:]
    require(action == "audit" and not archives or action == "archives" and len(archives) == 2, "audit REV or archives REV ZIP TAR")
    audit(revision)
    for archive in archives:
        compare_archive(archive, export(revision))
        print("Verified", archive)
