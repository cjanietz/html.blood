#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
root=$PWD
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
mkdir "$work/html_dsl" "$work/client"
cp ./*.blood "$work/html_dsl/"
cp tests/graphql/package.blood.example "$work/client/package.blood"
cp examples/graphql.blood.example "$work/client/directory_tests.blood"
cd "$work"
echo 'Workspace { members: ["html_dsl", "client"] }' >workspace.blood
case "${1:-test}" in
    fetch) python3 -B "$root/tests/packages.py" graphql fetch; exit ;;
    test) ;;
    *) exit 2 ;;
esac
lock=$root/tests/graphql/package.lock
BLOOD_CACHE_DIR=$(python3 -B "$root/tests/packages.py" graphql check)
export BLOOD_CACHE_DIR BLOOD_OFFLINE=1
cp "$lock" package.lock
BLOOD_GIT=/usr/bin/false blood pkg lock --offline
cmp "$lock" package.lock
test "$(grep -c 'name:' package.lock)" = 2
blood check
blood --frozen test -k 'directory ' >log || { cat log; exit 1; }
cat log
python3 -B "$root/tests/receipts.py" log 3
cmp "$lock" package.lock
echo 'GraphQL directory passed'
