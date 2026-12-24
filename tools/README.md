# HTML inventory

The [WHATWG element index](https://html.spec.whatwg.org/multipage/indices.html#elements-3)
dated 21 December 2026 was retrieved on 24 December 2026. Its downloaded
HTML had SHA-256 `75cb5aaec7ff2cb85dd1839b621981313bf88da57996f49ce400a440298b24d9`.
The sorted, LF-terminated [name list](html-names.txt) has SHA-256
`7e25cc37cafa07c8c0a4c170a83e42f0744181ab26a71c12d384ffd50ea8e66f`.

Only a deliberate refresh needs a network connection. From the project root run

```sh
work=$(mktemp -d)
curl -fsSL https://html.spec.whatwg.org/multipage/indices.html -o "$work/index"
python3 tools/reference.py "$work/index" > "$work/names"
shasum -a 256 "$work/index" "$work/names"
diff -u tools/html-names.txt "$work/names"
```

Inspect the first table before accepting changes to the extraction rules.
Count each named HTML element once, expanding the six headings. The index
omits obsolete names. Exclude the SVG and MathML entries and the custom
element category. The current snapshot has 113 names. Review new names,
support policies, tests and documentation before replacing the list and both
digests. Keep the reference independent of the DSL catalog.

## Attributes and accessibility

The reference was retrieved on 24 December 2026. Use a disposable directory
for refreshes. Only this manual extraction needs Python with beautifulsoup4
and lxml. CI reads the reviewed TSV with the standard library.

```sh
work=$(mktemp -d)
curl -fsSL https://html.spec.whatwg.org/multipage/indices.html -o "$work/index"
curl -fsSL https://html.spec.whatwg.org/multipage/dom.html -o "$work/dom"
curl -fsSL https://www.w3.org/TR/wai-aria-1.2/ -o "$work/aria"
curl -fsSL https://www.w3.org/TR/wai-aria-1.3/ -o "$work/next"
curl -fsSL https://www.w3.org/TR/html-aria/ -o "$work/htmlaria"
python3 tools/attribute_reference.py "$work" > "$work/keys"
cmp "$work/keys" tools/attribute-reference.tsv
```

Review changed snapshots and adjust recorded hashes only after inspecting
the diff. The two WHATWG sources use the December 21 index and global list.
The HTML keys count unique (attribute, context) pairs, collapsing repeated
descriptions. A star means the global family, custom means form-associated
custom elements. Include the event handler table, role and one data-* key.
The ARIA 1.2 recommendation (2023-06-06) supplies domains, applicability
and abstract or deprecated status. Only aria-description comes from 1.3
(2026-06-04). The ARIA in HTML table (2026-08-11) supplies placement keys,
role links and implicit role mentions. Context-dependent rows need human
review before use. A dash means no extracted links. A star permits any
role. Snapshot SHA-256 values follow in the same order as the commands.

```
75cb5aaec7ff2cb85dd1839b621981313bf88da57996f49ce400a440298b24d9  index
4fcc0dd3ea98c30fdd987c877ed99694432ce378aff27dc456f3266c97fe8bac  dom
c0fea16fc747779569ab754d2d25bca3e2b7e8a673b8ef5362aeb9ebc73a4849  aria
1847031ddfcc7fe5dca79dbd55169676330ad6e8bb20c13a328cd274e6a70b17  next
b80a2a4ae66bdb95910f44682e2f2d0874affb77b39ab8ed5de956f2159b7ee2  htmlaria
```

## Forms

[Form reference](form-reference.json) freezes the 71 original advanced-form
keys followed by option label and three meter keys. The input lists give
permitted specialized fields. Missing fields are forbidden. All inputs also
take id, type and the existing shared attributes subject to local ARIA checks.

On 24 December 2026 the [input state table](https://html.spec.whatwg.org/multipage/input.html)
had source SHA-256 199247cd3f26fffd0fee33df1e16ff7f4923d300c1aa0ada1390b468c4ee212d.
To refresh, expand grouped columns into individual input types, transcribe
Yes cells through width, add name, disabled and form to each and omit value
on file and image. The DSL limits popover invokers to plain buttons. Review
changes against the pinned HTML keys, update the reviewed digest in
attributes.py and run python3 -B tools/attributes.py. Keep the historical
keys independent of the current status of each option.

## HTMX 2.0.11

Reviewed 2026-12-24 at [fa978b24](https://github.com/bigskysoftware/htmx/tree/fa978b24e75fb03c137bf2cdae4fef0e711cf8a1).
The [snapshot](htmx-reference.json) records the exact source, distribution and
reference URLs and SHA-256 digests. Count the first column of each of the
two attribute tables and each header direction separately. Count hx-on*
once and keep hx-partial in its reference category even though the runtime
uses a special element. Exclude classes, events and configuration entries.

Run `python3 -B tools/htmx_reference.py | cmp - tools/htmx-reference.json`
online to reproduce the snapshot. For a new release review the tag and
distribution, change the revision, version and review date in the extractor,
write its output to a temporary file and review the diff before replacing
the snapshot and updating the coverage policy. Routine checks remain offline.
