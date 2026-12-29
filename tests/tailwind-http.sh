#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
python3 -B tests/toolchain.py check
. tests/tailwind/http_workspace.sh
cp "$root/tests/tailwind/http.blood.example" client/tailwind_http_tests.blood
blood --frozen test --no-color -k "Tailwind HTTP" > results || { cat results >&2; exit 1; }
python3 -B "$root/tests/receipts.py" results 2 || { cat results >&2; exit 1; }
cat results
cmp "$lock" package.lock
cp "$root/tests/tailwind/dev-server.blood.example" client/server.blood
blood --frozen build client.main -o "$work/server"
run_child python3 -B "$root/tests/tailwind/dev_loopback.py" "$work/server"
