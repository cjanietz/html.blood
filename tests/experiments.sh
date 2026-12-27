#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
python3 -B tests/toolchain.py check
root=$PWD
src=$root/tests/experiments
selection=${1:-all}
blood -V
tmp=$(mktemp -d "${TMPDIR:-/tmp}/html-probes.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
trap 'exit 1' HUP INT TERM

fail() {
    echo "$id/$case_name: $*" >&2
    if test -f "$tmp/log"; then cat "$tmp/log" >&2; fi
    exit 1
}

awk '
    { want = sprintf("E%02d", NR) }
    $1 != want || NF < 2 || NR > 24 || $2 ~ /:/ { print "expected", want, "with a control, found", $0; exit 1 }
    $1 == "E24" && NF != 6 { print "E24 requires five clients"; exit 1 }
    END { if (NR != 24) { print "expected E01-E24, found", NR; exit 1 } }
' "$src/inventory" >&2

setup() {
    mkdir client html_dsl
    cp "$root"/package.blood "$root"/lib.blood html_dsl/
    if test "$id" = E01; then
        mkdir html
        echo 'Package { name: "html" }' > html/package.blood
        cp "$src/standin.blood.example" html/lib.blood
        echo 'Workspace { members: ["client","html_dsl","html"] }' > workspace.blood
        echo 'Package { name: "client", deps: [Dep { name: "html_dsl", caps: [] }, Dep { name: "html", caps: [] }] }' > client/package.blood
    else
        echo 'Workspace { members: ["client","html_dsl"] }' > workspace.blood
        echo 'Package { name: "client", deps: [Dep { name: "html_dsl", caps: [] }] }' > client/package.blood
        if test "$id" != E03; then
            cp "$src/prototype.blood.example" html_dsl/prototype.blood
        fi
    fi
}

run_case() (
    case_name=${1%%:*}
    fixture=$src/$case_name.blood.example
    : > "$tmp/log"
    test -s "$fixture" || fail "missing fixture $fixture"
    mkdir "$tmp/$case_name"
    cd "$tmp/$case_name"
    if test "$id" = E02; then
        python3 -B "$root/tests/packages.py" experiments review
        cp "$src/package.lock" .
        cp "$fixture" http_tests.blood
        if test "$selection" = http-granted; then
            cp "$src/granted.blood.example" package.blood
            BLOOD_CACHE_DIR=$(python3 -B "$root/tests/packages.py" experiments fetch)
            export BLOOD_CACHE_DIR BLOOD_OFFLINE=1
            BLOOD_GIT=/usr/bin/false blood pkg lock --offline
            cmp "$src/package.lock" package.lock
        else
            # Validate the locked edges without a pre-existing Git mirror.
            # Keep the direct grants so only the schedule edge is missing.
            mkdir home cache
            export BLOOD_CACHE_DIR="$tmp/empty" BLOOD_OFFLINE=1 BLOOD_GIT=/usr/bin/false
            export HOME="$PWD/home" XDG_CACHE_HOME="$PWD/cache"
            sed '/via: \["http", "schedule"\]/d' "$src/granted.blood.example" > package.blood
            if blood --frozen pkg lock --offline > "$tmp/log" 2>&1; then fail "unexpected schedule grant"; fi
            grep -Fq 'via: ["http", "schedule"], caps: [.Clock]' "$tmp/log" || fail "wrong transitive refusal"
            sed '/name: "http"/s/caps: \[.*\]/caps: []/' "$src/granted.blood.example" > package.blood
            if blood test --no-color > "$tmp/log" 2>&1; then fail "unexpected grant-free HTTP"; fi
            grep -Fq '`http` exceeds its package.blood edge: capabilities Clock, Fs, Net, Process, Random, Scheduler' "$tmp/log" || fail "wrong direct refusal"
            cmp "$src/package.lock" package.lock || fail "offline probe changed the fixture lock"
            echo "E02 HTTP requires Clock (optional granted comparison: sh tests/experiments.sh http-granted)"
            exit 0
        fi
    else
        setup
        cp "$fixture" client/probe_tests.blood
    fi
    case "$1" in
        *:*)
            code=${1#*:}
            if blood test --no-color -k "$id" > "$tmp/log" 2>&1; then fail "expected $code"; fi
            grep -E "^refused .* (rejected|unsupported) $code:" "$tmp/log" | grep -Fq 'client/probe_tests.blood' || fail "expected $code at probe"
            # A different parse error must not count as a keyword rejection.
            if test "$case_name" = rawfor; then
                grep -Fq '`for` is a keyword' "$tmp/log" || fail "expected reserved for"
            fi
            echo "$id $case_name rejected ($code)"
            ;;
        *)
            if test "$id" = E02; then
                blood --frozen test --no-color -k "$id" > "$tmp/log" 2>&1 || fail "client failed"
            else
                blood test --no-color -k "$id" > "$tmp/log" 2>&1 || fail "client failed"
            fi
            python3 -B "$root/tests/receipts.py" "$tmp/log" 1 || fail "expected exactly one passing test"
            if test "$id" = E02; then cmp "$src/package.lock" package.lock; fi
            echo "$id $case_name passed"
            ;;
    esac
)

found=false
while read -r id cases; do
    if test "$selection" = all || test "$selection" = "$id" || { test "$selection" = http-granted && test "$id" = E02; }; then
        found=true
        for variant in $cases; do run_case "$variant" </dev/null; done
    fi
done < "$src/inventory"
if test "$found" != true; then echo "Unknown experiment: $selection" >&2; exit 1; fi
