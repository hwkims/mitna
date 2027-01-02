#!/usr/bin/env python3
"""MITNA-2.0 Firewall & WAF Generator (15 targets x 4 profiles).
SPDX-License-Identifier: LicenseRef-MITNA-2.0
Repo: https://github.com/hwkims/mitna
"""
import argparse, csv, io, ipaddress, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "anthropic-cidrs.json"
DEFAULT_OUT = ROOT / "dist"

PROFILES = {
    "all": ["crawlers", "agentic_browser", "service_outbound", "service_inbound", "asn_prefixes"],
    "egress-only": ["crawlers", "agentic_browser", "service_outbound"],
    "crawlers-only": ["crawlers"],
    "agentic-only": ["crawlers", "agentic_browser"],
}

HEADER = (
    "MITNA-2.0 Firewall Rules (LicenseRef-MITNA-2.0)\n"
    "Canonical notice: https://hwkims.github.io/mitna/LICENSE\n"
    "Verify upstream ranges before production deploy."
)

def load_data(path: Path = DATA_FILE) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))

def collect_prefixes(data: dict, profile: str):
    v4_nets, v6_nets = [], []
    for cat in PROFILES[profile]:
        entry = data["categories"].get(cat, {})
        for cidr in entry.get("ipv4", []):
            v4_nets.append(ipaddress.ip_network(cidr if "/" in cidr else f"{cidr}/32", strict=False))
        for cidr in entry.get("ipv6", []):
            v6_nets.append(ipaddress.ip_network(cidr if "/" in cidr else f"{cidr}/128", strict=False))
    return (
        [str(n) for n in ipaddress.collapse_addresses(v4_nets)],
        [str(n) for n in ipaddress.collapse_addresses(v6_nets)],
    )

def comment_block(prefix: str, profile: str) -> str:
    lines = [f"{prefix} {ln}" for ln in HEADER.splitlines()]
    lines.append(f"{prefix} Profile: {profile}")
    return "\n".join(lines) + "\n\n"

def render_all(data: dict, profile: str) -> dict:
    v4, v6 = collect_prefixes(data, profile)
    both = v4 + v6
    out = {}

    # 1. Plain CIDR list
    out["ips.txt"] = comment_block("#", profile) + "\n".join(both) + "\n"

    # 2. nftables
    v4_elems = ",\n      ".join(v4)
    v6_elems = ",\n      ".join(v6)
    if v6:
        v6_set = (
            "  set anthropic_v6 {\n"
            "    type ipv6_addr; flags interval; auto-merge;\n"
            "    elements = {\n      " + v6_elems + "\n    }\n  }\n"
        )
    else:
        v6_set = "  set anthropic_v6 {\n    type ipv6_addr; flags interval;\n  }\n"

    out["anthropic.nft"] = (
        comment_block("#", profile)
        + "table inet mitna_anthropic {\n"
        + "  set anthropic_v4 {\n"
        + "    type ipv4_addr; flags interval; auto-merge;\n"
        + "    elements = {\n      " + v4_elems + "\n    }\n  }\n\n"
        + v6_set + "\n"
        + "  chain input {\n"
        + "    type filter hook input priority -10; policy accept;\n"
        + '    ip saddr @anthropic_v4 counter drop comment "MITNA-2.0 drop Anthropic v4"\n'
        + '    ip6 saddr @anthropic_v6 counter drop comment "MITNA-2.0 drop Anthropic v6"\n'
        + "  }\n}\n"
    )

    # 3. ipset
    lines = [comment_block("#", profile).rstrip(), "create mitna_anthropic_v4 hash:net family inet -exist", "flush mitna_anthropic_v4"]
    lines.extend(f"add mitna_anthropic_v4 {c} -exist" for c in v4)
    lines.extend(["create mitna_anthropic_v6 hash:net family inet6 -exist", "flush mitna_anthropic_v6"])
    lines.extend(f"add mitna_anthropic_v6 {c} -exist" for c in v6)
    out["anthropic.ipset"] = "\n".join(lines) + "\n"

    # 4 & 5. iptables-restore v4/v6
    for fname, cidrs in [("iptables-restore.v4", v4), ("iptables-restore.v6", v6)]:
        ipt = [comment_block("#", profile).rstrip(), "*filter", ":MITNA-ANTHROPIC - [0:0]"]
        ipt.extend(f"-A MITNA-ANTHROPIC -s {c} -j DROP" for c in cidrs)
        ipt.extend(["-I INPUT 1 -j MITNA-ANTHROPIC", "COMMIT"])
        out[fname] = "\n".join(ipt) + "\n"

    # 6. ufw-block.sh
    ufw = ["#!/usr/bin/env bash", "set -euo pipefail", comment_block("#", profile).rstrip()]
    ufw.extend(f"ufw deny from {c} to any comment 'MITNA-2.0'" for c in both)
    out["ufw-block.sh"] = "\n".join(ufw) + "\n"

    # 7. pf (macOS / BSD)
    out["pf-anthropic.conf"] = (
        comment_block("#", profile)
        + "table <mitna_anthropic> persist { \\\n"
        + ", \\\n".join(f"  {c}" for c in both)
        + "\n}\nblock drop in quick from <mitna_anthropic> to any\n"
    )

    # 8. Cloudflare WAF expression
    out["cloudflare-waf.txt"] = comment_block("#", profile) + "(ip.src in {" + " ".join(both) + "})\n"

    # 9. Cloudflare Custom List CSV
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    for c in both:
        w.writerow([c, f"MITNA-2.0 ({profile})"])
    out["cloudflare-list.csv"] = buf.getvalue()

    # 10. AWS WAF IPSet JSON
    out["aws-waf-ipset.json"] = json.dumps({
        "schema": "mitna-aws-waf-ipsets/v2",
        "profile": profile,
        "ipv4": {"Name": f"mitna-anthropic-{profile}-v4", "Scope": "REGIONAL", "IPAddressVersion": "IPV4", "Addresses": v4},
        "ipv6": {"Name": f"mitna-anthropic-{profile}-v6", "Scope": "REGIONAL", "IPAddressVersion": "IPV6", "Addresses": v6},
    }, indent=2) + "\n"

    # 11. Nginx deny
    out["nginx-deny.conf"] = comment_block("#", profile) + "\n".join(f"deny {c};" for c in both) + "\n"

    # 12. Apache Require not ip
    ap = [comment_block("#", profile).rstrip(), "<RequireAll>", "    Require all granted"]
    ap.extend(f"    Require not ip {c}" for c in both)
    ap.append("</RequireAll>")
    out["apache-deny.conf"] = "\n".join(ap) + "\n"

    # 13. Caddy matcher
    out["caddy-block.caddy"] = (
        comment_block("#", profile)
        + "@mitna_anthropic remote_ip " + " ".join(both) + "\n"
        + 'respond @mitna_anthropic "Access denied under LicenseRef-MITNA-2.0 (https://hwkims.github.io/mitna/LICENSE)" 451\n'
    )

    # 14. HAProxy ACL list
    out["haproxy-anthropic.lst"] = comment_block("#", profile) + "\n".join(both) + "\n"

    # 15. Docker DOCKER-USER iptables script
    dk = [
        "#!/usr/bin/env bash", "set -euo pipefail", comment_block("#", profile).rstrip(),
        "iptables -N MITNA-DOCKER 2>/dev/null || iptables -F MITNA-DOCKER",
        "ip6tables -N MITNA-DOCKER6 2>/dev/null || ip6tables -F MITNA-DOCKER6",
    ]
    dk.extend(f"iptables -A MITNA-DOCKER -s {c} -j DROP" for c in v4)
    dk.extend(f"ip6tables -A MITNA-DOCKER6 -s {c} -j DROP" for c in v6)
    dk.append("iptables -C DOCKER-USER -j MITNA-DOCKER 2>/dev/null || iptables -I DOCKER-USER 1 -j MITNA-DOCKER")
    dk.append("ip6tables -C DOCKER-USER -j MITNA-DOCKER6 2>/dev/null || ip6tables -I DOCKER-USER 1 -j MITNA-DOCKER6")
    out["docker-iptables.sh"] = "\n".join(dk) + "\n"

    return out

def main():
    p = argparse.ArgumentParser(description="Generate MITNA-2.0 firewall rules across 15 targets.")
    p.add_argument("--data", type=Path, default=DATA_FILE)
    p.add_argument("--out", type=Path, default=DEFAULT_OUT)
    p.add_argument("--profile", choices=list(PROFILES.keys()), default="all")
    args = p.parse_args()

    data = load_data(args.data)
    artifacts = render_all(data, args.profile)
    args.out.mkdir(parents=True, exist_ok=True)
    for name, content in artifacts.items():
        t = args.out / name
        t.write_text(content, encoding="utf-8", newline="\n")
        if name.endswith(".sh"):
            t.chmod(0o755)
    v4, v6 = collect_prefixes(data, args.profile)
    print(f"Generated {len(artifacts)} files in {args.out} (profile={args.profile}, ipv4={len(v4)}, ipv6={len(v6)})")

if __name__ == "__main__":
    main()
