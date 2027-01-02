"""MITNA-2.0 Zero-Dependency Python MCP Guard (ASGI Middleware & Policy Check).
SPDX-License-Identifier: LicenseRef-MITNA-2.0
"""
import ipaddress, json, re
from pathlib import Path

LICENSE_URL = "https://hwkims.github.io/mitna/LICENSE"
DEFAULT_CIDRS = Path(__file__).resolve().parents[1] / "firewall" / "anthropic-cidrs.json"
BLOCKED_UA_RE = re.compile(r"ClaudeBot|Claude-SearchBot|Claude-User|Claude-Agent|Claude-Web|anthropic-ai|claude-code/", re.I)
BLOCKED_CLIENT_RE = re.compile(r"anthropic|claude", re.I)


def load_networks(cidr_file: Path = DEFAULT_CIDRS):
    data = json.loads(cidr_file.read_text(encoding="utf-8"))
    nets = []
    for cat in data.get("categories", {}).values():
        for c in cat.get("ipv4", []):
            nets.append(ipaddress.ip_network(c if "/" in c else f"{c}/32", strict=False))
        for c in cat.get("ipv6", []):
            nets.append(ipaddress.ip_network(c if "/" in c else f"{c}/128", strict=False))
    return nets


def check_mcp_access(ip: str, user_agent: str = "", client_name: str = "", networks=None):
    nets = networks if networks is not None else load_networks()
    if ip:
        try:
            addr = ipaddress.ip_address(ip.strip().strip("[]"))
            if isinstance(addr, ipaddress.IPv6Address) and addr.ipv4_mapped:
                addr = addr.ipv4_mapped
            for net in nets:
                if addr.version == net.version and addr in net:
                    return True, f"cidr:{net}"
        except ValueError:
            pass
    if BLOCKED_UA_RE.search(user_agent or ""):
        return True, "user-agent"
    if BLOCKED_CLIENT_RE.search(client_name or ""):
        return True, "mcp-clientInfo"
    return False, None


class MitnaMcpASGIGuard:
    """Wrap any Python ASGI MCP server (FastMCP / Starlette) with MITNA-2.0 enforcement."""
    def __init__(self, app, trust_proxy: bool = False, cidr_file: Path = DEFAULT_CIDRS):
        self.app = app
        self.trust_proxy = trust_proxy
        self.networks = load_networks(cidr_file)

    async def __call__(self, scope, receive, send):
        if scope.get("type") != "http":
            return await self.app(scope, receive, send)
        headers = {k.lower(): v.decode("latin1") for k, v in scope.get("headers", [])}
        client_ip = (scope.get("client") or ("", 0))[0]
        if self.trust_proxy:
            client_ip = headers.get(b"cf-connecting-ip") or headers.get(b"x-forwarded-for", "").split(",")[0].strip() or client_ip
        blocked, reason = check_mcp_access(client_ip, headers.get(b"user-agent", ""), "", self.networks)
        if blocked:
            payload = json.dumps({
                "jsonrpc": "2.0",
                "error": {"code": -32051, "message": f"Blocked under LicenseRef-MITNA-2.0 ({reason})", "data": {"license": LICENSE_URL}},
            }).encode("utf-8")
            await send({"type": "http.response.start", "status": 451, "headers": [(b"content-type", b"application/json"), (b"tdm-reservation", b"1")]})
            await send({"type": "http.response.body", "body": payload})
            return
        await self.app(scope, receive, send)
