#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
python3 -B tests/toolchain.py check
. tests/tailwind/workspace.sh
cat > client/package.blood <<'MANIFEST'
Package {
    name: "client"
    caps: []
    deps: [Dep { name: "html_dsl", caps: [] }, Dep { name: "tw", caps: [] }]
}
MANIFEST

check() {
    blood test --no-color -k "$1" > results || { cat results >&2; exit 1; }
    python3 -B "$root/tests/receipts.py" results "$2" || { cat results >&2; exit 1; }
    cat results
}

cp "$root/tests/tailwind/dsl.blood.example" client/dsl_tests.blood
cp "$root/tests/tailwind/html.blood.example" client/html_tests.blood
check "Tailwind" 17

for call in 'p(.S999)' 'bg(.Blu, ._600)' 'bg(.Blue, ._550)' 'rounded(.Huge)'; do
    cat > client/rejected_tests.blood <<EOF_REJECTED
namespace client

test "Tailwind rejected token" {
    let style = tw.s().$call
    assert style.class_str() == ""
}
EOF_REJECTED
    if blood test --no-color -k "Tailwind rejected token" > results 2>&1 ||
        ! grep -E '^refused .* rejected unknown_field: no variant' results |
            grep -Fq 'client/rejected_tests.blood'; then
        cat results >&2
        exit 1
    fi
    echo "$call rejected"
done
