"""Keep the server's vSphere 9 removal finding separate from absent configuration."""
from unittest.mock import patch
import pytest
from vmware_vks.ops.harbor import get_harbor_info


@pytest.mark.parametrize('detail', [
    'REST GET failed (500): Image registry support is removed as of vSphere 9.0.0.0. '
    'Please use the vAPI "com vmware vcenter namespacemanagement supervisorservices" '
    'to use Harbor as a Supervisor Service.',
])
def test_removed_embedded_registry_has_service_guidance(detail):
    with patch('vmware_vks.ops.harbor._rest_get', side_effect=RuntimeError(detail)) as get:
        out = get_harbor_info(object())
    assert out['error'] == detail
    assert 'Supervisor Service' in out['hint']
    assert 'removed' in out['hint']
    assert 'not be enabled' not in out['hint']
    assert get.call_count == 1


def test_unrelated_error_is_not_classified_as_feature_removal():
    with patch('vmware_vks.ops.harbor._rest_get', side_effect=RuntimeError('HTTP 500 unavailable')):
        out = get_harbor_info(object())
    assert out['error'] == 'HTTP 500 unavailable'
    assert 'removed' not in out['hint']


def test_existing_registry_response_stays_supported():
    with patch('vmware_vks.ops.harbor._rest_get', return_value=[]):
        assert get_harbor_info(object()) == {'registries': []}
