"""Install or verify the exact project-local Blood distribution."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import shutil
import subprocess
import tempfile

from measure import command, require

VERSION = "0.0.26"
VINTAGE = "33f2e756688864bcbc952064089fa84073a1b6ed2eb1b9409b9452d736046e06"
PINS = {
    ("Linux", "x86_64"): dict(
        target="linux-x86_64",
        archive="48d8559540831112ae35d5699db990eec5176566eee8e3ac29505fd34e62c1e6",
        executable="f6f1c44da629d35f7fc79dfb3fe16bbc4ed8aaeaba0877659229b579e2413f40",
        sysroot="20cb6ff2bc0701e208424acc598615955917a9f5d0e2bec102db88945e90a587",
        contents="9e4c601a52a8c3f67edfba96b2f9cf4fee33a288a2c26c6d98ff6eccc76eb7f9",
        compiler="9278c48edc81db9220234b180c73261177c5ff21a9477821be065aedc5ef90c5"),
    ("Darwin", "arm64"): dict(
        target="macos-arm64",
        archive="d057a989731a975d68da322a5cee546b72dff5a0553ae9a7df0bf3cdbe2bf028",
        executable="24396022cdd65d8bbf61c8f4d4e3e091847107a4add767a15f679929cf5aef7b",
        sysroot="c30f7b6f7afea9e9391b97c34fe57943b6229eb311d0a2fc84a59b415f92c873",
        contents="a12effb0cc5cb5b29238a768ea8bbdf621aed181842db4ae1d4d1297ba484868",
        compiler="26b182748a5841e77e28639e3947219ba9b5a68178938a35604a5d1b1edd85dd"),
}
ROOT = Path(__file__).resolve().parents[1]


def host_pin():
    host = platform.system(), platform.machine()
    require(host in PINS, f"no pinned Blood build for {host}")
    clang = command("clang", "--version").splitlines()[0]
    version = re.search(r"clang version (\d+)", clang)
    require(version and int(version[1]) >= 16, f"need Clang 16+, got {clang}")
    return PINS[host]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_files(root, pin):
    binary = root / "blood"
    store = root / "std-store/sysroot.k2"
    require(os.access(binary, os.X_OK) and digest(binary) == pin["executable"], "wrong blood binary")
    require(store.is_file() and digest(store) == pin["sysroot"], "wrong or missing standard store")
    # Hash every file in the release, including backing data, migrations and runtime.
    contents = hashlib.sha256()
    for path in sorted(root.rglob("*")):
        require(not path.is_symlink(), f"redirected toolchain file {path}")
        if path.is_file():
            contents.update(path.relative_to(root).as_posix().encode() + b"\0" +
                            bytes.fromhex(digest(path)))
    require(contents.hexdigest() == pin["contents"], "incomplete or changed Blood distribution")


def private_path(path):
    require(path.is_absolute() and not path.resolve().is_relative_to(ROOT),
            f"use a private absolute path outside the checkout: {path}")
    return path.resolve()


def install(session):
    pin = host_pin()
    session = private_path(session)
    filename = f"blood-{VERSION}-{pin['target']}.tar.gz"
    archive = session / filename
    if not archive.exists():
        url = f"https://github.com/anomalyco/blood/releases/download/v{VERSION}/{filename}"
        subprocess.run(["curl", "-fsSL", "--retry", "3", url, "-o", archive], check=True)
    require(digest(archive) == pin["archive"], "wrong Blood archive digest")
    dest = session / "toolchain"
    dest.mkdir(mode=0o700)
    subprocess.run(["tar", "-xzf", archive, "-C", dest], check=True)
    verify_files(dest, pin)
    print(filename, pin["archive"], "verified")


def identity():
    pin = host_pin()
    root = private_path(Path(os.environ.get("BLOOD_STD_STORE", "")).parent)
    cache = private_path(Path(os.environ.get("BLOOD_CACHE_DIR", "")))
    require(not cache.is_relative_to(root), "cache inside toolchain")
    expected = dict(BLOOD_TOOLCHAIN="local", BLOOD_TOOLCHAIN_AUTO="0", BLOOD_NO_VERDICT_CACHE="1",
                    BLOOD_STD_STORE=str(root / "std-store"))
    require(all(os.environ.get(k) == v for k, v in expected.items()), "wrong Blood selection or cache policy")
    extra = {k for k in os.environ if k.startswith("BLOOD_")} - expected.keys() - {"BLOOD_CACHE_DIR", "BLOOD_OFFLINE"}
    require(not extra, f"unexpected Blood overrides {sorted(extra)}")
    require(shutil.which("blood") == str(root / "blood"), "redirected blood executable")
    verify_files(root, pin)
    plain = command("blood", "-V")
    details = json.loads(command("blood", "version", "--json"))
    compiler = pin["compiler"]
    expected_plain = f"blood {VERSION} (#{compiler[:8]}, store vintage #{VINTAGE[:8]})"
    expected_details = dict(ok=True, version=VERSION, compiler=compiler, store_vintage=VINTAGE)
    require(plain == expected_plain and details == expected_details,
            f"unexpected Blood identity {plain} {details}")
    return dict(**pin, plain=plain, details=details)


def smoke():
    print(json.dumps(identity(), sort_keys=True), flush=True)
    with tempfile.TemporaryDirectory() as work:
        root = Path(work)
        (root / "package.blood").write_text('Package { name: "smoke" }\n')
        (root / "smoke_tests.blood").write_text(
            'namespace smoke\ntest "native store" { assert std.bytes.Bytes.new().len() == 0 }\n')
        result = subprocess.check_output(["blood", "test", "--no-color", "-k", "native store"],
                                         cwd=root, env=dict(os.environ, BLOOD_OFFLINE="1"), text=True)
        require("picked=1 executed=1 passed=1 failed=0 skipped=0 refused=0" in result,
                "native standard library test failed")
        print(result.strip())


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["install", "verify", "check"])
    parser.add_argument("session", nargs="?", type=Path)
    args = parser.parse_args()
    if args.action == "install":
        if not args.session:
            parser.error("install needs an empty private session directory")
        install(args.session)
    elif args.action == "verify":
        smoke()
    else:
        identity()
