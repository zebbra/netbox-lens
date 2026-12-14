import unittest

from netbox_lens.backends.netdisco import _aci_fields


class AciFieldsTest(unittest.TestCase):
    CF = {"APIC": "10.219.12.60", "topSystem_dn": "topology/pod-1/node-101/sys",
          "topSystem_role": "leaf"}

    def test_object(self):
        self.assertEqual(_aci_fields(self.CF),
                         {"role": "leaf", "apic": "10.219.12.60", "pod": "1", "node": "101"})

    def test_json_string(self):
        import json
        self.assertEqual(_aci_fields(json.dumps(self.CF))["node"], "101")

    def test_not_in_a_fabric(self):
        for cf in (None, {}, "", "not json", {"other": 1}, []):
            self.assertIsNone(_aci_fields(cf))

    def test_odd_dn(self):
        self.assertEqual(_aci_fields({"topSystem_dn": "x", "topSystem_role": "controller"}),
                         {"role": "controller", "apic": None, "pod": None, "node": None})


if __name__ == "__main__":
    unittest.main()
