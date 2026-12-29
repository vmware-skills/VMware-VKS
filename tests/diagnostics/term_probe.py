"""Diagnostic-only pytest plugin: stack dump before the existing20s stop timeout."""

from pathlib import Path
import json, signal, subprocess, time
import pytest

OUT = Path(__file__).parent / "term-full-diagnostic"


@pytest.fixture(autouse=True)
def capture_term_timeout(request, monkeypatch):
    if request.path.name != "test_stop_signal_runs_atexit.py":
        yield
        return
    original = subprocess.Popen

    class DiagnosticPopen(original):
        def __init__(self, args, *pos, **kwargs):
            self._term_capture = False
            if (
                isinstance(args, list)
                and len(args) > 2
                and "from vmware_vks.mcp_server import server" in args[2]
            ):
                args = list(args)
                args[2] = (
                    "import faulthandler,signal\nfaulthandler.register(signal.SIGUSR1, all_threads=True)\n"
                    + args[2]
                )
                self._term_capture = True
            super().__init__(args, *pos, **kwargs)

        def wait(self, timeout=None):
            if not self._term_capture or timeout != 20:
                return super().wait(timeout=timeout)
            started = time.monotonic()
            try:
                return super().wait(timeout=15)
            except subprocess.TimeoutExpired:
                OUT.mkdir(exist_ok=True)
                self.send_signal(signal.SIGUSR1)
                with (OUT / "stack-requests.jsonl").open("a", encoding="utf-8") as f:
                    f.write(
                        json.dumps(
                            {
                                "nodeid": request.node.nodeid,
                                "pid": self.pid,
                                "elapsed": time.monotonic() - started,
                            }
                        )
                        + "\n"
                    )
                # Keep the original total20s assertion; request a dump at15s.
                return super().wait(timeout=max(0, 20 - (time.monotonic() - started)))

    monkeypatch.setattr(subprocess, "Popen", DiagnosticPopen)
    yield


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if (
        item.path.name != "test_stop_signal_runs_atexit.py"
        or report.when != "call"
        or not report.failed
    ):
        return
    import datetime
    import re
    import shutil

    target = OUT / re.sub(r"[^a-zA-Z0-9_.-]", "_", item.nodeid)
    target.mkdir(parents=True, exist_ok=True)
    original = item.funcargs.get("tmp_path")
    if original is not None and Path(original).is_dir():
        shutil.copytree(original, target / "temporary-files", dirs_exist_ok=True)
    (target / "failure.json").write_text(
        json.dumps(
            {
                "nodeid": item.nodeid,
                "observed_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
                "original_directory": str(original),
                "longrepr": str(report.longrepr),
                "source_head": subprocess.check_output(
                    ["git", "rev-parse", "HEAD"], text=True
                , encoding="utf-8").strip(),
            },
            indent=2,
        )
        + "\n"
    , encoding="utf-8")
