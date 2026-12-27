#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
. tests/http/workspace.sh
prepare_http
for f in "$root"/examples/htmx-application/*.blood.example; do
    cp "$f" "client/$(basename "$f" .example)"
done
case "${1:-test}" in
    test) printf '/* offline asset fixture */' >htmx.min.js ;;
    serve-runtime|test-runtime)
        cp "$root/.tools/htmx/htmx.min.js" .
        if test "$1" = test-runtime; then python3 -B "$root/tests/htmx/probes.py"; fi
        blood build client.main -o "$work/server"
        if test "$1" = serve-runtime; then
            run_child "$work/server"
        else
            run_child "$root/.tools/htmx/bin/python" -B "$root/tests/htmx/browser.py" "$work/server"
        fi
        exit ;;
    bench) cp "$root/examples/htmx-events.blood.example" client/events.blood; python3 -B "$root/tests/htmx/bench.py"; exit ;;
    *) exit 2 ;;
esac
blood lint html_dsl_http client
cp "$root/tests/http/response.blood.example" client/response.blood
cp "$root/tests/htmx/http.blood.example" client/hx_tests.blood
cp "$root/examples/htmx-events.blood.example" client/events_tests.blood
blood check
check_client() {
    blood --frozen test --no-color "$@" -k 'htmx ' >log 2>&1 || { cat log; exit 1; }
    cmp "$lock" package.lock
    cat log
    python3 -B "$root/tests/receipts.py" log 8
}
check_client
check_client --release
blood build client.main -o "$work/server"
run_child python3 -B "$root/tests/htmx/application.py" "$work/server"
run_child python3 -B "$root/tests/htmx/cleanup.py" "$work/server"
cmp "$lock" package.lock
