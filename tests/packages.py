"""Verify reviewed consumer inputs before acquisition and prove offline availability."""
import hashlib
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile

import toolchain

ROOT = Path(__file__).resolve().parents[1]
NATIVE = "7a975f60075f6e85c6a318945a9d097694dceb4dcc6ab8a146e19209a72eefb8"
# Review separately from fixture regeneration. A changed grant, revision, package
# hash, or extra dependency must stop here before the resolver can fetch it.
INPUTS = {
    "http": {
        "tests/http/package.lock": NATIVE,
        "tests/http/package.blood.example": "4cc3b06361f7edf77c55452784a66416cf63f6f23bb69c7cd75cbf692a2c206b",
        "tests/http/workspace.blood.example": "893bdbfad8ae6e4ef394d1448e0486c7a9c5c5143002e3283edd4b66a21cc681",
        "http/package.blood": "a59defc08b0b5727fd932be59123486814f22e968f0cf3e1659720a2184740c6",
    },
    "experiments": {
        "tests/experiments/package.lock": NATIVE,
        "tests/experiments/granted.blood.example": "0cd7ef78ea64391c89cbc9e4e806bf1ac05c0fec25dc966bd8f6c44e04e705bf",
    },
    "graphql": {
        "tests/graphql/package.lock": "f1699167f2f8d8e8ea1de7197fe3984903569d2d72b78183a1a11bab8ec60c25",
        "tests/graphql/package.blood.example": "2d78d1d2566637f5e23925d2bb29ea868f901f6671b52c164e5656a6ef589a38",
    },
}
PREP = {"http": "sh tests/http.sh fetch", "graphql": "sh tests/graphql.sh fetch",
        "experiments": "sh tests/experiments.sh http-granted"}


def review(graph, read=Path.read_bytes, *, manifests_only=False):
    inputs = dict(INPUTS[graph])
    if manifests_only:
        del inputs[f"tests/{graph}/package.lock"]
    if graph != "experiments":
        inputs["package.blood"] = "78cce9fca7bfebf2a70690cf1122294e2e08a3c1fad6940123625f4db841a864"
    for name, expected in inputs.items():
        if hashlib.sha256(read(ROOT / name)).hexdigest() != expected:
            raise ValueError(f"unreviewed input {name}")


def cache_dir(graph):
    base = Path(os.environ.get("BLOOD_CACHE_DIR", ""))
    if (not base.is_absolute() or base.resolve().is_relative_to(ROOT)
            or any(os.environ.get(k) for k in ("BLOOD_PKG_CACHE", "BLOOD_DB", "BLOOD_OBJ_CACHE"))):
        raise ValueError("use an absolute, private BLOOD_CACHE_DIR outside the checkout")
    key = INPUTS[graph][f"tests/{graph}/package.lock"]
    return base / "graphs" / f"{toolchain.VERSION}-{platform.system()}-{platform.machine()}-{graph}-{key}"


def prepare(graph, fetch=False, *, regenerate=False):
    """Check a disposable copy. Git must not rebuild a missing package or receipt."""
    if regenerate and (graph != "http" or fetch):
        raise ValueError("only the explicit HTTP lock command can regenerate a fixture")
    review(graph, manifests_only=regenerate)
    toolchain.identity()
    source = ROOT / "tests" / graph
    cache = cache_dir(graph)
    env = dict(os.environ, BLOOD_CACHE_DIR=str(cache))
    with tempfile.TemporaryDirectory() as work:
        root = Path(work) / "workspace"
        root.mkdir()
        lock = root / "package.lock"
        if not regenerate:
            shutil.copyfile(source / "package.lock", lock)
        if graph == "experiments":
            shutil.copyfile(source / "granted.blood.example", root / "package.blood")
        else:
            for folder in ("html_dsl", "client"):
                (root / folder).mkdir()
            shutil.copyfile(ROOT / "package.blood", root / "html_dsl/package.blood")
            shutil.copyfile(source / "package.blood.example", root / "client/package.blood")
            if graph == "http":
                (root / "html_dsl_http").mkdir()
                shutil.copyfile(ROOT / "http/package.blood", root / "html_dsl_http/package.blood")
                shutil.copyfile(source / "workspace.blood.example", root / "workspace.blood")
            else:
                (root / "workspace.blood").write_text('Workspace { members: ["html_dsl", "client"] }' + "\n")
        if regenerate:
            # Maintenance only. Never copy an unreviewed resolution over a fixture.
            env["BLOOD_CACHE_DIR"] = str(Path(work) / "cache")
            subprocess.run(["blood", "pkg", "lock"], cwd=root, env=env, check=True)
            if hashlib.sha256(lock.read_bytes()).hexdigest() != NATIVE:
                raise ValueError("unreviewed HTTP resolution")
        if fetch:
            subprocess.run(["blood", "pkg", "fetch"], cwd=root, env=env, stdout=sys.stderr, check=True)
            if lock.read_bytes() != (source / "package.lock").read_bytes():
                raise ValueError(f"{graph} fetch changed the lock")
        subprocess.run(["blood", "pkg", "lock", "--offline"], cwd=root, stdout=sys.stderr, check=True,
                       env=dict(env, BLOOD_GIT="/usr/bin/false", BLOOD_OFFLINE="1"))
        if regenerate:
            if hashlib.sha256(lock.read_bytes()).hexdigest() != NATIVE:
                raise ValueError("offline HTTP resolution changed")
            shutil.copyfile(lock, source / "package.lock")
        if lock.read_bytes() != (source / "package.lock").read_bytes():
            raise ValueError(f"{graph} offline lock changed")
    return cache


if __name__ == "__main__":
    graph, operation = sys.argv[1:]
    if graph not in INPUTS or operation not in ("check", "fetch", "review", "lock"):
        sys.exit("expected http, graphql or experiments and check, fetch, review or HTTP lock")
    try:
        if operation == "review":
            review(graph)
        elif operation == "lock":
            prepare(graph, regenerate=True)
        else:
            print(prepare(graph, operation == "fetch"))
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(f"{graph}: {error}. Run {PREP[graph]}")
