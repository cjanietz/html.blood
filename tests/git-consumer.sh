#!/bin/sh
# No arguments tests local HEAD. Public modes always use the reviewed origin.
set -eu
cd "$(dirname "$0")/.."
python3 -B tests/toolchain.py check
root=$PWD
mode=${1:-local}
revision=${2:-$(git rev-parse HEAD)}
url="https://github.com/cjanietz/html.blood.git"
case "$mode" in
    local) url="file://$root"; selector="--rev=$revision" ;;
    main) selector="--branch=main" ;;
    sha) selector="--rev=$revision" ;;
    tag) selector="--tag=v2.1.0" ;;
    *) exit 2 ;;
esac
if test "$mode" != local; then
    test "$#" = 2
    export GIT_TERMINAL_PROMPT=0 GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null
    unset GITHUB_TOKEN GH_TOKEN GIT_ASKPASS
    case "$mode" in
        main) ref=refs/heads/main ;;
        tag) ref='refs/tags/v2.1.0^{}' ;;
        sha) ref= ;;
    esac
    if test -n "$ref"; then
        test "$(git ls-remote --exit-code "$url" "$ref" | cut -f1)" = "$revision"
    fi
fi
test "$revision" = "$(git rev-parse HEAD)"
work=$(mktemp -d)
cache=$(mktemp -d)
trap 'rm -rf "$work" "$cache"' EXIT
export BLOOD_CACHE_DIR="$cache"
cp examples/basic.blood.example "$work/version_tests.blood"
cp examples/limits.blood.example "$work/limits_tests.blood"
cp examples/homepage.blood.example "$work/homepage_tests.blood"
cd "$work"
echo 'Package { name: "client" }' > package.blood
blood pkg add "$url" --name=html_dsl "$selector"
blood pkg lock
python3 -B "$root/tests/git_lock.py" "$url" "$revision" "$mode"
blood pkg fetch
cp package.lock before.lock
export BLOOD_OFFLINE=1
BLOOD_GIT=/usr/bin/false blood pkg lock --offline
cmp before.lock package.lock
cat before.lock
blood --frozen check
check_client() {
    blood --frozen test -k 'consumer version' >version || { cat version; exit 1; }
    python3 -B "$root/tests/receipts.py" version 1
    echo "Git version verified"
    blood --frozen test -k limit >results || { cat results; exit 1; }
    cat results
    blood --frozen test -k "dsl example homepage" >page || { cat page; exit 1; }
    python3 -B "$root/tests/receipts.py" page 1
    cmp before.lock package.lock
    echo "Git homepage verified"
    python3 -B "$root/tests/receipts.py" results 3
}
check_client
cmp before.lock package.lock
BLOOD_GIT=/usr/bin/false blood pkg lock --offline
check_client
cmp before.lock package.lock
echo "Installed $revision twice with identical lock"
