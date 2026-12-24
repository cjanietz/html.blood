#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
root=$PWD
work=$(mktemp -d "${TMPDIR:-/tmp}/html-client.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
cd "$work"
mkdir html_dsl client
cp "$root"/*.blood html_dsl/
echo 'Workspace { members: ["html_dsl","client"] }' > workspace.blood
echo 'Package { name: "client", deps: [Dep { name: "html_dsl", caps: [] }] }' > client/package.blood

cp "$root/tests/rendering/empty.blood.example" client/empty_tests.blood
cp "$root/examples/rendering.blood.example" client/rendering_tests.blood
cp "$root/examples/fragments.blood.example" client/fragments_tests.blood
cp "$root/examples/errors.blood.example" client/errors_tests.blood
blood test --no-color -k 'render client' >log 2>&1 || { cat log; exit 1; }
cat log
grep -Eq ' picked=5 .*passed=5 failed=0 skipped=0 refused=0' log

reject() {
    cp "$root/tests/rendering/$1.blood.example" client/probe_tests.blood
    if blood test --no-color -k "render client $1" >log 2>&1; then
        echo "Unexpected acceptance of $1" >&2
        exit 1
    fi
    grep -E " rejected $2[: ]" log | grep -Fq 'client/probe_tests.blood' || { cat log; exit 1; }
    echo "$1 rejected ($2)"
}
reject forge privacy_violation
reject spent use_after_move
reject taken use_after_move
reject unfinished privacy_violation
reject string type_mismatch
reject internal unbound_name
