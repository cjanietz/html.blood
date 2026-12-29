#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
.tools/htmx/bin/python -B -c '
from importlib.metadata import version
if version("playwright") != "1.58.0":
    raise SystemExit("Install the pinned Chromium environment with sh tests/htmx-browser.sh fetch")
'
exec sh tests/tailwind-app.sh browser
