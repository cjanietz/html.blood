# M1 compiler experiments

Recorded with Blood 0.0.20 (#9858feae, store #c0ae8ad1) on Apple silicon.
The original results below remain historical. On Blood 0.0.25 the E01–E24
controls also passed, including both offline Clock refusals. E01 still
uses a stand-in. The [HTTP client](http.md) checks native coexistence.
The current granted E02 control builds the escaped paragraph with
`html.Buffer` and verifies the body of `http.Response.html`.

Run `sh tests/experiments.sh ID` with the first column as ID. The
[inventory](../tests/experiments/inventory) gives every input stem under
[experiments](../tests/experiments/) with the suffix `.blood.example`.
A colon after a stem names the expected compiler diagnostic. Each row
reports the expected behavior checked by the fixture, the observation
and the decision. Rejected calls have a passing control in the same row.
Results concern experimental clients only.

| ID | Input and expectation | Observed result and decision |
| --- | --- | --- |
| E01 | namespace and collision, resolve two version queries then duplicate one | Both qualified calls passed. Duplicate export reported `duplicate_definition`. Keep `html_dsl`. Coexistence is simulated. |
| E02 | http, empty grants versus `sh tests/experiments.sh http-granted` | Offline lock rejected schedule and test rejected HTTP for Clock. The granted client produced the expected escaped paragraph. Exclude HTTP from the core. |
| E03 | bytes, ordered append with default and 128-byte capacity | Both produced the same expected string without grants. Carry the independent buffer forward. |
| E04 | nesting, compare five levels and siblings | Receiver and builder-first forms matched the full trace. Choose receivers. |
| E05 | inferred, repeat one write with both binders | Both passed. Prefer the inferred mutable parameter. |
| E06 | shadow, repeat the nested operation with distinct names | Both traces matched and the outer write succeeded. Reuse `h`. |
| E07 | capture, skip an inactive record and mutate a counter | Three balanced groups, two names and two increments. Borrowed rows remained accessible. |
| E08 | paragraph, overload, voidchild and titlechild, compare mixed and restricted content | Explicit, callback, enum and record forms passed. Overload produced `duplicate_definition`, void children `argument_arity_mismatch`, title children `unsupported closure`. Use `p` and `p_block`. |
| E09 | defaults, omit options or pass empty options before callbacks and after text | Both matched. Supplied class and ID reached their intended elements. Use defaults. |
| E10 | chain, repeated and conditional classes, duplicate ID and reuse | Repeated tokens stayed ordered, false was absent and duplicate ID returned an error. Reuse by borrowing before consuming. |
| E11 | shorthand and dotchain, compare inferred and explicit constructors | A single leading dot worked. A chain needed the owner (`dot_call`). Qualify the first constructor when chaining. |
| E12 | names, rawfor and rawtype, label and email input | Class and type worked. Bare for caused `syntax_error`. Use `r#for` internally. |
| E13 | collection, compare empty, optional and repeated values | Exact ordered traces matched and borrowed inputs survived. Prefer fluent calls to a separate conversion loop. |
| E14 | records, nohref and noalt, typed values and absent fields | Both omissions gave `missing_struct_field`. Use records for required values. False disabled disappeared and ARIA false remained. |
| E15 | generic, compare direct iteration with a named card callback | Both emitted two cards with one badge. Borrow the model and keep ordinary functions. |
| E16 | forward, layout through panel | Counter reached one, trace contained header, body and footer in order. Forward the callback directly. |
| E17 | slots and stored, two content regions and an omitted header | Named header and empty callback worked. Storing the closure gave `unsupported closure`. Use synchronous slots. |
| E18 | errors, successive failures and application denial | First validation error won and later writes added zero bytes. A separate fallible call propagated denial. A fresh render succeeded. Check completion. |
| E19 | trust and forge, text, quote, URL and completed child | Routing matched, a prohibited URL failed, and private construction gave `privacy_violation`. Keep completed storage private. |
| E20 | ownership, spent and taken, read then consume | Owned bytes matched. Both reuse attempts returned `use_after_move`. Consume at finish and extraction. |
| E21 | reuse, borrow a fragment twice then extract | Two fragment operations preserved the child and extraction succeeded. Select the independent buffer. |
| E22 | entry, compare document and fragment from a separate client | Only the document had a wrapper. Keep two entry points and preserve the M0 version-only public surface. |
| E23 | extensions, data, ARIA, HTMX and two invalid inputs | Valid operations matched. Handler and unsafe request returned distinct errors. Restrict extension contexts. |
| E24 | profile, dashboard, registration, fragment and layout | Five clients passed exact traces on one prototype. Carry these call patterns into M3. |
