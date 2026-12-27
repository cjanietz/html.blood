#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
python3 -B tests/toolchain.py check
root=$PWD
workspace=$(mktemp -d)
trap 'rm -rf "$workspace"' EXIT
mkdir "$workspace/html_dsl" "$workspace/client"
cp ./*.blood "$workspace/html_dsl/"
cp examples/basic.blood.example "$workspace/client/basic_tests.blood"
cd "$workspace"
echo 'Workspace { members: ["html_dsl", "client"] }' > workspace.blood
echo 'Package { name: "client", deps: [Dep { name: "html_dsl", caps: [] }] }' > client/package.blood

# A filter that matches no tests must fail this check.
blood test -k 'consumer version' > results || { cat results; exit 1; }
python3 -B "$root/tests/receipts.py" results 1 || { cat results; exit 1; }
cat results
