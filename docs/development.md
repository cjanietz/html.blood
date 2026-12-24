# Development

## Toolchain

Use Blood 0.0.20 with its matching `std-store` directory beside the compiler,
Clang 16 or newer and a POSIX shell. Put the compiler directory on `PATH`.
The [CI workflow](../.github/workflows/ci.yml) shows how to download and
verify the macOS Apple Silicon archive. Run `blood -V` and `clang --version`
to check your installation.

## Offline checks

From the repository root, run `sh tests/verify.sh`. With the toolchain
installed, this requires no network access, package fetch, Node.js or OpenSpec.
To isolate a failure, run the individual checks in order.

```sh
blood check
blood lint
blood test
blood test --release
sh tests/consumer.sh
```

Expect one passing package test in each build and one passing client test.
A cached result can report `executed=0` with `passed=1`. The client script
copies the library into a temporary workspace beside a client with `caps: []`
and runs the [version example](../examples/basic.blood.example).

Pull requests and pushes to `main` run the shared verification script.
The weekly workflow also runs these commands.

```sh
blood test --asan
blood test --ubsan
```

## Local OpenSpec exclusions

Git keeps the planning workspace and generated integrations private to this
checkout through `.git/info/exclude`. A fresh clone does not inherit these
rules. If you use OpenSpec, run this from the repository root before staging
files. Repeating it preserves existing rules and skips duplicates.

```sh
exclude=$(git rev-parse --git-path info/exclude)
mkdir -p "$(dirname "$exclude")"
touch "$exclude"
while IFS= read -r rule; do
    grep -Fqx "$rule" "$exclude" || printf '%s\n' "$rule" >> "$exclude"
done <<'RULES'
/openspec/
/.openspec/
/.agents/skills/openspec-*/
/.codex/skills/openspec-*/
/.claude/skills/openspec-*/
/.claude/commands/opsx/
/.github/prompts/opsx-*
RULES
```

Run `git check-ignore -v openspec/config.yaml` to confirm that the local
exclude file supplies the rule. Check `git status --short` before committing.
Exclusions do not remove files already in the index.
