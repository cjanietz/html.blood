#!/bin/sh
# Use the private distribution only for this command and its children.
set -eu
session=$(cd "$1" && pwd -P)
shift
for name in $(env | sed -n 's/^\(BLOOD_[A-Za-z0-9_]*\)=.*/\1/p'); do unset "$name"; done
export PATH="$session/toolchain:$PATH"
export BLOOD_TOOLCHAIN=local BLOOD_TOOLCHAIN_AUTO=0 BLOOD_NO_VERDICT_CACHE=1
export BLOOD_STD_STORE="$session/toolchain/std-store" BLOOD_CACHE_DIR="$session/cache"
export PLAYWRIGHT_BROWSERS_PATH="$session/browsers"
python3 -B tests/toolchain.py verify
exec "$@"
