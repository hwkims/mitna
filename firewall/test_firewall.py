# SPDX-License-Identifier: LicenseRef-MITNA-2.0
# Copyright (c) 2027 hwkims — https://hwkims.github.io/mitna/LICENSE
import ipaddress, json, unittest
import generate

class TestMitnaFirewall(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = generate.load_data()

    def test_all_cidrs_valid(self):
        for cat, entry in self.data["categories"].items():
            for cidr in entry.get("ipv4", []):
                net = ipaddress.ip_network(cidr if "/" in cidr else f"{cidr}/32", strict=False)
                self.assertEqual(net.version, 4, f"Bad v4 in {cat}: {cidr}")
            for cidr in entry.get("ipv6", []):
                net = ipaddress.ip_network(cidr if "/" in cidr else f"{cidr}/128", strict=False)
                self.assertEqual(net.version, 6, f"Bad v6 in {cat}: {cidr}")

    def test_all_profiles_render_15_targets(self):
        for profile in generate.PROFILES:
            out = generate.render_all(self.data, profile)
            self.assertEqual(len(out), 15, f"Expected 15 targets for {profile}")
            aws = json.loads(out["aws-waf-ipset.json"])
            self.assertGreater(len(aws["ipv4"]["Addresses"]), 0)
            self.assertIn("451", out["caddy-block.caddy"])
            self.assertIn("DOCKER-USER", out["docker-iptables.sh"])

if __name__ == "__main__":
    unittest.main()
