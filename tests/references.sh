#!/bin/sh
# Verify reviewed local snapshots independently of the network refresh.
set -eu
cd "$(dirname "$0")/.."
shasum -a 256 -c tools/references.sha256
for tool in elements roles attributes htmx svg extensions; do
    python3 -B "tools/$tool.py"
done
