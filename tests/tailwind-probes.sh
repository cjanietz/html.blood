#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
python3 -B tests/toolchain.py check
root=$PWD
probes=$root/tests/tailwind/probes
work=$(mktemp -d "${TMPDIR:-/tmp}/html-tailwind-probes.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
export BLOOD_OFFLINE=1 BLOOD_GIT=/usr/bin/false

cd "$work"
mkdir tw client
printf '%s\n' 'Workspace { members: ["tw", "client"] }' > workspace.blood
printf '%s\n' 'Package { name: "tw", caps: [] }' > tw/package.blood
printf '%s\n' 'Package { name: "client", caps: [], deps: [Dep { name: "tw", caps: [] }] }' > client/package.blood
cp "$probes/style.blood.example" tw/lib.blood

for probe in chain value_borrowed value mutating digest; do
    cp "$probes/$probe.blood.example" client/probe_tests.blood
    if test "$probe" = value_borrowed; then
        if blood test --no-color -k "tailwind probe borrowed value" > results 2>&1 ||
            ! grep -F 'rejected moved_read_param:' results | grep -Fq 'client/probe_tests.blood'; then
            cat results >&2
            exit 1
        fi
        echo "$probe rejected (moved_read_param)"
    elif blood test --no-color -k "tailwind probe $probe" > results 2>&1; then
        python3 -B "$root/tests/receipts.py" results 1 || { cat results >&2; exit 1; }
        echo "$probe passed"
    else
        cat results >&2
        exit 1
    fi
done
