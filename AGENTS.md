# AGENTS.md

lmspace is orbital mechanics for lmscript: N-body integration, Kepler, Lambert, Hohmann and SPICE frames in one executable. Sources are in `cpp/`, tests in `tests/`, examples in `examples/`, pins in `deps.lock` and `sdk.lock`.

## Relationships

```repo-map
repo: lmctl-ai/lmspace
depends_on: lmctl-ai/lmcode-cpp, lmctl-ai/lmdraw, lmctl-ai/lmplot
dependents: lmctl-ai/lmgallery
```

## Start here

Read [durable-memory/index.md](durable-memory/index.md) first. It lists the chapters (architecture, build and test, status, open items). Then read [README.md](README.md) for usage.

## Build and test

```sh
scripts/sync-deps.sh
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel 4
./test.sh     # needs python3 and lmscript (npm i -g @lmctl-ai/lmctl)
```

## Rules for agents

- Keep changes small and focused; match the style of the surrounding code.
- Run the repository's tests before committing; do not weaken or delete tests to make them pass.
- Do not commit secrets, credentials, tokens or build output.
- Do not edit generated files (schemas, signatures, indexes) by hand; regenerate them with the repository's scripts.
- Update the matching durable-memory chapter when behavior, build steps or status change.
- Do not change CI workflows unless that is the task. Never force-push.
