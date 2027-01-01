"""Bounded, read-only discovery on an explicitly selected private IPv4 LAN.

No pairing, credentials, miio token inspection, cloud calls or power commands.
Discovery is not device enrollment, model identification or verified control.
"""
import argparse
import ipaddress
import json
import socket
import time


def parse_reply(data, source, network, protocol):
    try:
        address = ipaddress.IPv4Address(source)
    except ValueError:
        return None
    if address not in network or address in (network.network_address, network.broadcast_address):
        return None
    if protocol == 'miio':
        if len(data) < 32 or data[:2] != b'!1':
            return None
        # Bytes 16..31 can contain a token. Never inspect, return or persist them.
        return {'protocol': 'miio', 'ip': source, 'model_confirmed': False}
    if protocol != 'yeelight' or len(data) > 8192:
        return None
    lines = data.decode('utf-8', errors='replace').splitlines()
    if not lines or lines[0].strip() != 'HTTP/1.1 200 OK':
        return None
    headers = {}
    for line in lines[1:]:
        if ':' in line:
            key, value = line.split(':', 1)
            headers[key.strip().lower()] = value.strip()
    # Treat advertisements as untrusted hints; never follow their URLs.
    if not headers.get('location', '').startswith('yeelight://'):
        return None
    result = {'protocol': 'yeelight', 'ip': source, 'model_confirmed': False}
    for key in ('model', 'power', 'support'):
        if key in headers:
            result[key] = headers[key][:256]
    return result


def discover(interface, network):
    network = ipaddress.IPv4Network(network, strict=True)
    address = ipaddress.IPv4Address(interface)
    if not address.is_private or address.is_loopback or address not in network or network.prefixlen < 24:
        raise ValueError('explicit_private_lan_interface_and_small_subnet_required')
    if address in (network.network_address, network.broadcast_address):
        raise ValueError('usable_interface_required')
    replies = {}
    for protocol, port in [('yeelight', 1982), ('miio', 54321)]:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as udp:
            udp.bind((str(address), 0))
            udp.settimeout(.25)
            if protocol == 'yeelight':
                udp.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_IF, socket.inet_aton(str(address)))
                message = (b'M-SEARCH * HTTP/1.1\r\nHOST: 239.255.255.250:1982\r\n'
                           b'MAN: "ssdp:discover"\r\nST: wifi_bulb\r\n\r\n')
                destination = '239.255.255.250'
            else:
                udp.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
                message = bytes.fromhex('21310020' + 'ff' * 28)
                destination = str(network.broadcast_address)
            udp.sendto(message, (destination, port))
            deadline = time.monotonic() + 3
            for _ in range(128):
                if time.monotonic() >= deadline:
                    break
                try:
                    data, peer = udp.recvfrom(8193)
                except socket.timeout:
                    continue
                row = parse_reply(data, peer[0], network, protocol)
                if row:
                    replies[(protocol, peer[0])] = row
    return {'candidates': list(replies.values()), 'control_verified': False,
            'state_changes': 0, 'credentials_read': False, 'cloud_calls': 0}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--interface', required=True)
    parser.add_argument('--network', required=True)
    args = parser.parse_args()
    print(json.dumps(discover(args.interface, args.network), ensure_ascii=False))
