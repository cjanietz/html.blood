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

run_example() {
    cp "$root/examples/tailwind-$2.blood.example" client/example_tests.blood
    blood test --no-color -k "Tailwind example $1" > results || { cat results >&2; exit 1; }
    python3 -B "$root/tests/receipts.py" results 1 || { cat results >&2; exit 1; }
    echo "Tailwind example $1 passed"
}

case "${1:-all}" in
    all) run_example card card; run_example recipe button-recipe; run_example theme theme ;;
    card) run_example card card ;;
    recipe) run_example recipe button-recipe ;;
    theme) run_example theme theme ;;
    *) echo "Unknown example selection: $1" >&2; exit 1 ;;
esac
