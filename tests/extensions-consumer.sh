#!/bin/sh
set -eu
run_case() (
    . "$(dirname "$0")/dsl-client.sh"
    src="$root/examples/extensions-$1.blood.example"
    test "$(grep -Fxc "test \"extensions $1\" {" "$src")" = 1
    cp "$src" client/example_tests.blood
    pass_one "extensions $1"
)
wanted=${1-all}
for example in host slots fields library; do
    if test "$wanted" = all; then run_case "$example"
    elif test "$wanted" = "$example"; then run_case "$example"; exit 0
    fi
done
test "$wanted" = all || { echo "Unknown extension example $wanted" >&2; exit 1; }
