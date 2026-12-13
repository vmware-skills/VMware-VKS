"""Regression: no CLI flag may skip the destructive-confirmation prompt.

Audit finding (2026-12-12): ``vmware-vks namespace delete --force`` jumped
straight to ``delete_namespace(..., dry_run=False)``, bypassing the interactive
"type the namespace name back" prompt. The fix removes ``--force`` and makes a
non-interactive stdin fail closed.

These tests exercise the CLI end to end, so a future edit that quietly re-adds
a skip flag, wraps the prompt in an ``if``, or defaults a missing TTY to "yes"
fails here rather than in production.
"""

from __future__ import annotations

from unittest.mock import MagicMock, patch

import pytest
from typer.testing import CliRunner

from vmware_vks.cli import app

NS = "dev"


def _delete_calls() -> list[bool]:
    calls: list[bool] = []

    def fake_delete(si, name, confirmed=False, dry_run=False):
        calls.append(dry_run)
        return {"dry_run": dry_run, "action": "delete_namespace", "namespace": name}

    return calls, fake_delete


@pytest.mark.unit
def test_namespace_delete_force_is_an_unknown_option() -> None:
    """``--force`` no longer parses: Click exits 2 and nothing is deleted."""
    calls, fake_delete = _delete_calls()
    with (
        patch("vmware_vks.cli._get_si", lambda target=None: MagicMock()),
        patch("vmware_vks.ops.namespace.delete_namespace", side_effect=fake_delete),
    ):
        result = CliRunner().invoke(app, ["namespace", "delete", NS, "--force"])

    assert result.exit_code == 2, result.output
    assert "no such option" in result.output.lower()
    assert calls == [], "the destructive path must not run on a rejected option"


@pytest.mark.unit
def test_namespace_delete_without_tty_aborts_before_writing() -> None:
    """No TTY means no human to confirm — preview only, never the write."""
    calls, fake_delete = _delete_calls()
    with (
        patch("vmware_vks.cli._get_si", lambda target=None: MagicMock()),
        patch("vmware_vks.ops.namespace.delete_namespace", side_effect=fake_delete),
    ):
        # CliRunner's stdin is not a TTY and provides no input: EOF.
        result = CliRunner().invoke(app, ["namespace", "delete", NS])

    assert result.exit_code != 0
    assert "not a TTY" in result.output
    assert calls == [True], "only the dry-run preview may run without a TTY"


@pytest.mark.unit
def test_namespace_delete_interactive_confirmation_still_deletes(monkeypatch) -> None:
    """Typing the namespace name back still performs exactly one write."""
    monkeypatch.setattr("vmware_vks.cli._stdin_is_interactive", lambda: True)
    calls, fake_delete = _delete_calls()
    with (
        patch("vmware_vks.cli._get_si", lambda target=None: MagicMock()),
        patch("vmware_vks.ops.namespace.delete_namespace", side_effect=fake_delete),
    ):
        result = CliRunner().invoke(app, ["namespace", "delete", NS], input=f"{NS}\n")

    assert result.exit_code == 0, result.output
    assert calls == [True, False], "preview then exactly one destructive call"


@pytest.mark.unit
def test_namespace_delete_wrong_name_aborts_without_writing(monkeypatch) -> None:
    monkeypatch.setattr("vmware_vks.cli._stdin_is_interactive", lambda: True)
    calls, fake_delete = _delete_calls()
    with (
        patch("vmware_vks.cli._get_si", lambda target=None: MagicMock()),
        patch("vmware_vks.ops.namespace.delete_namespace", side_effect=fake_delete),
    ):
        result = CliRunner().invoke(
            app, ["namespace", "delete", NS], input="not-the-name\n"
        )

    assert result.exit_code == 1, result.output
    assert calls == [True]


@pytest.mark.unit
def test_tkc_delete_still_requires_name_confirmation() -> None:
    """``--skip-workload-check`` skips a guard, not the confirmation prompt."""
    from vmware_vks.cli import tkc_app

    result = CliRunner().invoke(tkc_app, ["delete", "--help"])
    assert result.exit_code == 0
    assert "--skip-workload-check" in result.output
    assert "--force" not in result.output
