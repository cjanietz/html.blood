#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
mkdir -p build
rm -f build/conformance.json
blood check
blood lint
python3 -B tools/conformance.py
