#!/bin/sh
. "$(dirname "$0")/dsl-client.sh"
found=false
for name in forms global-attributes accessible-navigation accessible-form disclosure-button data-attributes localized-document; do
    if test "${1:-all}" != all && test "$1" != "$name"; then continue; fi
    found=true
    src=$root/examples/$name.blood.example
    if test "$name" = forms; then src=$root/tests/attribute-forms.blood.example; fi
    grep -Fxq "test \"attributes $name\" {" "$src" || { echo "Missing or misnamed example: $name" >&2; exit 1; }
    cp "$src" client/example_tests.blood
    pass_one "attributes $name"
done
if test "$found" = false; then echo "Unknown example: $1" >&2; exit 1; fi
