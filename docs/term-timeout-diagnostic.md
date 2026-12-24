# Retained TERM20s failure: optional POSIX capture

The original full regression on macOS arm64/Python3.13.12 had724 passes,1 TERM failure and15 deselections. `test_stop_signals_run_atexit_on_the_real_server[term]` exceeded its existing20-second deadline. The retained traceback is the parent's subprocess.wait timeout, not a child stack. Original stderr was empty; the temporary directory was later removed, so its callback marker is unknown. A later instrumented full725-pass run produced no timeout stack and did not identify the cause.

The recorded source binder is0a7364ce247e1a6d1e001b7a1286194c9296986c. The stop-function AST is unchanged in subsequently delivered3.8.1 source. Recorded diagnostic dependencies include mcp1.30.0, anyio4.15.1 and Policy1.26.0. Inspection of the pre-created logout worker, request/completion Events, bounded callback wait and exit path has not established which child thread blocked. No product shutdown logic changes here. TERM-specific fix/closure stays blocked on the missing child stack; prior releases/backend results retain their own scope.

## Execute only with the next otherwise-needed full regression

Requires POSIX SIGUSR1; this is not a Windows acceptance entry. Prepare the isolated repository/venv with the existing `make test-setup` first. The execution below installs nothing and retains the original20-second stop assertion. Copy the optional plugin into a **new private directory each run**; it writes beside its copy, so reusing an old directory can overwrite a same-node snapshot. Do not loop to obtain green results.

```sh
D=$(mktemp -d "${TMPDIR:-/tmp}/vks-term-capture.XXXXXX")
cp tests/diagnostics/term_probe.py "$D/term_probe.py"
git rev-parse HEAD > "$D/source-head.txt"
git status --short > "$D/source-status.txt"
uv run --no-sync python -c 'import datetime,platform,sys; print(datetime.datetime.now(datetime.timezone.utc).isoformat(), platform.platform(), sys.version, sys.executable)' > "$D/runtime-start.txt"
uv pip freeze --python .venv/bin/python > "$D/dependencies.txt"
if PYTHONPATH="$D" uv run --no-sync python -m pytest -p term_probe -q -m 'not lab and not capability' --junitxml="$D/results.xml" > "$D/run.log" 2>&1; then
    RESULT=0
else
    RESULT=$?
fi
printf '%s\n' "$RESULT" > "$D/exit.txt"
uv run --no-sync python -c 'import datetime; print(datetime.datetime.now(datetime.timezone.utc).isoformat())' > "$D/runtime-end.txt"
```

The plugin registers native all-thread faulthandler output only in the existing signal-test subprocess. If the wait has not completed at15seconds it requests SIGUSR1 and retains the remaining original budget. On failure, it copies the owned temporary stderr/callback files before pytest removes them. It records nodeid/source/UTC/failure text; stack-requests.jsonl records PID/request elapsed time. Other tests keep their behavior.

The outstanding failure is tracked in [Issue72](https://github.com/vmware-skills/VMware-VKS/issues/72).

## Missing failure material

Retain full log/XML/actual exit, UTC start/end and exact source/runtime/dependencies. If the timeout recurs, retain the child all-thread15s stack, stderr, callback existence **before temporary cleanup**, request PID/timing and test cleanup/termination result. Distinguish timeout-before-cleanup from later SIGKILL cleanup status. This plugin does not claim a complete independent OS-process-state trace. A process that exits before a dump or a failed dump request is recorded as such, not inferred to have a stack.

Raw evidence stays on the approved host; sanitize paths/identifiers and sensitive text before posting. No backend credentials/configuration are required. If an otherwise-needed run does not reproduce it, record that result and stop extra repetition. Source inspection alone is insufficient to choose a product patch.

[中文](term-timeout-diagnostic-CN.md)
