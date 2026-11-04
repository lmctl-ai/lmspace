# Invocation envelope (0.1.4)

SDK: lmcode-cpp origin/main 93bddf1. Compiler: lmscript 0.2.460.
Public scripts use run_lmcode(p) and require(r.ok). No public bytecode export step.

cpp/main.cpp validates CLI and invocation metadata, loads every private input
against the embedded schema, then selects/runs/completes slots in order.
One SDK terminal frame reports success or the first failure. Exit 2 is CLI,
3 load/run (including memory budgets), 4 application/output. Host print goes to
stderr to preserve framing; other numerical diagnostics are unchanged.

Standalone --dry-run remains supported both before the execution flag and among
file arguments. A dry flag contradicting real invocation metadata is refused.
Dry metadata loads/verifies but executes no code. Schema/version/notices paths do
not consume invocation metadata or configure the execution memory budget.

tests/invocation.py runs sources through run_lmcode/lmcode_build, preserving the
actual host status. Test-only captures retain private inputs for byte-version,
schema-hash, memory-limit and standalone dry controls. The memory ulimit applies
only to the host, never the Node compiler. tests/protocol.py checks one frame,
ordered builders, stop-on-error, load-before-effects and real dry metadata.

Gallery programs pass numerical text through explicit build/examples/*-output.txt
files, read only after r.ok; result maps have no stdout field.
tests/example-data.py exercises 16 offline data handoffs without renderers.
The NASA kernel example and full images remain in the optional network/gallery gate.
The test harness explicitly discovers the built host schema before passive checks.
