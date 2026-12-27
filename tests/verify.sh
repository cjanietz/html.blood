#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
python3 -B tests/toolchain.py check
export BLOOD_OFFLINE=1
mkdir -p build
rm -f build/conformance.json build/documentation.json
blood check
blood lint
python3 -B tools/conformance.py
python3 -B tests/test_docs.py
python3 -B tests/doc_negative.py
sh tests/local-client.sh
python3 -B tools/doc_checks.py
