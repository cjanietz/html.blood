#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
python3 -B tests/toolchain.py check
. tests/tailwind/workspace.sh
cat > client/package.blood <<'MANIFEST'
Package {
    name: "client"
    caps: []
    deps: [Dep { name: "html_dsl", caps: [] }, Dep { name: "tw", caps: [] }]
}
MANIFEST
cat > client/package_tests.blood <<'CLIENT'
namespace client

test "grant-free Tailwind client" {
    assert tw.version() == html_dsl.version()
}
CLIENT
blood test --no-color -k "grant-free Tailwind client" > results || { cat results >&2; exit 1; }
python3 -B "$root/tests/receipts.py" results 1 || { cat results >&2; exit 1; }

include_tailwind_build
configure_build_client() {
    cat > client/package.blood <<MANIFEST
Package {
    name: "client"
    caps: [.Fs]
    deps: [Dep { name: "html_dsl", caps: [] }, Dep { name: "tw_build", caps: [$1] }]
}
MANIFEST
}
cat > client/package_tests.blood <<'CLIENT'
namespace client

test "filesystem build client" {
    assert tw_build.version() == html_dsl.version()
}
CLIENT
configure_build_client .Fs
blood test --no-color -k "filesystem build client" > results || { cat results >&2; exit 1; }
python3 -B "$root/tests/receipts.py" results 1 || { cat results >&2; exit 1; }
configure_build_client ""
if blood test --no-color -k "filesystem build client" > results 2>&1 ||
    ! grep -Fq "dependency 'tw_build' requires capability .Fs, not granted" results; then
    cat results >&2
    exit 1
fi
echo "tw passed with no grants and tw_build required Fs"
