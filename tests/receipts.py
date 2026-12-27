"""Parse the execution receipts emitted by Blood 0.0.25 with verdict reuse off."""
from pathlib import Path
import re
import sys


def executions(log, *sizes):
    # Some shells can return success after a failed expansion in a script
    # with an EXIT trap. A preceding valid Blood summary cannot excuse it.
    if "unbound variable" in log or "parameter not set" in log:
        raise ValueError("shell error in execution log")
    expected = [f"ok listed=0 picked={n} executed={n} passed={n} failed=0 skipped=0 refused=0"
                for n in sizes]
    rows = [line for line in log.splitlines() if re.search(r"\b(?:listed|picked|executed|cached|passed|failed|skipped|refused)=", line)]
    if not expected or min(sizes) < 1 or rows != expected:
        raise ValueError(f"expected actual execution of {sizes}, received {rows}")


def benchmarks(log, picked, measured):
    executions(log, picked)
    totals = [line for line in log.splitlines() if line.startswith("bench:")]
    if totals != [f"bench: {measured} benchmarks (-O3)"]:
        raise ValueError(f"invalid benchmark totals {totals}")


if __name__ == "__main__":
    executions(Path(sys.argv[1]).read_text(), int(sys.argv[2]))
