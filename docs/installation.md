# Install html_dsl

Use the [isolated Blood 0.0.26 shell](development.md#toolchain) with its matching store,
Clang 16+ and POSIX sh. Check `blood -V` and `clang --version`. Python
3.9+ is needed for the catalog and contributor checks. The core itself
needs no grants, HTTP cache or scripting runtime. Start each path in the
checkout root.

## Try the checkout

```sh
sh tests/dsl-consumer.sh homepage
```

The runner builds a fresh client, verifies the exact document and prints
`dsl example homepage passed`. It removes its workspace on exit.

## Keep a local client

The following creates a separate workspace for editing. Keep the printed
directory if you want to continue with [the first tutorial](tutorials/first-page.md).

```sh
root=$PWD
work=$(mktemp -d)
mkdir "$work/html_dsl" "$work/client"
cp ./*.blood "$work/html_dsl/"
cp examples/homepage.blood.example "$work/client/page_tests.blood"
echo 'Workspace { members: ["html_dsl", "client"] }' > "$work/workspace.blood"
echo 'Package { name: "client", deps: [Dep { name: "html_dsl", caps: [] }] }' > "$work/client/package.blood"
echo "$work"
(cd "$work" && blood test -k 'dsl example homepage')
```

Expect one passing test. Delete only the printed temporary directory when
finished. The `.blood.example` suffix keeps clients outside the package.

## Pin a local Git revision

Use a clean committed checkout. This independent [Git client](../tests/git-consumer.sh)
installs the current commit, checks the homepage and limit examples, repeats
offline, compares both locks and cleans up.

```sh
sh tests/git-consumer.sh
```

To reproduce the install in another package containing `Package { name: "client" }`,
set `root` to the absolute checkout directory and `revision` to its full commit.
Run `blood pkg add "file://$root" --name=html_dsl --rev="$revision"` then
`blood pkg lock`. Keep the resulting lock. This route exercises only local Git.

## Install from GitHub

For version 2.1.0, use the full commit from the
[release notes](https://github.com/cjanietz/html.blood/releases/tag/v2.1.0)
once published. In an independent package containing
`Package { name: "client" }`, set `revision` to that SHA and run

```sh
blood pkg add https://github.com/cjanietz/html.blood.git --name=html_dsl --rev="$revision"
blood pkg lock
```

Check the lock contains only html_dsl, the expected commit and no grants.
Commit the lock. For development on a fresh client, replace the revision
argument with `--branch=main`. That branch can advance. Use
`sh tests/git-consumer.sh sha "$revision"` from the reviewed checkout
to verify the pinned public install and offline repeat. Use mode `main`
only when the branch still points to the same SHA.

To check out both packages after publication, clone
`https://github.com/cjanietz/html.blood.git` and run
`git checkout --detach v2.1.0` inside the clone. Compare
`git rev-parse HEAD` with the release commit before continuing.
See the [verification stages](releasing.md) for what the local checks establish.

## Optional clients

- [HTTP](http.md) uses the core and nested adapter from one checkout at the same revision. Use the tested workspace layout for the nested adapter. Copy the documented workspace grants, including the schedule and TLS edges. Run `sh tests/http.sh fetch` once and `sh tests/http.sh test` for the local response and contact checks.
- [Browser](htmx.md) adds `sh tests/htmx-browser.sh fetch` then `sh tests/htmx-browser.sh test`. Only the preparation needs external assets. Test listeners shut down automatically.
- [GraphQL](applications/graphql.md) has its own lock. Run `sh tests/graphql.sh fetch` then `sh tests/graphql.sh test`. It executes in process without a listener.

A changed lock or missing asset blocks that integration. Follow [recovery steps](troubleshooting.md) before retrying. Use Ctrl-C to stop an interactive server.
