# 1. Render your first page

Complete [local client setup](../installation.md#keep-a-local-client).
Open `client/page_tests.blood` in the printed workspace. It is a copy of
[the homepage](../../examples/homepage.blood.example). From the repository
root, run the same lesson in a disposable client.

```sh
sh examples/run.sh homepage
```

Read the callback from the outside in. `document` supplies the doctype
and root. You add head and body. Blood reserves `main`, so `main_block`
opens the content region. Only the `.Ok` branch can read the finished page.
The test fails if the result is an error. In an application return an
independent error view.

Look for `<h1>Alice &amp; Bob</h1>` in the [expected document](../getting-started.md).
Pass raw text once. Supplying an entity yourself would escape its ampersand
again. Next, [use a model](first-component.md).
