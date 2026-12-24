# Static SVG filters

Run `sh tests/svg-consumer.sh chart` for the [shadow and ordered merge](../examples/svg-chart.blood.example)
or `sh tests/svg-consumer.sh forms` for all 24 supported primitives and child
forms. The [coverage table](svg-coverage.md) lists the available fields.

Omit optional inputs to retain SVG defaults. Explicit inputs are SourceGraphic,
SourceAlpha or Result with a bare identifier declared by an earlier sibling
in this filter. A merge result becomes visible only after its last node.
Built-in source names are reserved. Results have no connection to document IDs.
Apply a filter using `.Filter("shade")` with a local ID. External filter URLs,
feImage and arbitrary CSS are unavailable.

Supply a second input for blend, composite and displacement. Only arithmetic
compositing accepts coefficients. Use one or two nonnegative deviations,
radii or frequencies, positive integral octaves and a kernel matching its
two positive dimensions. Targets must be in bounds. An explicit divisor
cannot be zero. A color matrix takes 20 numbers, saturate and hue rotation
take one each and luminance-to-alpha takes none. Transfer channels are
unique. Identity takes no parameters, table and discrete take nonempty
tables, linear needs slope and intercept, gamma needs amplitude, exponent
and offset. Lighting needs exactly one source and merges need at least one node.

Large regions, many passes, extreme blur and large kernels can exhaust browser
resources. Choose the graph in trusted code and cap user-controlled sizes,
repetitions and precision. Successful serialization cannot predict display cost.
