# SVG path data

Use `.Data("M0,0 4,0 4,4z")` or
`.Commands([.M([0.0,0.0]), .L([4.0,0.0]), .L([4.0,4.0]), .RelZ])`.
Both emit `M0 0 L4 0 L4 4 z`. The [sprite example](../examples/svg-icon-library.blood.example)
reuses one typed path. Run `sh tests/svg-consumer.sh icon-library`.

M, L, H, V, C, S, Q, T, A and Z have absolute and Rel-prefixed variants.
The iterative scanner accepts relative letters, subpaths, decimal fractions,
exponents, adjacent signs and repeated groups. It expands implicit lines after
a move and reads each arc flag as one digit. Typed arcs take seven values in
the same order, with flags restricted to zero and one.

Both forms require an initial move, finite values and nonnegative arc radii.
The writer normalizes signed zero and uses compact decimal values. Invalid
tails, overflow, missing parameters and empty paths fail the whole render
with InvalidContext. A null in string data gives InvalidText. Limit path
length and complexity upstream when accepting input from others.
