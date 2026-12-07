"""Run inside the NetBox container, see test_snmp_timeout.py."""
import unittest
from unittest import mock

import django

django.setup()

from netbox_lens.backends import netdisco  # noqa: E402
from netbox_lens import template_content as tc  # noqa: E402


class RenumberJobTest(unittest.TestCase):
    def test_job_payload(self):
        b = netdisco.NetdiscoBackend({"url": "http://nd", "admin_token": "t"})
        resp = mock.Mock(status_code=200, content=b"x", headers={})
        resp.json.return_value = {"success": True}
        with mock.patch.object(b, "_admin_token", return_value="t"), \
                mock.patch.object(netdisco.requests, "post", return_value=resp) as post:
            ok, msg = b.trigger_renumber("172.18.146.113", "172.18.163.177")
        self.assertTrue(ok)
        self.assertEqual(post.call_args.kwargs["json"],
                         [{"action": "renumber", "device": "172.18.146.113", "extra": "172.18.163.177"}])
        self.assertIn("172.18.146.113 → 172.18.163.177", msg)


class RenumberTargetTest(unittest.TestCase):
    def _target(self, holder_pk, device_pk=5):
        device = mock.Mock(pk=device_pk)
        device.primary_ip4.address.ip = "172.18.163.177"
        b = mock.Mock(label="Netdisco")
        b.device_summary.return_value = {}
        b.ip_holder.return_value = {"name": "lmtmit-wed1.nms.admin.ch", "ip": "172.18.146.113"}
        nb = mock.Mock(pk=holder_pk)
        with mock.patch.object(tc, "get_backends", return_value=[b]), \
                mock.patch.object(tc, "NbDevice") as nbd:
            nbd.objects.filter.return_value.first.return_value = nb
            return tc.device_renumber_target(device)

    def test_same_device_is_a_target(self):
        self.assertEqual(self._target(5)["ip"], "172.18.146.113")

    def test_cluster_member_is_not(self):
        self.assertIsNone(self._target(7))


if __name__ == "__main__":
    unittest.main()
