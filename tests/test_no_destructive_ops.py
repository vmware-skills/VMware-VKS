"""Safety boundary tests — destructive CLI commands must have confirm guards.

The guard lives in the CLI command layer (which owns the interactive
confirmation flow), not in ops/ — ops functions are also invoked by the
MCP server, where confirmation is the agent's responsibility (confirmed=
False preview gates) and a blocking prompt would hang the stdio transport.

History: this file originally asserted _double_confirm inside ops/ functions —
the wrong layer — so it failed permanently while telling us nothing.
Rewritten 2026-06-08 (family-wide pass; same fix as VMware-Aria/NSX).
"""
from __future__ import annotations

import ast
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent

DESTRUCTIVE_CLI_COMMANDS: list[tuple[str, str]] = [
    ("vmware_vks/cli.py", "namespace_delete"),
    ("vmware_vks/_cli_clusters.py", "tkc_delete"),
]

# Parameter names that would let a caller skip the interactive confirmation.
# The confirmation guard is the one safety layer the operator owns directly —
# policy and audit sit above it, but neither stops an unattended shell or CI
# job from deleting a namespace. A destructive command that grows one of these
# flags has re-introduced the bypass this suite exists to prevent.
CONFIRMATION_BYPASS_NAMES = {
    "force",
    "yes",
    "assume_yes",
    "skip_confirm",
    "no_confirm",
    "i_know_what_i_am_doing",
}


def _find_function(tree: ast.AST, func_name: str) -> ast.FunctionDef | ast.AsyncFunctionDef:
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == func_name:
            return node
    raise AssertionError(f"function {func_name} not found")


def _parameter_names(fn: ast.FunctionDef | ast.AsyncFunctionDef) -> set[str]:
    args = fn.args
    names = {a.arg for a in args.posonlyargs + args.args + args.kwonlyargs}
    if args.vararg:
        names.add(args.vararg.arg)
    if args.kwarg:
        names.add(args.kwarg.arg)
    return names


def _has_confirm_guard(file_path: Path, func_name: str) -> bool:
    tree = ast.parse(file_path.read_text(encoding="utf-8"))
    fn = _find_function(tree, func_name)
    return "_double_confirm" in ast.dump(fn)


CLI_MODULES = ["vmware_vks/cli.py", "vmware_vks/_cli_clusters.py"]

# Functions allowed to keep a ``--force`` parameter. ``init --force`` overwrites
# a local config file; it does not call a destructive VMware op, so the
# confirmation contract does not apply. Every other CLI function must not
# expose a confirmation-bypass parameter.
FORCE_ALLOWED = {
    "cmd_init": "overwrites the local config file; no VMware write, no confirmation prompt",
}


def _functions_with_bypass_parameters() -> list[str]:
    offenders: list[str] = []
    for rel_path in CLI_MODULES:
        path = REPO_ROOT / rel_path
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            if node.name in FORCE_ALLOWED:
                continue
            for param in sorted(_parameter_names(node) & CONFIRMATION_BYPASS_NAMES):
                offenders.append(f"{rel_path}:{node.name}:{param}")
    return offenders


def _confirm_call_is_unconditional(fn: ast.FunctionDef | ast.AsyncFunctionDef) -> bool:
    """True when every ``_double_confirm`` call is always evaluated.

    A guard that only runs on one branch (``if not force: _double_confirm()``)
    is the shape that hid this bypass: the function did call ``_double_confirm``,
    so a source-text check passed while ``--force`` went straight to the write.

    A call in an ``if`` *test* (``if not _double_confirm(...)``) is fine — that
    expression always runs; only the branch bodies/``else`` may be skipped.
    """
    calls: list[ast.Call] = []

    def walk(node: ast.AST, conditional: bool) -> None:
        if isinstance(node, ast.If):
            walk(node.test, conditional)          # the test always runs
            for stmt in node.body + node.orelse:  # branches may not
                walk(stmt, True)
            return
        if isinstance(node, ast.While):
            walk(node.test, conditional)
            for stmt in node.body + node.orelse:
                walk(stmt, True)
            return
        if isinstance(node, ast.IfExp):
            walk(node.test, conditional)
            walk(node.body, True)
            walk(node.orelse, True)
            return
        if isinstance(node, ast.Call):
            func = node.func
            name = func.id if isinstance(func, ast.Name) else getattr(func, "attr", "")
            if name == "_double_confirm":
                if conditional:
                    raise AssertionError(
                        "_double_confirm is called inside a conditional branch — "
                        "the confirmation must run on every destructive path"
                    )
                calls.append(node)
        for child in ast.iter_child_nodes(node):
            walk(child, conditional)

    walk(fn, False)
    return bool(calls)


@pytest.mark.unit
class TestDestructiveCliSafety:
    """Every destructive CLI command must include a confirm guard."""

    @pytest.mark.parametrize("rel_path,func_name", DESTRUCTIVE_CLI_COMMANDS)
    def test_has_confirm_guard(self, rel_path: str, func_name: str) -> None:
        path = REPO_ROOT / rel_path
        assert path.exists(), f"{path} not found"
        assert _has_confirm_guard(path, func_name), (
            f"{func_name} in {rel_path} lacks a _double_confirm safety guard"
        )

    @pytest.mark.parametrize("rel_path,func_name", DESTRUCTIVE_CLI_COMMANDS)
    def test_no_confirmation_bypass_option(self, rel_path: str, func_name: str) -> None:
        """No destructive command may grow a ``--force``/``--yes``-style bypass."""
        path = REPO_ROOT / rel_path
        tree = ast.parse(path.read_text(encoding="utf-8"))
        params = _parameter_names(_find_function(tree, func_name))
        bypass = params & CONFIRMATION_BYPASS_NAMES
        assert not bypass, (
            f"{func_name} in {rel_path} exposes confirmation-bypass parameter(s) "
            f"{sorted(bypass)}; destructive CLI commands must always prompt"
        )

    @pytest.mark.parametrize("rel_path,func_name", DESTRUCTIVE_CLI_COMMANDS)
    def test_confirm_guard_runs_unconditionally(self, rel_path: str, func_name: str) -> None:
        path = REPO_ROOT / rel_path
        tree = ast.parse(path.read_text(encoding="utf-8"))
        assert _confirm_call_is_unconditional(_find_function(tree, func_name)), (
            f"{func_name} in {rel_path} never calls _double_confirm on its main path"
        )

    def test_no_bypass_option_anywhere_in_the_cli(self) -> None:
        """Broad net: a new destructive command cannot quietly add --force/--yes."""
        offenders = _functions_with_bypass_parameters()
        assert not offenders, (
            "CLI functions expose confirmation-bypass parameters: "
            f"{offenders}. Only {sorted(FORCE_ALLOWED)} may use --force, and only "
            "for non-destructive local actions."
        )

    def test_gate_would_catch_the_removed_force_flag(self) -> None:
        """Self-check: feed the pre-fix shape to the gate and watch it fail.

        A gate that cannot reject the exact code it was written to forbid is
        decoration; this pins the two properties against an inline regression.
        """
        source = (
            "def namespace_delete(name, force: bool = False, target=None):\n"
            "    if not force:\n"
            "        _double_confirm(name, 'namespace')\n"
            "    return 'deleted'\n"
        )
        tree = ast.parse(source)
        fn = _find_function(tree, "namespace_delete")
        assert "force" in (_parameter_names(fn) & CONFIRMATION_BYPASS_NAMES)
        with pytest.raises(AssertionError, match="conditional branch"):
            _confirm_call_is_unconditional(fn)
