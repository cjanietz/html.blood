# Adopting checked rendering

Start with one view and compare the emitted bytes on real input.

1. Replace manual interpolation with [text operations](rendering.md). Raw `A&B` becomes `A&amp;B`. Remove earlier entity encoding. Compare `sh examples/run.sh rendering` with the literal expected string.
2. When migrating from `http.HtmlBuf`, keep the same model but use a pure [builder](architecture.md) and match its completion. Only a successful result can enter the adapter. Run `sh examples/run.sh errors` for a rejected render and `sh examples/run.sh http` after [preparation](http.md) for native conversion.
3. Replace one legacy `extension("hx-get", "/tasks")` with `hx_get("/tasks")`. The [paired client](../examples/recipes.blood.example) compares both outputs and checks DuplicateAttribute when both survive. Run `sh examples/run.sh recipes`.
4. Introduce [limits](limits.md) per route. `sh examples/run.sh limits` compares the same component with and without a budget, then checks failures. Select application fallback policy before writing headers.
5. Keep request handling and grants in the [HTTP client](http.md). Views can continue to run offline. Test the separation with `sh tests/consumer.sh` and `sh tests/http-rejections.sh`.

These examples compare supported approaches within the development tree.

## Upgrading within 1.x

Pin the reviewed revision, save the old lock and repeat the application
tests before deploying. Compare escaped bytes, the first reported error,
fragment reuse and the exact boundary cases in [limits](limits.md).
See the [version policy](compatibility.md#the-1x-contract). If an upgrade
fails, restore the previous dependency and lock together while investigating.
For a security correction, follow the advisory's mitigation before reverting.
