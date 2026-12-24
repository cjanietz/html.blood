#!/bin/sh
set -eu

# Each case gets a fresh package, including only its own companion files.
run_case() (
    . "$(dirname "$0")/dsl-client.sh"
    name=$1
    src=$root/examples/$name.blood.example
    label="component example $name"
    test "$(grep -Fxc "test \"$label\" {" "$src")" = 1 ||
        { echo "Missing, duplicated or misnamed example: $name" >&2; exit 1; }
    cp "$src" client/example_tests.blood
    shift
    for part in "$@"; do
        cp "$root/examples/$part.blood.example" "client/${part##*/}.blood"
    done
    pass_one "$label"
)

cases="components children regions nested-layout collections component-attrs view-context component-errors application"
wanted=${1-all}
seen=""
for example in $cases; do
    if test "$wanted" != all && test "$example" != "$wanted"; then continue; fi
    case " $seen " in
        *" $example "*) echo "Duplicate component example: $example" >&2; exit 1 ;;
    esac
    seen="$seen $example"
    case "$example" in
        components) run_case "$example" components/card ;;
        collections) run_case "$example" components/iteration ;;
        application) run_case "$example" application/models application/views application/layouts application/pages ;;
        *) run_case "$example" ;;
    esac
    if test "$wanted" != all; then exit 0; fi
done
if test "$wanted" != all; then echo "Unknown component example: $wanted" >&2; exit 1; fi
set -- $seen
test "$#" -eq 9 || { echo "Expected nine component examples, ran:$seen" >&2; exit 1; }
