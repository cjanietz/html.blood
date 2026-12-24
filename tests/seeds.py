"""Run contiguous, reproducible seed shards in both compiler modes."""
import argparse
import hashlib
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def shards(start, count, size):
    end = start + count
    for first in range(start, end, size):
        yield first, min(size, end - first)


def batches(start, count):
    # A native test process per seed is expensive. Use blocks only for
    # whole, aligned groups. Leading and trailing seeds keep their IDs.
    head = min(count, -start % 100)
    if head:
        yield "seeded ", start, head
        count -= head
        start += head
    blocks, tail = divmod(count, 100)
    if blocks:
        yield "batch ", start // 100, blocks
    if tail:
        yield "seeded ", start + blocks * 100, tail


def run(label, start, count, mode):
    cmd = ["blood", "test", "-k", label, mode, "--seeds", f"{start}:{count}"]
    print(" ".join(cmd), flush=True)
    result = subprocess.run(cmd, cwd=ROOT, text=True, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, timeout=300)
    print(result.stdout, flush=True)
    if (result.returncode or len(re.findall(rf"^  pass cases={count}$", result.stdout, re.M)) != 2
            or "passed=2 failed=0 skipped=0 refused=0" not in result.stdout):
        match = re.search(r"fail cases=\d+ seed=(\d+)", result.stdout)
        if match:
            start, count = int(match[1]), 1
        if label == "batch ":
            start, count = start * 100, count * 100
            if match:
                run("seeded ", start, count, mode)
        sys.exit(f"Replay: python3 -B tests/seeds.py {count} --start {start}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("count", type=int, nargs="?", default=256)
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--shard", type=int, default=10000)
    args = parser.parse_args()
    if args.start < 0 or min(args.count, args.shard) <= 0 or args.start + args.count > 2**64:
        parser.error("Expected a nonempty unsigned seed range")
    revision = hashlib.sha256(b"".join((ROOT / "tests" / f).read_bytes() for f in
                                      ("property_tests.blood", "fuzz_tests.blood", "limits_tests.blood"))).hexdigest()
    print("Generator", revision, flush=True)
    subprocess.run(["blood", "-V"], check=True)
    for start, count in shards(args.start, args.count, args.shard):
        print(f"Seeds {start}:{count}", flush=True)
        for label, first, n in batches(start, count):
            for mode in ("--dev", "--release"):
                run(label, first, n, mode)
    print(f"Seeded runs passed: {args.count} per suite per mode")


if __name__ == "__main__":
    main()
