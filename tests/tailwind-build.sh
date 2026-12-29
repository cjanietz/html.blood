#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
python3 -B tests/toolchain.py check
. tests/tailwind/workspace.sh
include_tailwind_build
cat > client/package.blood <<'MANIFEST'
Package {
    name: "client"
    caps: [.Fs]
    deps: [Dep { name: "tw", caps: [] }, Dep { name: "tw_build", caps: [.Fs] }]
}
MANIFEST
cp "$root/tests/tailwind/scanner.blood.example" client/scanner_tests.blood
check() {
    blood test --no-color -k "$1" > results || { cat results >&2; exit 1; }
    python3 -B "$root/tests/receipts.py" results "$2" || { cat results >&2; exit 1; }
    cat results
}
check "Tailwind lexer" 2
check "Tailwind scanner" 4

mkdir fixture
for file in "$root"/tests/tailwind/project/*.blood.example; do
    basename=$(basename "$file" .example)
    cp "$file" "fixture/$basename"
done
cp "$root/tests/tailwind/emit.blood.example" client/emit.blood
# The application owns the build entry point and grants filesystem access.
sed '/    name: "client"/a\
    entry: "client.main"
' client/package.blood > package.new
mv package.new client/package.blood
blood run --no-color client.main
set -- dist/app.*.css
test "$#" -eq 1
css=$1
cp "$css" first.css
cp client/asset.blood first.asset
blood run --no-color client.main
set -- dist/app.*.css
test "$#" -eq 1
test "$1" = "$css"
cmp first.css "$css"
cmp first.asset client/asset.blood
cp "$root/tests/tailwind/asset.blood.example" client/asset_tests.blood
check "Tailwind generated asset module" 1
