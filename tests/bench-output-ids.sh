#!/bin/sh
# Run the same release probe on a revision and the working tree.
# sh tests/bench-output-ids.sh c9c8fee
# sh tests/bench-output-ids.sh
set -eu
cd "$(dirname "$0")/.."
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if test "$#" -eq 0; then
    cp ./*.blood "$work/"
elif test "$#" -eq 1; then
    git archive "$1" -- ':(top,glob)*.blood' | tar -xf - -C "$work"
else
    echo "Usage: sh tests/bench-output-ids.sh [revision]" >&2
    exit 1
fi

cat > "$work/probe.blood" <<'BLOOD'
namespace html_dsl

priv fn measure_ids(kind: str, n: u64, reps: u64) needs { std.sys.Stdio } fails { std.sys.IoError } {
    let ids: Vec<str> = []
    let expected = "<output for=\""
    for i in 0..n {
        let k = if kind == "same" || (kind == "late" && i == n - 1) { 0u64 }
            else if kind == "shuffled" { (239 * i + 17) % n }
            else { i }
        let id = if kind == "form" { if i == 0 { "price" } else { "quantity" } } else { "k$k" }
        if i > 0 { expected.push(" ") }
        expected.push(id)
        ids.push(move id)
    }
    expected.push("\">A&amp;B</output>")
    let options = Output { r#for: .Some(move ids) }
    let valid = kind == "form" || kind == "distinct" || kind == "shuffled"
    let result = fragment { h => h.output_with("A&B", options) }
    if valid { assert result is .Ok(v) && v.read() == expected }
    else { assert result is .Err(.InvalidText) }

    let samples = Vec.with_capacity<u64>(7)
    let before = std.perf.heap_bytes()
    for _ in 0..7 {
        let start = std.perf.now_ns()
        for _ in 0..reps {
            let r = fragment { h => h.output_with("A&B", options) }
            if valid { assert r is .Ok(v) && v.len() == expected.len() }
            else { assert r is .Err(.InvalidText) }
        }
        samples.push(std.perf.now_ns() - start)
    }
    let bytes = (std.perf.heap_bytes() - before) / (7 * reps)
    samples.sort()
    let ns = samples[3] / reps
    std.sys.Stdio.write_out("$kind $n $ns $bytes\n")?
}

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    std.sys.Stdio.write_out("case ids median_ns/render heap_bytes/render\n")?
    measure_ids("form", 2, 100000)?
    measure_ids("distinct", 16, 20000)?
    for kind in ["distinct", "shuffled", "late"] {
        measure_ids(kind, 1024, 20)?
        measure_ids(kind, 4096, 3)?
    }
    measure_ids("same", 1024, 3)?
}
BLOOD

cd "$work"
blood build html_dsl.main --release --opt 3 -o probe
./probe
