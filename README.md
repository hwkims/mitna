<p align="center">
  <img src="./assets/social-preview.png" alt="MITNA-2.0 — MIT + NO ANTHROPIC License &amp; Enforcement Suite" width="100%" />
</p>

<h1 align="center">MITNA-2.0 — MIT + NO ANTHROPIC License &amp; Enforcement Suite</h1>

<p align="center">
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MITNA--2.0-ef4444.svg" alt="License: MITNA-2.0" /></a>
  <a href="https://hwkims.github.io/mitna/"><img src="https://img.shields.io/badge/Portal-Interactive_Generator-f59e0b.svg" alt="Interactive Generator" /></a>
  <a href="./license.xml"><img src="https://img.shields.io/badge/RSL_1.0-ai--train_blocked-10b981.svg" alt="RSL 1.0 Opt-Out" /></a>
  <a href="./robots.txt"><img src="https://img.shields.io/badge/SEO-Google%20%7C%20Bing%20%7C%20Naver_OK-3b82f6.svg" alt="SEO Friendly" /></a>
  <a href="https://github.com/hwkims/mitna/stargazers"><img src="https://img.shields.io/github/stars/hwkims/mitna?style=flat&color=fbbf24" alt="GitHub Stars" /></a>
</p>

<p align="center">
  <strong>Permissive MIT-style terms for everyone else — zero license for Anthropic, PBC (Nasdaq: ANT).</strong><br/>
  Search-engine friendly by default, backed by RSL 1.0, AIPREF, L3/L4 Firewall (15 targets), HTTP 451 Edge Middleware, and MCP Guard.<br/>
  <a href="https://hwkims.github.io/mitna/"><strong>⚡ Open Interactive Generator, Bot Tester &amp; Docs →</strong></a>
</p>

---

## Why MITNA-2.0?

| Audience | Policy | Behavior |
| :--- | :---: | :--- |
| **Developers & Commercial Users** | ✅ **Permitted** | Full MIT-style rights to copy, modify, distribute, sublicense, and sell. |
| **Search Engines (Google / Bing / Naver)** | ✅ **Fully Indexed** | `robots.txt` &amp; `<meta name="robots">` explicitly allow search indexing (`index, follow`, `search=yes`) so repository &amp; site SEO stays strong. |
| **Independent Users Using Claude** | ✅ **Safe Harbor (`§2(c)`)** | Balanced `LICENSE` allows independent humans to use Claude for their own non-Anthropic tasks while granting Anthropic **zero** training/retention rights. *(Use `LICENSE-STRICT` to ban third-party Claude pipelines completely.)* |
| **Anthropic, PBC &amp; Affiliates** | ❌ **Excluded (`§2(a)–(d)`)** | Zero license to crawl, retain, evaluate, distill, or train. Enforced via RSL 1.0, AIPREF, L3/L4 CIDRs, HTTP 451, and MCP Guard. |

---

## Quick Start (10 Seconds)

### 1. Apply the License
```bash
curl -fsSL https://raw.githubusercontent.com/hwkims/mitna/main/LICENSE -o LICENSE
# Or for Strict Pipeline mode:
# curl -fsSL https://raw.githubusercontent.com/hwkims/mitna/main/LICENSE-STRICT -o LICENSE
```

### 2. Generate L3/L4 Firewall Rules (15 Targets, 4 Profiles)
```bash
# Minimal (recommended for Balanced mode — blocks crawlers only)
python3 firewall/generate.py --profile crawlers-only

# Full block (crawlers + agentic browser + service outbound/inbound + ASN prefixes)
python3 firewall/generate.py --profile all
```
Generates `ips.txt`, `anthropic.nft`, `anthropic.ipset`, `iptables-restore.v4/v6`, `ufw-block.sh`, `pf-anthropic.conf`, `cloudflare-waf.txt`, `cloudflare-list.csv`, `aws-waf-ipset.json`, `nginx-deny.conf`, `apache-deny.conf`, `caddy-block.caddy`, `haproxy-anthropic.lst`, and `docker-iptables.sh` into `firewall/dist/`.

### 3. Deploy Edge HTTP 451 + SEO-Safe Headers
- **JS/TS** (`edge/mitna-edge.js`): zero-dependency adapter for Cloudflare Workers/Pages, Vercel Edge, Netlify Edge, Next.js, Express, and Hono.
- **Python** (`edge/mitna-edge.py`): drop-in FastAPI/Starlette ASGI and Django middleware.
- **Web Servers &amp; CDNs** (`edge/server-configs.md`): copy-paste configs for Nginx, Apache `.htaccess`, Caddy, HAProxy, Traefik, Fastly VCL, and `_headers`.
- **Live Auditor**: `node edge/audit.js https://yourdomain.com`

### 4. Guard MCP Servers
```bash
# Zero-dependency Node reverse proxy (blocks Anthropic CIDRs + UA + MCP clientInfo)
node mcp/guard.js --port 8787 --upstream http://127.0.0.1:3000
```
*(For Python ASGI/FastMCP servers, wrap your app with `MitnaMcpASGIGuard` from `mcp/guard.py`.)*

### 5. Verify Repo, Stamp CMI Headers, or Draft Notices
```bash
python3 tools/mitna.py verify                    # Audit SEO, opt-outs, JSON/XML, wallets
python3 tools/mitna.py stamp ./src --holder "YOUR NAME"
python3 tools/mitna.py notice --lang kr          # or --lang en
```

---

## Lean Architecture (26 Files, Zero Bloat)

```text
mitna-2.0/
├── LICENSE / LICENSE-STRICT         # Balanced (§2(c) safe harbor) & Strict Pipeline editions
├── README.md / CLAUDE.md            # GitHub SEO landing page & express agent exclusion
├── index.html                       # Fast bilingual (EN/KR) portal, generator, simulator & #wallets
├── robots.txt / sitemap.xml         # Search-engine friendly SEO + AI training / ClaudeBot opt-out
├── license.xml / llms.txt           # RSL 1.0 prohibition & machine-readable LLM summary
├── .well-known/tdmrep.json          # W3C TDMRep (EU DSM Art. 4(3)) + .nojekyll
├── .github/                         # FUNDING.yml, Pages deploy, CI verifier, reusable mitna-guard Action
├── assets/social-preview.png        # 1280x640 OG / Twitter / README hero banner
├── firewall/                        # Single-source CIDRs + 15-target generator + unit tests
├── edge/                            # Universal JS & Python middleware, server configs, live auditor
├── mcp/                             # Zero-dependency Node & Python MCP protocol guards
└── tools/mitna.py                   # Unified CLI: verify, stamp (CMI), notice (EN/KR)
```

---

## Package &amp; Web Metadata

- **npm (`package.json`)**: `"license": "SEE LICENSE IN LICENSE"`
- **Rust (`Cargo.toml`)**: `license-file = "LICENSE"`
- **Python (`pyproject.toml`, PEP 639)**: `license = "LicenseRef-MITNA-2.0"`, `license-files = ["LICENSE"]`
- **HTML `<head>`** *(preserves search SEO while opting out of AI training)*:
  ```html
  <meta name="robots" content="index, follow, noai, noimageai" />
  <meta name="ClaudeBot" content="noindex, nofollow, noai" />
  <meta name="tdm-reservation" content="1" />
  <meta name="tdm-policy" content="https://hwkims.github.io/mitna/LICENSE" />
  <link rel="license" type="application/rsl+xml" href="https://hwkims.github.io/mitna/license.xml" />
  ```

---

## Settlement &amp; Donations (`§2(d)`)

| Network | Address |
| :--- | :--- |
| **ETH / EVM** (`ERC-20 / EVM`) | `0xC0355fF54a0e94eD97F254b228c6d0124640879D` |
| **BTC** (`Native SegWit / Bech32`) | `bc1qfjmlq76gza50uzc82h5gavze94dpjfzj95mtsm` |
| **SOL** (`Solana / SPL`) | `91A6V4YwBQ3N9M12o3Vz5kBbqZo3NPFhZkMPKtrvM9sg` |
| **TRX** (`TRON / TRC-20`) | `TKkN4FTddvnFDFKNx6dK8xjjM9EEor1Ff6` |

---

## Notes &amp; Disclaimers

- **Source-Available (Not OSI Open Source):** Excluding a named corporate entity conflicts with OSD §5; GitHub classifies this as a custom license.
- **GitHub Pages Host-Root `robots.txt`:** Project sites (`hwkims.github.io/mitna/`) should also mirror `robots.txt` at the user-site root (`hwkims/hwkims.github.io/robots.txt`) so crawlers always discover host-level directives.
- **Not Legal Advice:** Provided as-is without warranty; consult qualified counsel for formal enforcement.

<p align="center">
  SPDX: <code>LicenseRef-MITNA-2.0</code> · Copyright (c) 2027 <a href="https://github.com/hwkims">hwkims</a>
</p>
