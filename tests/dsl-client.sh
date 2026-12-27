# Shared disposable workspace for public DSL examples and diagnostics.
set -eu
cd "$(dirname "$0")/.."
python3 -B tests/toolchain.py check
root=$PWD
work=$(mktemp -d "${TMPDIR:-/tmp}/html-dsl.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
cd "$work"
mkdir html_dsl client
cp "$root"/*.blood html_dsl/
echo 'Workspace { members: ["html_dsl", "client"] }' > workspace.blood
echo 'Package { name: "client", deps: [Dep { name: "html_dsl", caps: [] }] }' > client/package.blood

pass_one() {
    blood test --no-color -k "$1" >log 2>&1 &&
        python3 -B "$root/tests/receipts.py" log 1 ||
        { echo "Failed: $1" >&2; cat log >&2; exit 1; }
    echo "$1 passed"
}
