#!/bin/sh
. "$(dirname "$0")/dsl-client.sh"
found=false
for name in forms glossary typography table disclosure media preferences; do
    if test "${1:-all}" != all && test "$1" != "$name"; then continue; fi
    found=true
    source_file=$root/examples/$name.blood.example
    if test "$name" = forms; then source_file=$root/tests/element-forms.blood.example; fi
    grep -Fq "test \"elements $name\"" "$source_file" ||
        { echo "Missing or misnamed example: $name" >&2; exit 1; }
    cp "$source_file" client/example_tests.blood
    pass_one "elements $name"
done
if test "$found" = false; then echo "Unknown example: $1" >&2; exit 1; fi
