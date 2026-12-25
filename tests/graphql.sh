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
cache=$root/.blood/graphql
lock=$root/tests/graphql/package.lock
cp "$lock" package.lock
case "${1:-test}" in
    fetch)
        blood pkg fetch
        cmp "$lock" package.lock
        mkdir -p "$cache"
        cp -Rf .blood/pkgs "$cache/"
        exit ;;
    test) ;;
    *) exit 2 ;;
esac
mkdir .blood
cp -R "$cache/pkgs" .blood/ || { echo 'Run sh tests/graphql.sh fetch' >&2; exit 1; }
blood pkg lock --offline
cmp "$lock" package.lock
test "$(grep -c 'name:' package.lock)" = 2
blood check
blood --frozen test -k 'directory ' >log || { cat log; exit 1; }
cat log
grep -Eq ' picked=3 .*passed=3 failed=0 skipped=0 refused=0' log
echo 'GraphQL directory passed'
