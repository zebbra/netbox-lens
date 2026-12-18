"""Run inside the NetBox container, see test_snmp_timeout.py."""
import unittest
from unittest import mock

import django

django.setup()

from netbox_lens import views  # noqa: E402


def _member(name, master_name, master_ip=None):
    master = mock.Mock(primary_ip4_id=1 if master_ip else None)
    master.name = master_name
    if master_ip:
        master.primary_ip4.address.ip = master_ip
    device = mock.Mock()
    device.name = name
    device.virtual_chassis.master = master
    return device


class VcMemberOwnIpTest(unittest.TestCase):
    def _run(self, device, dns):
        with mock.patch.object(views, "_resolve_ipv4", side_effect=lambda n, timeout=3: dns.get(n, [])):
            return views._vc_member_has_own_ip(device)

    def test_ha_node_with_own_name(self):
        # FortiGate HA: p1h resolves to its own IP; the VIP placeholder (master) wrongly holds it
        dev = _member("fw-p1h", "fw-p0h", master_ip="172.17.139.34")
        self.assertTrue(self._run(dev, {"fw-p1h": ["172.17.139.34"], "fw-p0h": ["172.17.127.89"]}))

    def test_stack_member_without_dns(self):
        self.assertFalse(self._run(_member("sw-2", "sw"), {"sw": ["10.0.0.1"]}))

    def test_member_resolving_to_chassis_ip(self):
        self.assertFalse(self._run(_member("sw-2", "sw"), {"sw-2": ["10.0.0.1"], "sw": ["10.0.0.1"]}))

    def test_master_without_dns_falls_back_to_primary_ip(self):
        dev = _member("sw-2", "sw", master_ip="10.0.0.1")
        self.assertFalse(self._run(dev, {"sw-2": ["10.0.0.1"]}))
        self.assertTrue(self._run(dev, {"sw-2": ["10.0.0.2"]}))
