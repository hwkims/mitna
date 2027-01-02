#!/usr/bin/env node
// SPDX-License-Identifier: LicenseRef-MITNA-2.0
// MITNA-2.0 Live Bot & Header Compliance Auditor (Node >= 20, zero deps)
// Usage: node edge/audit.js https://yourdomain.com

const REQUIRED_HEADERS = [
  "x-robots-tag",
  "tdm-reservation",
  "content-signal",
  "content-usage",
  "link",
];

const AGENTS = [
  { name: "Googlebot (SEO)", ua: "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)", expectBlocked: false },
  { name: "Naver Yeti (SEO)", ua: "Mozilla/5.0 (compatible; Yeti/1.1; +https://naver.me/spd)", expectBlocked: false },
  { name: "ClaudeBot", ua: "Mozilla/5.0 (compatible; ClaudeBot/1.0; +claudebot@anthropic.com)", expectBlocked: true },
  { name: "Claude-SearchBot", ua: "Claude-SearchBot/1.0", expectBlocked: true },
  { name: "anthropic-ai", ua: "anthropic-ai", expectBlocked: true },
];

async function run(targetUrl) {
  let ok = true;
  console.log(`Auditing ${targetUrl} ...\n`);
  for (const agent of AGENTS) {
    const res = await fetch(targetUrl, { headers: { "User-Agent": agent.ua }, redirect: "manual" });
    const missing = REQUIRED_HEADERS.filter((h) => !res.headers.has(h));
    const statusOk = agent.expectBlocked ? (res.status === 451 || res.status === 403) : (res.status >= 200 && res.status < 400);
    const pass = statusOk && missing.length === 0;
    if (!pass) ok = false;
    console.log(`[${pass ? "PASS" : "FAIL"}] ${agent.name.padEnd(18)} HTTP ${res.status} | missing headers: ${missing.join(", ") || "none"}`);
  }
  process.exit(ok ? 0 : 1);
}

const url = process.argv[2];
if (!url) {
  console.error("Usage: node edge/audit.js <https://your-site.example>");
  process.exit(2);
}
run(url).catch((err) => { console.error(err.message); process.exit(1); });
