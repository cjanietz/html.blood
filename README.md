# html.blood

A Blood library for building HTML with functions and trailing closures.
The only public function today is
`html_dsl.version()`, which returns `"0.1.0"`. This is a development version.
HTML rendering, escaping and element helpers are planned.

## Try the package locally

Use Blood 0.0.20 with its matching `std-store`, Clang 16 or newer and a
POSIX shell. Run these commands from the repository root.

```sh
blood -V
sh tests/consumer.sh
```

Look for `passed=1` and `failed=0`. The script runs the [example](examples/basic.blood.example)
in a temporary client package with no capability grants. The client calls the
public API and checks the result.

```blood
namespace client

test "consumer version" {
    assert html_dsl.version() == "0.1.0"
}
```

The script removes its workspace on exit. The package has no external
dependencies. See the [development guide](docs/development.md) for checkout setup.

## Development

Run `sh tests/verify.sh` to check the package, client and M1 experiments offline.

## M1 design experiments

The [experimental API](docs/api-design.md) uses an operation recorder in
temporary packages. It does not generate safe HTML. Try the five client
examples with `sh tests/experiments.sh E24`. See the [compiler results](docs/compiler-experiments.md),
[backend comparison](docs/architecture.md) and [rendering contract](docs/rendering-contract.md)
for the decisions guiding M2 and M3.

[Contributing](CONTRIBUTING.md) · [Security reporting](SECURITY.md) · [Changelog](CHANGELOG.md)
