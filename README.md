# html.blood

Render HTML in Blood with a single buffer, automatic escaping and checked
completion. The `html_dsl` package is at development version `0.1.0`.
It runs offline without external dependencies or capability grants.

## Try it locally

Use Blood 0.0.20 with its matching `std-store`, Clang 16 or newer and a
POSIX shell. Run these commands from the repository root.

```sh
blood -V
sh tests/consumer.sh
sh tests/rendering-consumer.sh
```

The first client checks the [package version](examples/basic.blood.example).
The second runs five rendering tests and checks six expected compiler
rejections in disposable workspaces.

```blood
namespace client

test "greeting" {
    let result = html_dsl.fragment { h =>
        h.text("Alice & Bob <3 ")
        h.u64(42)
    }
    assert result is .Ok(v) && v.read() == "Alice &amp; Bob &lt;3 42"
}
```

Use `document` for the doctype and HTML root, or `fragment` for content
without a wrapper. Both return a checked result. You can also create a
`Builder` directly and call `finish()`. Read the [rendering guide](docs/rendering.md)
and [security policy for input](docs/security.md) before embedding results.

- [Render text and integers](examples/rendering.blood.example)
- [Reuse completed fragments](examples/fragments.blood.example)
- [Handle errors](examples/errors.blood.example)

## Development

Run `sh tests/verify.sh` for the offline package, consumer and compiler
checks. See [development](docs/development.md), [ownership and failures](docs/rendering-contract.md),
[architecture](docs/architecture.md) and [performance](docs/performance.md).

Element and attribute helpers remain internal in M2. Public tag methods
are planned for M3. The [M1 API experiments](docs/api-design.md) use a
separate operation recorder. Its traces cannot be served as HTML.
Run `sh tests/experiments.sh E24` to reproduce the five experimental
clients or browse the [compiler results](docs/compiler-experiments.md).

[Contributing](CONTRIBUTING.md) · [Security reporting](SECURITY.md) · [Changelog](CHANGELOG.md)
