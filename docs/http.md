# Optional Blood HTTP adapter

Use the [Blood 0.0.26 shell](development.md#toolchain) with its matching standard store, Clang 16+, Python 3.9+
and a POSIX shell. Use one checkout for the renderer and adapter. From its
root run the following commands in order.

```sh
sh tests/consumer.sh
sh tests/http.sh fetch
sh tests/http.sh test
```

The first command needs no HTTP packages. Fetch checks the
[fixture lock](../tests/http/package.lock) and manifests before acquisition.
Use the same private session for the offline test. Its HTTP cache under
`BLOOD_CACHE_DIR/graphs` includes the release, platform and lock digest.
Git is disabled during offline lock verification, so missing receipts or
contents cannot be repaired from a local mirror. Refresh a failed
preparation with `sh tests/http.sh fetch` in a new session. Keep
the lock unchanged during ordinary checks. Tests use loopback only.

To review a dependency change, stage copies of the three manifests and
workspace file, run `blood pkg update --dry-run` and generate a lock in that
disposable workspace. Compare every origin, revision, path, grant and
content hash before updating the [reviewed inputs](../tests/packages.py).
Then run `sh tests/http.sh lock` to regenerate the reviewed HTTP fixture.
This explicit command checks the manifests, resolved bytes and offline
replay before writing. Run fetch again in a fresh session.

## Workspace permissions

The [client manifest](../tests/http/package.blood.example) and
[workspace grants](../tests/http/workspace.blood.example) are the tested
templates. Copy root Blood files into the html_dsl member, http/*.blood
into html_dsl_http and application files into client. Use the same revision
for both members and put the fixture lock at the workspace root.

| Edge | Capabilities |
| --- | --- |
| Client and adapter to html_dsl | None |
| Client, adapter and native http to native html | None |
| Client to html_dsl_http | Clock, Fs, Net, Process, Random, Scheduler |
| Client and adapter to native http | Clock, Fs, Net, Process, Random, Scheduler |
| http to schedule | Clock |
| http to tls | Fs |
| http to tls.io | Fs, Net |

The compiler checks package edges even for an in-memory response. A
missing Clock grant on the direct HTTP or adapter edge prevents the
client from running. Missing schedule authorization prevents resolution.
Keep the listener and request handling in the application.

## Installation evidence

Blood 0.0.20 installed the root package from a disposable local Git
repository at a pinned revision as the sole dependency, `html_dsl`
at development version 0.1.0. The independent homepage test passed and the offline lock matched.
For 2.1.0 use the [reviewed checkout](installation.md#install-from-github)
for both workspace members. Run the same preparation and tests above.
Check success and safe error responses, then run `sh tests/http-rejections.sh`
and `sh tests/htmx-http.sh` to verify permissions and teardown.

On Blood 0.0.20 selecting `--path=http` separately failed. With local transitive Git
dependencies enabled only for the disposable probe, Blood requested
a root workspace. A second disposable probe naming both members then
reported that the workspace dependency html_dsl must resolve to a
subdirectory inside the fetched repository. The core is at the root.
Blood 0.0.25 also rejected `--path=http` at a pinned 2.0.0 rehearsal
revision. It required a root workspace both when selecting the adapter
alone and after installing the matching core.

Use the workspace layout above. The [workspace helper](../tests/http/workspace.sh)
shows the exact copies. No local-Git override is needed to run it.

See [responses](http-responses.md), [errors](http-errors.md) and
[the runnable server](http-server.md).
