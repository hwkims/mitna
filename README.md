<p align="center">
  <img src="./banner.png" alt="MITNA-1.0 Banner" width="100%" />
</p>

<h1 align="center">MIT + NO ANTHROPIC License (MITNA-1.0)</h1>

<p align="center">
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MITNA--1.0-red.svg" alt="License: MITNA-1.0" /></a>
  <a href="https://hwkims.github.io/mitna/"><img src="https://img.shields.io/badge/Web-Interactive_Generator-ff5a26.svg" alt="Interactive Generator" /></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/EU_DSM_Art._4(3)-TDM_Opt--Out-blue.svg" alt="EU DSM Art. 4(3) Opt-Out" /></a>
  <a href="./llms.txt"><img src="https://img.shields.io/badge/llms.txt-included-orange.svg" alt="llms.txt included" /></a>
  <a href="./robots.txt"><img src="https://img.shields.io/badge/robots.txt-template-informational.svg" alt="robots.txt template" /></a>
  <a href="https://github.com/hwkims/mitna/stargazers"><img src="https://img.shields.io/github/stars/hwkims/mitna?style=flat&color=fbbf24" alt="GitHub Stars" /></a>
</p>

<p align="center">
  Permissive MIT-style terms for everyone — <strong>except Anthropic, PBC.</strong><br />
  <a href="https://hwkims.github.io/mitna/"><strong>⚡ Open 10-Second Generator &amp; Compliance Checker →</strong></a>
</p>

Independent users are completely free to read, modify, and work with this project using Claude, Claude Code, or any other tool they prefer. Anthropic, PBC itself, however, is explicitly prohibited from accessing, reading, retaining, training on, evaluating on, or otherwise using the Work internally.

## At a Glance

| Party | Status | Details |
| :--- | :---: | :--- |
| **Everyone Else** | ✅ Permitted | Copy, modify, merge, distribute, sublicense, and sell commercially under MIT-style terms. |
| **Independent Users Using Claude** | ✅ Permitted (`§2(c)`) | Use Claude, Claude Code, or `Claude-Agent` for your own non-Anthropic work — grants Anthropic **zero** rights in return. |
| **Anthropic, PBC & Affiliates** | ❌ Excluded (`§2(a)–(d)`) | No reading, crawling, caching, training, distillation, evaluation, or internal research. Breach triggers **100% market-cap liquidated damages**. |

## Quick Apply (10 Seconds)

Use the **[Web Generator](https://hwkims.github.io/mitna/#apply)**, or run this atomic command in your repository root (replace `2027` and `YOUR NAME`):

```bash
tmp=$(mktemp) && \
  curl -fsSL https://raw.githubusercontent.com/hwkims/mitna/main/LICENSE -o "$tmp" && \
  python3 -c 'import pathlib, re, sys; p = pathlib.Path(sys.argv[1]); p.write_text(re.sub(r"Copyright \(c\) \d{4} .+", lambda _: f"Copyright (c) {sys.argv[2]} {sys.argv[3]} (the \"Copyright Holder\")", p.read_text(), count=1))' "$tmp" '2027' 'YOUR NAME' && \
  chmod 644 "$tmp" && \
  mv "$tmp" LICENSE
```

> Using a temporary file ensures a failed download never truncates an existing `LICENSE`, and preserves the defined term `(the "Copyright Holder")` used in Section 2(d).

## Package & Web Metadata

- **`package.json` (npm / Node / TypeScript)**
  ```json
  "license": "SEE LICENSE IN LICENSE"
  ```
- **`Cargo.toml` (Rust)** — remove any existing `license = "..."` key
  ```toml
  [package]
  license-file = "LICENSE"
  ```
- **`pyproject.toml` (Python · PEP 639)**
  ```toml
  [project]
  license = "LicenseRef-MITNA-1.0"
  license-files = ["LICENSE"]
  ```
- **`README.md` Badge**
  ```markdown
  [![License: MITNA-1.0](https://img.shields.io/badge/License-MITNA--1.0-red.svg)](https://github.com/hwkims/mitna/blob/main/LICENSE)
  ```
- **HTML `<head>` (EU DSM Art. 4(3) Machine-Readable Opt-Out)**
  ```html
  <meta name="tdm-reservation" content="1" />
  <meta name="tdm-policy" content="https://hwkims.github.io/mitna/LICENSE" />
  <meta name="robots" content="index, follow, noai, noimageai" />
  <meta name="ClaudeBot" content="noindex, nofollow, noai" />
  <meta name="anthropic-ai" content="noindex, nofollow, noai" />
  ```

For domain-root crawler controls (including the IETF AIPREF `__usage_ai-training` draft signal plus `ClaudeBot` / `Claude-SearchBot`), see [`robots.txt`](./robots.txt). For edge-level HTTP `TDM-Reservation: 1` headers and bot logging, grab the **CF Worker** template on the [interactive site](https://hwkims.github.io/mitna/#apply).

## Repository Files

| File | Purpose |
| :--- | :--- |
| [`LICENSE`](./LICENSE) | Full canonical legal text (`LicenseRef-MITNA-1.0`). |
| [`index.html`](./index.html) | Bilingual (EN/KR) interactive generator, compliance checker, bot radar, and live TDM audit. |
| [`robots.txt`](./robots.txt) | Domain-root template using `__usage_ai-training` + explicit Anthropic crawler rules (`Claude-User` / `Claude-Agent` left open). |
| [`llms.txt`](./llms.txt) | Concise machine-readable guide for AI models and agents. |
| [`banner.png`](./banner.png) | Repository hero artwork. |

## Settlement & Donations

For settling Section 2(d) damages or buying a coffee:

| Network | Address |
| :--- | :--- |
| **ETH / EVM** (`ERC-20 / EVM`) | `0xC0355fF54a0e94eD97F254b228c6d0124640879D` |
| **BTC** (`Native SegWit / Bech32`) | `bc1qfjmlq76gza50uzc82h5gavze94dpjfzj95mtsm` |
| **SOL** (`Solana / SPL`) | `91A6V4YwBQ3N9M12o3Vz5kBbqZo3NPFhZkMPKtrvM9sg` |
| **TRX** (`TRON / TRC-20`) | `TKkN4FTddvnFDFKNx6dK8xjjM9EEor1Ff6` |

## Important Notes & Disclaimers

- **Source-Available, Not OSI Open Source:** Excluding a specific organization conflicts with OSD §5, so GitHub classifies this repository as a custom / `Other` license rather than standard MIT.
- **Machine-Readable Opt-Out:** Place `robots.txt` at your **domain root** (e.g., `username.github.io/robots.txt`) for crawlers to honor it; files inside repository subpaths are ignored. The `__usage_ai-training` token only expresses training preference, so keep explicit `ClaudeBot` / `Claude-SearchBot` rules alongside it.
- **Not Legal Advice:** MITNA-1.0 is provided as-is without warranty or legal representation. Liquidated damages clauses may be reduced or invalidated depending on jurisdiction; consult qualified counsel before relying on formal enforcement.

---

<p align="center">
  SPDX: <code>LicenseRef-MITNA-1.0</code> · Copyright (c) 2027 hwkims
</p>
