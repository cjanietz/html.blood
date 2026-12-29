#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
python3 -B tests/toolchain.py check
. tests/tailwind/http_workspace.sh
for source in "$root"/examples/tailwind-http/*.blood.example; do
    cp "$source" "client/$(basename "$source" .example)"
done
blood --frozen build client.main -o "$work/server"
case "${1:-test}" in
    test) run_child python3 -B "$root/tests/tailwind/app_loopback.py" "$work/server" ;;
    parity) run_child python3 -B "$root/tests/tailwind/parity.py" "$work/server" ;;
    browser) run_child "$root/.tools/htmx/bin/python" -B "$root/tests/tailwind/browser.py" "$work/server" ;;
    serve) run_child "$work/server" ;;
    serve-production) run_child "$work/server" --production ;;
    *) echo "Unknown styled application mode: $1" >&2; exit 1 ;;
esac
cmp "$lock" package.lock
