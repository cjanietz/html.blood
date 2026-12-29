#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
exec sh tests/tailwind-app.sh parity
