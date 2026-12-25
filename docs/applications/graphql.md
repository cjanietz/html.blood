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

In [the directory](../../examples/graphql.blood.example) two fixed keys
keep the schema small. The server compiles the schema and prepares
`{ ada jo }`. The resolver supplies the names at execution. The client
rejects execution errors before decoding data into a typed Directory.
Search filters those names locally. A missing profile and no search
matches have separate messages. Try changing the first resolver value
to `<A&B>`. The profile contains `&lt;A&amp;B&gt;`. An execution error
or malformed response yields only `Directory unavailable`.
