#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
. tests/http/workspace.sh
case "${1:-test}" in
    lock) python3 -B "$root/tests/packages.py" http lock; exit ;;
    fetch) python3 -B "$root/tests/packages.py" http fetch; exit ;;
    serve)
        prepare_http
        copy_server
        blood build client.main -o "$work/server"
        run_child "$work/server"
        exit ;;
    bench)
        prepare_http
        copy_server
        cp "$root/tests/http/response.blood.example" client/response.blood
        python3 -B "$root/tests/http/bench.py"
        exit ;;
    test) prepare_http ;;
    *) exit 2 ;;
esac
cp "$root/examples/http/conversion.blood.example" client/conversion_tests.blood
cp "$root/tests/http/response.blood.example" client/response_tests.blood
copy_server
cp "$root/tests/http/errors.blood.example" client/errors_tests.blood
cp "$root/tests/http/handler.blood.example" client/handler_tests.blood
blood check
blood lint html_dsl_http client
check_client() {
    blood --frozen test --no-color "$@" -k 'adapter ' >log 2>&1 || { cat log; exit 1; }
    cmp "$lock" package.lock
    cat log
    python3 -B "$root/tests/receipts.py" log 11
}
check_client
check_client --release
blood build client.main -o "$work/server"
run_child python3 -B "$root/tests/http/loopback.py" "$work/server"
cmp "$lock" package.lock
