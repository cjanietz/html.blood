"""Read the audited dependency-free M10 renderer as data, never a checkout."""
import hashlib
from pathlib import Path
import subprocess

BASE = "b0f3af976e9d0eecc13873c19882055f101d2430"
TREE = "01bc97c12801aa3f2c12a04dbdd4a3d4e3a77ebd"
SELECTION = "b905c9a9a06aa7d7b867b2723acf039aab9b9194bb7f504bf9381a38a55ea00f"
MANIFEST = b'Package {\n    name: "html_dsl"\n    version: "0.1.0"\n}\n'
COMPONENT = "examples/components/iteration.blood.example"


def select(tree, listing):
    if tree != TREE:
        raise ValueError("unexpected M10 tree")
    rows = [line for line in listing.splitlines()
            if (b"/" not in line and line.endswith(b".blood")) or line.endswith(b"\t" + COMPONENT.encode())]
    # The digest binds all 42 names, object IDs, modes and types in Git order.
    if hashlib.sha256(b"\n".join(rows)).hexdigest() != SELECTION:
        raise ValueError("unexpected M10 source selection")
    return [line.split(b"\t", 1)[1].decode() for line in rows]


def materialize(work):
    def git(*args):
        return subprocess.check_output(["git", "--no-replace-objects", *args])

    names = select(git("rev-parse", BASE + "^{tree}").decode().strip(), git("ls-tree", "-r", BASE))
    if git("show", BASE + ":package.blood") != MANIFEST:
        raise ValueError("unexpected M10 manifest")
    # Each input is an ordinary blob. No Git client, lock, script or subproject
    # from the earlier tree is extracted. Only the current harness is executed.
    root = Path(work)
    if any(root.iterdir()):
        raise ValueError("expected an empty reference workspace")
    for name in names:
        data = git("show", f"{BASE}:{name}")
        if name == COMPONENT:
            if data != Path(name).read_bytes():
                raise ValueError("changed component workload")
            continue
        (root / name).write_bytes(data)
