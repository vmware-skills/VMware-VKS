"""Guest export must not emit a known-invalid Supervisor token on vCenter 9.x."""

from types import SimpleNamespace
from unittest.mock import patch

import pytest

from vmware_vks.errors import VksApiError
from vmware_vks.ops.kubeconfig import (
    get_supervisor_kubeconfig_str,
    get_tkc_kubeconfig_str,
    write_kubeconfig,
)


def _si(version):
    return SimpleNamespace(
        content=SimpleNamespace(about=SimpleNamespace(version=version))
    )


@pytest.mark.parametrize("version", ["9", "9.0.0", "9.1.2", "9.1.2.0", "9.9.99"])
def test_known_nine_export_refuses_before_guest_token_build(version, tmp_path):
    destination = tmp_path / "existing-config"
    destination.write_text("keep-existing", encoding="utf-8")
    with patch("vmware_vks.ops.kubeconfig.build_tkc_kubeconfig") as build:
        with pytest.raises(VksApiError, match="kubectl vsphere login") as error:
            write_kubeconfig(_si(version), "guest", "namespace", destination)
    build.assert_not_called()
    assert destination.read_text(encoding="utf-8") == "keep-existing"
    assert list(tmp_path.iterdir()) == [destination]
    assert "--tanzu-kubernetes-cluster-name" in str(error.value)
    assert "--tanzu-kubernetes-cluster-namespace" in str(error.value)


@pytest.mark.parametrize(
    "version", ["8.0.2", "8.0.3", "7.0.3", "90.0.0", "19.1.2", "", None, "9.invalid"]
)
def test_other_or_unknown_version_keeps_existing_export_path(version):
    with patch(
        "vmware_vks.ops.kubeconfig.build_tkc_kubeconfig",
        return_value={"kind": "Config"},
    ) as build:
        assert "kind: Config" in get_tkc_kubeconfig_str(_si(version), "guest", "ns")
    build.assert_called_once()


def test_nine_supervisor_export_still_delegates():
    si = _si("9.1.2")
    with patch(
        "vmware_vks.k8s_connection.get_supervisor_kubeconfig_str",
        return_value="supervisor-config",
    ) as get:
        assert get_supervisor_kubeconfig_str(si, "ns") == "supervisor-config"
    get.assert_called_once_with(si, "ns")


def test_mcp_refusal_preserves_complete_guest_login_guidance(tmp_path):
    from vmware_vks.mcp_server import server

    destination = tmp_path / "existing-config"
    destination.write_text("keep-existing", encoding="utf-8")
    with (
        patch.object(server, "_get_si", return_value=_si("9.1.2")),
        patch("vmware_vks.ops.kubeconfig.build_tkc_kubeconfig") as build,
    ):
        result = server.issue_tkc_kubeconfig(
            name="guest", namespace="ns", target="lab", output_path=str(destination)
        )
    error = result["error"]
    assert "kubectl vsphere login" in error
    assert "--tanzu-kubernetes-cluster-name <cluster>" in error
    assert "--tanzu-kubernetes-cluster-namespace <namespace>" in error
    assert len(error) <= 300
    build.assert_not_called()
    assert destination.read_text(encoding="utf-8") == "keep-existing"
