#!/usr/bin/env node
// SPDX-License-Identifier: LicenseRef-MITNA-2.0
// MITNA-2.0 Zero-Dependency MCP Reverse Proxy & SDK Guard (Node >= 20)
// Blocks Anthropic IP CIDRs, Anthropic User-Agents, and Anthropic MCP clientInfo.
// Proxy headers (X-Forwarded-For / CF-Connecting-IP) are IGNORED unless --trust-proxy is set.

import http from "node:http";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const DEFAULT_CIDR_PATH = path.resolve(__dirname, "../firewall/anthropic-cidrs.json");

const LICENSE_URL = "https://hwkims.github.io/mitna/LICENSE";
const BLOCKED_UA_RE = /ClaudeBot|Claude-SearchBot|Claude-User|Claude-Agent|Claude-Web|anthropic-ai|claude-code\//i;
const BLOCKED_CLIENT_RE = /anthropic|claude/i;

function parseIPv4(ip) {
  const p = ip.trim().split(".");
  if (p.length !== 4) return null;
  let out = 0n;
  for (const seg of p) {
    if (!/^\d{1,3}$/.test(seg)) return null;
    const n = Number(seg);
    if (n > 255) return null;
    out = (out << 8n) | BigInt(n);
  }
  return out;
}

function parseIPv6(input) {
  let ip = input.trim().toLowerCase();
  if (!ip.includes(":")) return null;
  const z = ip.indexOf("%");
  if (z !== -1) ip = ip.slice(0, z);
  const lastColon = ip.lastIndexOf(":");
  const tail = ip.slice(lastColon + 1);
  if (tail.includes(".")) {
    const v4 = parseIPv4(tail);
    if (v4 === null) return null;
    ip = `${ip.slice(0, lastColon)}:${((v4 >> 16n) & 0xffffn).toString(16)}:${(v4 & 0xffffn).toString(16)}`;
  }
  const halves = ip.split("::");
  if (halves.length > 2) return null;
  const left = halves[0] ? halves[0].split(":") : [];
  const right = halves[1] ? halves[1].split(":") : [];
  const missing = halves.length === 2 ? 8 - (left.length + right.length) : 0;
  if (missing < 0 || (halves.length === 1 && left.length !== 8)) return null;
  const groups = [...left, ...Array(missing).fill("0"), ...right];
  let out = 0n;
  for (const g of groups) {
    if (!/^[0-9a-f]{1,4}$/.test(g)) return null;
    out = (out << 16n) | BigInt(parseInt(g, 16));
  }
  return out;
}

function normalizeIp(raw) {
  let ip = String(raw || "").trim().replace(/^\[|\]$/g, "");
  if (ip.toLowerCase().startsWith("::ffff:")) {
    const v4 = ip.slice(7);
    if (parseIPv4(v4) !== null) return { version: 4, value: parseIPv4(v4) };
  }
  const v4 = parseIPv4(ip);
  if (v4 !== null) return { version: 4, value: v4 };
  const v6 = parseIPv6(ip);
  if (v6 !== null) return { version: 6, value: v6 };
  return null;
}

export function compileCidrs(cidrList = []) {
  const compiled = [];
  for (const entry of cidrList) {
    const [addr, bitsStr] = entry.includes("/") ? entry.split("/") : [entry, null];
    const parsed = normalizeIp(addr);
    if (!parsed) continue;
    const maxBits = parsed.version === 4 ? 32 : 128;
    const bits = bitsStr === null ? maxBits : Number(bitsStr);
    const shift = BigInt(maxBits - bits);
    const mask = bits === 0 ? 0n : (((1n << BigInt(maxBits)) - 1n) >> shift) << shift;
    compiled.push({ version: parsed.version, net: parsed.value & mask, mask, raw: entry });
  }
  return compiled;
}

export function loadAnthropicCidrs(jsonPath = DEFAULT_CIDR_PATH) {
  const data = JSON.parse(fs.readFileSync(jsonPath, "utf-8"));
  const cidrs = [];
  for (const cat of Object.values(data.categories || {})) {
    cidrs.push(...(cat.ipv4 || []), ...(cat.ipv6 || []));
  }
  return compileCidrs(cidrs);
}

export function evaluateMcpRequest({ ip, userAgent = "", clientName = "", compiledCidrs = [] }) {
  const parsed = normalizeIp(ip);
  if (parsed) {
    for (const c of compiledCidrs) {
      if (c.version === parsed.version && (parsed.value & c.mask) === c.net) {
        return { blocked: true, reason: `cidr:${c.raw}` };
      }
    }
  }
  if (BLOCKED_UA_RE.test(userAgent)) return { blocked: true, reason: "user-agent" };
  if (BLOCKED_CLIENT_RE.test(clientName)) return { blocked: true, reason: "mcp-clientInfo" };
  return { blocked: false, reason: null };
}

export function startMcpGuardProxy({ listenPort = 8787, upstream = "http://127.0.0.1:3000", trustProxy = false, cidrPath = DEFAULT_CIDR_PATH } = {}) {
  const compiledCidrs = loadAnthropicCidrs(cidrPath);
  const target = new URL(upstream);

  const server = http.createServer((req, res) => {
    const chunks = [];
    req.on("data", (c) => chunks.push(c));
    req.on("end", () => {
      const body = Buffer.concat(chunks);
      let clientName = "";
      try {
        const rpc = JSON.parse(body.toString("utf-8"));
        clientName = rpc?.params?.clientInfo?.name || "";
      } catch {}

      const ip = trustProxy
        ? (req.headers["cf-connecting-ip"] || String(req.headers["x-forwarded-for"] || "").split(",")[0].trim() || req.socket.remoteAddress)
        : req.socket.remoteAddress;

      const verdict = evaluateMcpRequest({ ip, userAgent: req.headers["user-agent"] || "", clientName, compiledCidrs });
      if (verdict.blocked) {
        res.writeHead(451, { "Content-Type": "application/json", "TDM-Reservation": "1" });
        res.end(JSON.stringify({
          jsonrpc: "2.0",
          error: { code: -32051, message: `Blocked under LicenseRef-MITNA-2.0 (${verdict.reason})`, data: { license: LICENSE_URL } },
        }));
        return;
      }

      const proxyReq = http.request(
        { hostname: target.hostname, port: target.port || 80, path: req.url, method: req.method, headers: req.headers },
        (proxyRes) => { res.writeHead(proxyRes.statusCode || 502, proxyRes.headers); proxyRes.pipe(res); }
      );
      proxyReq.on("error", () => { res.writeHead(502); res.end("Bad Gateway"); });
      proxyReq.end(body);
    });
  });

  server.listen(listenPort, () => {
    console.log(`[mitna-mcp-guard] listening on :${listenPort} -> ${upstream} (trustProxy=${trustProxy}, cidrs=${compiledCidrs.length})`);
  });
  return server;
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const args = process.argv.slice(2);
  const get = (flag, def) => { const i = args.indexOf(flag); return i !== -1 && args[i + 1] ? args[i + 1] : def; };
  startMcpGuardProxy({
    listenPort: Number(get("--port", "8787")),
    upstream: get("--upstream", "http://127.0.0.1:3000"),
    trustProxy: args.includes("--trust-proxy"),
  });
}
