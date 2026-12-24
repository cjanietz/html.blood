#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
. tests/http/workspace.sh
prepare_http
probe=client/probe_tests.blood
cp "$root/examples/http/conversion.blood.example" client/control_tests.blood
blood test --no-color -k 'adapter conversion' >log 2>&1 || { cat log; exit 1; }
grep -Eq ' picked=1 .*passed=1 failed=0 skipped=0 refused=0' log || { cat log; exit 1; }

expect_refusal() {
    label=$1
    pattern=$2
    shift 2
    if "$@" >log 2>&1; then echo "Unexpected acceptance of $label" >&2; exit 1; fi
    grep -Eq "$pattern" log || { cat log; exit 1; }
    echo "$label rejected"
}

for edge in http html_dsl_http; do
    sed "/name: \"$edge\"/s/\.Clock, //" "$root/tests/http/package.blood.example" >client/package.blood
    case "$edge" in
        http) pattern='http.*exceeds its package.blood edge: capability Clock' ;;
        *) pattern="dependency 'html_dsl_http' requires capability .Clock" ;;
    esac
    expect_refusal "$edge" "$pattern" blood test --no-color
done
cp "$root/tests/http/package.blood.example" client/package.blood
sed '/schedule/d' "$root/tests/http/workspace.blood.example" >workspace.blood
expect_refusal schedule 'http -> schedule.*caps: \[\.Clock\]' blood pkg lock --offline
cp "$root/tests/http/workspace.blood.example" workspace.blood

reject() {
    if [ "$1" = spent ]; then
        cp "$root/tests/http/spent.blood.example" "$probe"
    else
        printf 'namespace client\ntest "adapter rejection" {\n    %s\n}\n' "$3" >"$probe"
    fi
    expect_refusal "$1" "rejected $2:.*client/probe_tests.blood:" blood test --no-color -k 'adapter rejection'
}

reject spent use_after_move
reject string type_mismatch 'let _ = html_dsl_http.ok("<p>raw</p>")'
reject bytes type_mismatch 'let _ = html_dsl_http.into_safe_html(b"raw")'
reject unfinished type_mismatch 'let _ = html_dsl_http.response(200, html_dsl.Builder.new())'
reject forged privacy_violation 'let _ = html_dsl_http.ok(html_dsl.Html { value: "bad", is_document: false })'
reject unchecked type_mismatch 'let _ = html_dsl_http.ok(html_dsl.fragment { _ => })'

# Compile the actual M1 recorder under the client's namespace, isolated from the core.
sed 's/^namespace html_dsl$/namespace client/' "$root/tests/experiments/prototype.blood.example" >client/recorder.blood
reject trace type_mismatch 'let h = Builder.new(); h.text("<b>"); let _ = html_dsl_http.ok(h.trace())'
