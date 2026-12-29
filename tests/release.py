"""Check candidate evidence and explicit maintainer observations. Never publish."""
import argparse
import json
import sys

import distribution
import readiness
from measure import require
from readiness import OUT, digest
sys.path.insert(0, "tools")
from doc_checks import DESTINATIONS

RELEASE = OUT / "release"
STAGES = ("local", "remote", "released")
CHECKS = {
    "remote": {"anonymous-clone", "main-install", "sha-install", "http", "htmx",
               "private-reporting", "repository-links", "performance-review"},
    "released": {"tag-checkout", "sha-install", "http", "htmx", "release-page",
                 "private-reporting", "zip", "tar"},
}
JOBS = {"core", "http", "browser", "graphql", "tailwind"}


def hosted(runs, sha):
    require(len(runs) == 2 and {r["event"] for r in runs} == {"push", "workflow_dispatch"},
            "expected main and manual runs")
    for run in runs:
        require(run["sha"] == sha and run["branch"] == "main" and run["conclusion"] == "success",
                f"wrong or unsuccessful run {run['id']}")
        require(run["seeds"] == readiness.TIERS[run["event"]], "wrong seed tier")
        require(run["jobs"] == dict.fromkeys(JOBS, "success"), "missing or failed job")
        require(set(run["artifacts"]) == {"evidence-" + k for k in JOBS}, "missing artifacts")
        require(run["id"] and run["remote_install"] is True, "missing installation run")


def tag_action(sha, main, tag, published):
    require(main == sha, "main changed")
    if tag is None:
        require(not published, "release without tag")
        return "tag"
    require(tag == {"type": "tag", "commit": sha}, "conflicting tag")
    return "verify" if published else "publish"


def observations(stage, record, identity, directory):
    sha = identity["revision"]
    require(record["identity"] == identity and record["repository"] == "cjanietz/html.blood",
            "wrong repository or candidate")
    require(record["private_reporting"] is True, "unverified reporting")
    require(record["destinations"] == DESTINATIONS[stage], "wrong destinations")
    require(record["reviewer"].strip(), "missing reviewer")
    evidence = record["checks"]
    require(set(evidence) == CHECKS[stage], f"{stage} incomplete checks")
    for name, result in evidence.items():
        path = directory / (stage + "-" + name + ".log")
        require(result["status"] == "passed" and path.stat().st_size and
                result["sha256"] == digest(path), f"{stage} {name} failed or changed")
    if stage == "remote":
        hosted(record["runs"], sha)
        require(record["main"] == sha, "unexpected main")
    else:
        require(record["tag_name"] == "v2.0.1" and record["stable"] is True and
                tag_action(sha, record["main_at_tag"], record["tag"], True) == "verify",
                "release mismatch")


def decision(stage):
    RELEASE.mkdir(parents=True, exist_ok=True)
    readiness.check()
    summary = json.loads((OUT / "summary.json").read_text())
    identity = readiness.identity()
    require(identity == summary["identity"], "changed candidate")
    distribution.audit(identity["revision"])
    for current in STAGES[:STAGES.index(stage)+1]:
        files = {"summary.json": digest(OUT / "summary.json")}
        if current != "local":
            path = RELEASE / (current + "-review.json")
            observations(current, json.loads(path.read_text()), identity, RELEASE)
            files[path.name] = digest(path)
        result = dict(stage=current, identity=identity, evidence=files,
                      limitations=summary["review"]["limitations"],
                      pending=STAGES[STAGES.index(current)+1:])
        (RELEASE / (current + ".json")).write_text(json.dumps(result, indent=2) + "\n")
        print("Verified", current, identity["revision"], "pending", result["pending"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=STAGES)
    args = parser.parse_args()
    try:
        decision(args.stage)
    except Exception as error:
        print("Blocked", args.stage, error, file=sys.stderr)
        raise
