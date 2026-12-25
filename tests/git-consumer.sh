#!/bin/sh
# Install the checkout itself, without a remote or a sibling workspace.
set -eu
cd "$(dirname "$0")/.."
root=$PWD
revision=$(git rev-parse HEAD)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp examples/limits.blood.example "$work/limits_tests.blood"
cp examples/homepage.blood.example "$work/homepage_tests.blood"
cd "$work"
echo 'Package { name: "client" }' > package.blood
blood pkg add "file://$root" --name=html_dsl --rev="$revision"
blood pkg lock
test "$(grep -c 'name:' package.lock)" = 1
grep -Fq 'name: "html_dsl"' package.lock
grep -Fq "commit: \"$revision\"" package.lock
if grep -Eq 'caps:|deps: \["' package.lock; then exit 1; fi
blood check
cp package.lock before.lock
check_client() {
    blood --frozen test -k limit >results || { cat results; exit 1; }
    cat results
    blood --frozen test -k "dsl example homepage" >page || { cat page; exit 1; }
    grep -Eq " picked=1 .*passed=1 failed=0 skipped=0 refused=0" page
    echo "Git homepage verified"
    grep -Eq ' picked=3 .*passed=3 failed=0 skipped=0 refused=0' results
}
check_client
blood pkg lock --offline
check_client
cmp before.lock package.lock
echo "Installed $revision twice with identical lock"
