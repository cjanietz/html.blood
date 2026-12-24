#!/bin/sh
set -eu
run_case() (
    . "$(dirname "$0")/dsl-client.sh"
    src="$root/examples/htmx-$1.blood.example"
    if test "$1" = vocabulary; then src="$root/tests/htmx-attributes.blood.example"; fi
    label="htmx $1"
    test "$(grep -Fxc "test \"$label\" {" "$src")" = 1 ||
        { echo "Missing, duplicated or misnamed example: $1" >&2; exit 1; }
    cp "$src" client/example_tests.blood
    pass_one "$label"
)
cases="vocabulary basic pagination load-more search polling indicator form validation inline-edit delete navigation oob"
wanted=${1-all}
seen=""
for example in $cases; do
    case " $seen " in *" $example "*) echo "Duplicate $example" >&2; exit 1 ;; esac
    seen="$seen $example"
    if test "$wanted" = all || test "$wanted" = "$example"; then run_case "$example"; fi
done
case " $seen " in *" $wanted "*) exit 0 ;; esac
test "$wanted" = all || { echo "Unknown HTMX example: $wanted" >&2; exit 1; }
