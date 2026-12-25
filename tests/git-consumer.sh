#!/bin/sh
# No arguments tests local HEAD. Public modes always use the reviewed origin.
set -eu
cd "$(dirname "$0")/.."
root=$PWD
mode=${1:-local}
revision=${2:-$(git rev-parse HEAD)}
url="https://github.com/cjanietz/html.blood.git"
case "$mode" in
    local) url="file://$root"; selector="--rev=$revision" ;;
    main) selector="--branch=main" ;;
    sha) selector="--rev=$revision" ;;
    tag) selector="--tag=v1.0.0" ;;
    *) exit 2 ;;
esac
if test "$mode" != local; then
    test "$#" = 2
    export GIT_TERMINAL_PROMPT=0 GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null
    unset GITHUB_TOKEN GH_TOKEN GIT_ASKPASS
fi
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp examples/basic.blood.example "$work/version_tests.blood"
cp examples/limits.blood.example "$work/limits_tests.blood"
cp examples/homepage.blood.example "$work/homepage_tests.blood"
cd "$work"
echo 'Package { name: "client" }' > package.blood
blood pkg add "$url" --name=html_dsl "$selector"
blood pkg lock
python3 -B "$root/tests/git_lock.py" "$url" "$revision" "$mode"
blood check
cp package.lock before.lock
check_client() {
    blood --frozen test -k 'consumer version' >version || { cat version; exit 1; }
    grep -Eq ' picked=1 .*passed=1 failed=0 skipped=0 refused=0' version
    echo "Git version verified"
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
