#!/bin/sh
set -eu
run_case() (
    . "$(dirname "$0")/dsl-client.sh"
    src="$root/examples/$1.blood.example"
    if test "$1" = vocabulary; then src="$root/tests/form-attributes.blood.example"; fi
    label="forms $1"
    test "$(grep -Fxc "test \"$label\" {" "$src")" = 1 ||
        { echo "Missing, duplicated or misnamed example: $1" >&2; exit 1; }
    cp "$src" client/example_tests.blood
    pass_one "$label"
)
cases="vocabulary search-form preferences-form login-form registration-form address-form profile-form form-actions upload-form external-controls checkout-form interactive-controls validation-errors"
wanted=${1-all}
seen=""
for example in $cases; do
    case " $seen " in *" $example "*) echo "Duplicate $example" >&2; exit 1 ;; esac
    seen="$seen $example"
    if test "$wanted" = all || test "$wanted" = "$example"; then run_case "$example"; fi
done
case " $seen " in *" $wanted "*) exit 0 ;; esac
test "$wanted" = all || { echo "Unknown form: $wanted" >&2; exit 1; }
set -- $seen
test "$#" = 13
