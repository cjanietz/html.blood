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

VERSION = "0.0.25"
VINTAGE = "e480e909ff3ee1f9b5d59b2ac315f2281f30f8afe0da5bac00010e0267188aee"
PLAIN = f"blood {VERSION} (store vintage #{VINTAGE[:8]})"
PINS = {
    ("Linux", "x86_64"): dict(
        target="linux-x86_64",
        archive="0c5e90877eda2a174500dbe02f37b35b0c5e771a7e60919b3eb42cb517fd7e84",
        executable="1b4f8035447afe307ce1c48239579948ddab8b0014e09f44661e7eafd63192de",
        sysroot="5e55cc267da52fbc17e7158882d713a93feb3ca865fb4b65ffd3a9dddb9ae86a",
        contents="d4d79e1b4203a206f3c4de8d3c2eb2b71a0283123dabed8744eb8258308f0f3c"),
    ("Darwin", "arm64"): dict(
        target="macos-arm64",
        archive="d480f13c805a11a829297fd5dcc9cb0cef71fbcbbacae87725dd3edaabdbe566",
        executable="50913458f1b8177e8a094bb49efec55f5c7d13c6fedd06feef828207a2eba1c6",
        sysroot="ec7992c5dc738493bd6a5e23d82da63645cf621a8634bfd6c4d57615edd0e84c",
        contents="3ca90fc4e13a534fe822a43000d85fa38847732ee1185953b6e39874ca4bfd9c"),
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
    require(plain == PLAIN and details == dict(ok=True, version=VERSION, compiler="", store_vintage=VINTAGE),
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
