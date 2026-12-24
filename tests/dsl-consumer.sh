#!/bin/sh
. "$(dirname "$0")/dsl-client.sh"
found=false
for name in profile dashboard registration fragment layout homepage navigation article; do
    if test "${1:-all}" != all && test "$1" != "$name"; then continue; fi
    found=true
    source_file=$root/examples/$name.blood.example
    grep -Fq "test \"dsl example $name\"" "$source_file" ||
        { echo "Missing or misnamed DSL example: $name" >&2; exit 1; }
    cp "$source_file" client/example_tests.blood
    pass_one "dsl example $name"
done
if test "$found" = false; then echo "Unknown DSL example: $1" >&2; exit 1; fi
