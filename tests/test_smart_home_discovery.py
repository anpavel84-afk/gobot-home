import importlib.util
import ipaddress
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location('smart_home_discover',
    Path(__file__).resolve().parents[1] / 'tools/smart_home_discover.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
LAN = ipaddress.IPv4Network('192.168.9.0/24')


def test_miio_discovery_never_exposes_token_or_claims_model():
    marker = b'private_token_12'
    result = m.parse_reply(b'!1' + b'\0' * 14 + marker + b'\0', '192.168.9.3', LAN, 'miio')
    assert result == {'protocol': 'miio', 'ip': '192.168.9.3', 'model_confirmed': False}
    assert marker.decode() not in str(result)


@pytest.mark.parametrize('source', ['8.8.8.8', '192.168.9.255', '192.168.9.0', 'not-an-ip'])
def test_foreign_or_non_device_source_is_ignored(source):
    assert m.parse_reply(b'!1' + b'\0' * 30, source, LAN, 'miio') is None


def test_yeelight_reply_cannot_inject_url_or_secret_into_inventory():
    packet = b'HTTP/1.1 200 OK\r\nLocation: yeelight://192.168.9.3:55443\r\nmodel: color\r\nsecret: hidden\r\n'
    assert m.parse_reply(packet, '192.168.9.3', LAN, 'yeelight') == {
        'protocol': 'yeelight', 'ip': '192.168.9.3', 'model_confirmed': False, 'model': 'color'}
    assert m.parse_reply(packet.replace(b'yeelight://', b'http://'), '192.168.9.3', LAN, 'yeelight') is None


@pytest.mark.parametrize('interface,network', [('0.0.0.0','0.0.0.0/0'),
    ('127.0.0.1','127.0.0.0/24'), ('192.168.9.3','192.168.0.0/16')])
def test_unbounded_or_wrong_interface_is_rejected_without_network(monkeypatch, interface, network):
    monkeypatch.setattr(m.socket, 'socket', lambda *a: pytest.fail('socket must not be opened'))
    with pytest.raises(ValueError):
        m.discover(interface, network)
