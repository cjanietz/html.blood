# Sourced by the HTTP runners from the repository root.
root=$PWD
work=$(mktemp -d "${TMPDIR:-/tmp}/html-http.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
mkdir "$work/html_dsl" "$work/html_dsl_http" "$work/client"
cp ./*.blood "$work/html_dsl/"
cp http/*.blood "$work/html_dsl_http/"
cp tests/http/package.blood.example "$work/client/package.blood"
cp tests/http/workspace.blood.example "$work/workspace.blood"
cd "$work"
lock="$root/tests/http/package.lock"
cache="$root/.blood/http"
prepare_http() {
    cp "$lock" package.lock
    mkdir .blood
    cp -R "$cache/pkgs" .blood/ || { echo "Run sh tests/http.sh fetch first" >&2; exit 1; }
    blood pkg lock --offline
    cmp "$lock" package.lock
}

copy_server() {
    for part in models views layouts pages; do
        cp "$root/examples/application/$part.blood.example" "client/$part.blood"
    done
    cp "$root/examples/validation-errors.blood.example" client/validation.blood
    cp "$root/examples/http/errors.blood.example" client/errors.blood
    cp "$root/examples/http/contact.blood.example" client/contact.blood
    cp "$root/examples/http/server.blood.example" client/server.blood
}

# Forward termination to the server or its loopback supervisor before cleanup.
run_child() {
    "$@" &
    child=$!
    trap 'kill -TERM "$child" 2>/dev/null || true; wait "$child" || true; exit 1' HUP INT TERM
    wait "$child"
    trap 'exit 1' HUP INT TERM
}
