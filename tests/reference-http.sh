#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
. tests/http/workspace.sh
prepare_http
copy_server
python3 -B "$root/tools/api_reference.py" --inspect-http >adapter.json
if test "${1:-check}" = --generate; then
    cp adapter.json "$root/tools/adapter-api-v2.json"
else
    diff -u "$root/tools/adapter-api-v2.json" adapter.json
fi
echo 'Adapter API verified'
