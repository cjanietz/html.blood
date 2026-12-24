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
