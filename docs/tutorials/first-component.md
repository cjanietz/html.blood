# 2. Add a reusable view

Start with the client from [lesson one](first-page.md). Replace its test
file with [personal.blood.example](../../examples/personal.blood.example)
and run `blood test -k 'story personal'` from that workspace, or from the
checkout run the equivalent check.

```sh
sh examples/run.sh personal
```

The homepage function borrows a name and a slice. Both calls share the
same document layout. The heading and title use the name, so `Ada & Jo`
becomes `Ada &amp; Jo` in both places. The loop writes a list directly.
The empty branch emits `No interests yet` and returns from the callback.
The test reads the input again and checks that a null byte yields
`InvalidText`. To share the outer shell across different views, follow
[the blog](../applications/blog.md). Next, [serve the page](first-server.md).
