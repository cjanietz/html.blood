#!/bin/sh
set -eu
cd "$(dirname "$0")/.."

blood check
blood lint

# Require a nonempty suite in each build, even if the runner exits successfully.
check_package_tests() {
    results=$(blood test "$@") || { echo "$results"; exit 1; }
    echo "$results"
    echo "$results" | grep -Eq ' passed=[1-9][0-9]* '
}

check_package_tests
check_package_tests --release
sh tests/consumer.sh
sh tests/experiments.sh
sh tests/rendering-consumer.sh
sh tests/dsl-consumer.sh
sh tests/dsl-rejections.sh
python3 -B tools/elements.py
sh tests/elements-consumer.sh
sh tests/elements-rejections.sh
python3 -B tools/roles.py
python3 -B tools/attributes.py
sh tests/attributes-consumer.sh
sh tests/attributes-rejections.sh
sh tests/components-consumer.sh
sh tests/components-rejections.sh
sh tests/forms-consumer.sh
sh tests/forms-rejections.sh
python3 -B tools/htmx.py
sh tests/htmx-consumer.sh
sh tests/htmx-rejections.sh
python3 -B tools/svg.py
python3 -B tools/extensions.py
sh tests/svg-consumer.sh
sh tests/svg-rejections.sh
sh tests/extensions-consumer.sh
sh tests/extensions-rejections.sh
