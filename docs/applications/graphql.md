# A GraphQL user directory

From the checkout root with Blood 0.0.20 and Git, prepare the two published
dependencies once. Subsequent runs use the local cache and a disposable
workspace. No HTTP adapter, running server or sibling checkout is needed.

```sh
sh tests/graphql.sh fetch
sh examples/run.sh graphql
```

The [client manifest](../../tests/graphql/package.blood.example) pins
`graphql_server` and the same `graphql` parser revision that server uses.
Inspect [the lock](../../tests/graphql/package.lock) before changing either.
An offline mismatch stops the runner. A passing run verifies three tests.

In [the directory](../../examples/graphql.blood.example), call
`prepare_directory()` once per client to compile the schema and prepare
`{ ada jo }`. Pass the result to each `lookup`. Each lookup runs the
resolver again and returns its own reply. In the `directory failures`
test, the resolver accepts `Ada`, rejects an empty name, then accepts
`<A&B>`. The new profile contains `&lt;A&amp;B&gt;` and the first reply
still shows `Ada`.

The client rejects execution errors before decoding data into a typed
`Directory`. Search filters the names locally. A missing profile and no
search matches have separate messages. If setup or execution fails or
the response is malformed, the page shows only `Directory unavailable`.
