#!/bin/sh
set -eu
run_case() (
    . "$(dirname "$0")/dsl-client.sh"
    src="$root/examples/svg-$1.blood.example"
    case "$1" in control|forms|contexts) src="$root/tests/svg-$1.blood.example" ;; esac
    test "$(grep -Fxc "test \"svg $1\" {" "$src")" = 1
    cp "$src" client/example_tests.blood
    pass_one "svg $1"
)
wanted=${1-all}
for example in control forms contexts icon icon-library progress resources chart accessible; do
    if test "$wanted" = all; then run_case "$example"
    elif test "$wanted" = "$example"; then run_case "$example"; exit 0
    fi
done
test "$wanted" = all || { echo "Unknown SVG example $wanted" >&2; exit 1; }
