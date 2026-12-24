#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
. tests/http/workspace.sh
# Forward termination to the server or its loopback supervisor before cleanup.
run_child() {
    "$@" &
    child=$!
    trap 'kill -TERM "$child" 2>/dev/null || true; wait "$child" || true; exit 1' HUP INT TERM
    wait "$child"
    trap 'exit 1' HUP INT TERM
}

case "${1:-test}" in
    lock) blood pkg lock; cp package.lock "$lock"; exit ;;
    fetch)
        cp "$lock" package.lock
        blood pkg fetch
        cmp "$lock" package.lock
        mkdir -p "$cache"
        cp -R .blood/pkgs "$cache/"
        exit ;;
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
    blood test --no-color "$@" -k 'adapter ' >log 2>&1 || { cat log; exit 1; }
    cat log
    grep -Eq ' picked=9 .*passed=9 failed=0 skipped=0 refused=0' log
}
check_client
check_client --release
blood build client.main -o "$work/server"
run_child python3 -B "$root/tests/http/loopback.py" "$work/server"
