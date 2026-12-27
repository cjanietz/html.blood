#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
python3 -B tests/toolchain.py check
trap 'if test -n "${work:-}"; then rm -rf "$work"; fi' EXIT
work=
# Begin installation procedure
root=$PWD
work=$(mktemp -d)
mkdir "$work/html_dsl" "$work/client"
cp ./*.blood "$work/html_dsl/"
cp examples/homepage.blood.example "$work/client/page_tests.blood"
echo 'Workspace { members: ["html_dsl", "client"] }' > "$work/workspace.blood"
echo 'Package { name: "client", deps: [Dep { name: "html_dsl", caps: [] }] }' > "$work/client/package.blood"
echo "$work"
(cd "$work" && blood test -k 'dsl example homepage')
# End installation procedure
echo "Local workspace verified"
