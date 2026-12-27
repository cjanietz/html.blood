#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
python3 -B tests/toolchain.py check
dir="$PWD/.tools/htmx"
python="$dir/bin/python"
asset="$dir/htmx.min.js"
case "${1:-test}" in
    fetch)
        python3 -m venv "$dir"
        "$python" -m pip install --disable-pip-version-check playwright==1.58.0
        "$python" -m playwright install chromium --only-shell
        url=$(python3 -c 'import json; print(json.load(open("tools/htmx-reference.json"))["urls"]["runtime"])')
        curl -fsSL --retry 3 --max-time 60 "$url" -o "$asset"
        ;;
    test|serve) ;;
    *) exit 2 ;;
esac
"$python" -B - "$asset" <<'PY'
import hashlib, importlib.metadata, json, pathlib, sys
if importlib.metadata.version("playwright") != "1.58.0":
    sys.exit("Run sh tests/htmx-browser.sh fetch")
with open("tools/htmx-reference.json") as f:
    digest = json.load(f)["sha256"]["runtime"]
if hashlib.sha256(pathlib.Path(sys.argv[1]).read_bytes()).hexdigest() != digest:
    sys.exit("HTMX digest mismatch")
PY
if [ "${1:-test}" != fetch ]; then
    exec sh tests/htmx-http.sh "${1:-test}-runtime"
fi
