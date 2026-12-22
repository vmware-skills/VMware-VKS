"""Tests for harbor ops."""
from unittest.mock import MagicMock, patch
import pytest
from vmware_vks.ops.harbor import get_harbor_info


def _mock_si():
    si = MagicMock()
    si.content.about.version = "8.0.2"
    si._stub.host = "vcenter.example.com:443"
    si.content.sessionManager.currentSession.key = "session-123"
    return si


def test_get_harbor_info_returns_dict():
    si = _mock_si()

    def fake_get(si_arg, path):
        if path == "/vcenter/content/registries/harbor":
            return [
                {
                    "cluster": "domain-c8",
                    "registry": "harbor-1",
                    "version": "v2.7.1",
                    "ui_access_url": "https://harbor.example.com",
                }
            ]
        if path == "/vcenter/content/registries/harbor/harbor-1":
            return {
                "health": {"status": "HEALTHY"},
                "storage": [{"policy": "p-1", "capacity": 4096, "used": 1024}],
            }
        raise AssertionError(f"unexpected path {path}")

    with patch("vmware_vks.ops.harbor._rest_get", side_effect=fake_get):
        result = get_harbor_info(si)

    assert isinstance(result, dict)
    assert "registries" in result
    assert len(result["registries"]) == 1
    assert result["registries"][0]["id"] == "harbor-1"
    assert result["registries"][0]["cluster"] == "domain-c8"
    assert result["registries"][0]["version"] == "v2.7.1"
    assert result["registries"][0]["url"] == "https://harbor.example.com"
    assert result["registries"][0]["storage_used_mb"] == 1024
    assert result["registries"][0]["status"] == "HEALTHY"


def test_get_harbor_info_not_configured():
    si = _mock_si()
    with patch("vmware_vks.ops.harbor._rest_get") as mock_get:
        mock_get.side_effect = Exception("404 Not Found")
        result = get_harbor_info(si)

    assert isinstance(result, dict)
    assert "error" in result
    assert "404" in result["error"]
    assert "hint" in result


@pytest.mark.parametrize(
    "payload,expected_exit",
    [
        ({"error": "registry removed", "hint": "Use Supervisor Services"}, 1),
        ({"error": "404 Not Found", "hint": "Harbor may not be enabled"}, 1),
        ({"registries": []}, 0),
    ],
)
def test_harbor_cli_exit_matches_reported_result(payload, expected_exit):
    import json
    from typer.testing import CliRunner
    from vmware_vks.cli import app

    with patch("vmware_vks.cli._get_si", return_value=_mock_si()), patch(
        "vmware_vks.ops.harbor.get_harbor_info", return_value=payload
    ):
        result = CliRunner().invoke(app, ["harbor"])
    assert json.loads(result.stdout) == payload
    assert result.exit_code == expected_exit


def test_removed_registry_cli_preserves_guidance_and_records_failed_audit(tmp_path, monkeypatch):
    import json
    import sqlite3
    from typer.testing import CliRunner
    from vmware_policy.audit import reset_engine
    from vmware_vks.cli import app

    monkeypatch.setenv("OPS_HOME", str(tmp_path))
    reset_engine()
    message = "Image registry support is removed as of vSphere 9.0.0.0."
    try:
        with patch("vmware_vks.cli._get_si", return_value=_mock_si()), patch(
            "vmware_vks.ops.harbor._rest_get", side_effect=RuntimeError(message)
        ):
            result = CliRunner().invoke(app, ["harbor"])
        assert result.exit_code == 1
        payload = json.loads(result.stdout)
        assert payload["error"] == message
        assert "com.vmware.vcenter.namespacemanagement.supervisorservices" in payload["hint"]
        with sqlite3.connect(tmp_path / "audit.db") as db:
            rows = db.execute(
                "SELECT status FROM audit_log WHERE tool = 'get_harbor_info'"
            ).fetchall()
        assert rows == [("error",)]
    finally:
        reset_engine()
