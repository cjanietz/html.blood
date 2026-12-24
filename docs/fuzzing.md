# Replaying generated cases

Run `python3 -B tests/seeds.py 256` for both suites in debug and release.
The tiers use 256 seeds on pull requests, 1,024 on main, 10,000 weekly
and 100,000 per suite per build for a candidate. The count is per suite.
`--start 23 --shard 7` starts with seed 23 and divides the range into
consecutive groups of at most seven. Blood uses START:COUNT. The runner
records the generator digest, toolchain, mode and range. Aligned runs
group 100 consecutive seeds per Blood case to amortize process startup.
Block k covers 100k through 100k + 99 inclusive. Partial groups and single
replays call the same generators directly. A failing block is automatically
rerun as individual seeds to locate the first failure. On failure keep the
log, source revision, failing assertion and seed. Replay one seed with
`python3 -B tests/seeds.py 1 --start 23` or the printed Blood replay token.
Compare the literal expectation and actual bytes or typed failure, reduce
the tree and options while preserving the discrepancy, and add the smallest
case as an ordinary regression test before changing the generator.

The original generator checks chunking, capacity, names and URL policy.
The tree generator uses independently calculated resource requirements
for repeated fragments, form values, HTMX and SVG. It compares equivalent
typed and parsed paths and lowers each budget in turn. Bounded generation
does not exhaust all inputs.
