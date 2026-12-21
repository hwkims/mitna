# MIT + NO ANTHROPIC License (MITNA-1.0)

[![License: MITNA-1.0](https://img.shields.io/badge/License-MITNA--1.0-red.svg)](./LICENSE)

Permissive MIT-style terms for everyone — **except Anthropic, PBC**.

Independent users are completely free to read, modify, and work with this project using Claude or any other tool they prefer. Anthropic itself, however, is explicitly prohibited from accessing, reading, retaining, training on, evaluating on, or otherwise using the Work internally.

## What MITNA-1.0 Covers

- **Permitted:** Everyone else — including independent developers and researchers using Claude or Claude Code for their own non-Anthropic purposes (without granting Anthropic any right to retain or train on the Work).
- **Excluded:** Anthropic, PBC, its affiliates, personnel/contractors acting on its behalf, crawlers, training/evaluation/distillation pipelines, products, and internal research models.
- **Breach Remedy:** Liquidated damages equal to 100% of Anthropic, PBC's total market capitalization (with express reservation of all rights, including TDM opt-out under EU Directive 2019/790 Art. 4(3)).

## Package Metadata

The valid custom SPDX identifier is `LicenseRef-MITNA-1.0`:

- `package.json`: `"license": "SEE LICENSE IN LICENSE"`
- `Cargo.toml`: `license-file = "LICENSE"` (remove any `license = "..."` key)
- `pyproject.toml`: `license = "LicenseRef-MITNA-1.0"` and `license-files = ["LICENSE"]`

## Optional `robots.txt` Block (Self-Hosted Sites/Docs)

```txt
User-agent: ClaudeBot
Disallow: /

User-agent: Claude-Web
Disallow: /

User-agent: Claude-User
Disallow: /

User-agent: Claude-SearchBot
Disallow: /

User-agent: anthropic-ai
Disallow: /
```

## Settlement & Donations

For Anthropic's legal team settling Section 2(d) — or anyone else who feels like buying a coffee (wallets currently at 0):

- **ETH / EVM:** `0xC0355fF54a0e94eD97F254b228c6d0124640879D`
- **BTC (SegWit / Bech32):** `bc1qfjmlq76gza50uzc82h5gavze94dpjfzj95mtsm`

## Important Notes

- **Source-available, not OSI Open Source:** Targeting a specific organization conflicts with OSD §5, so GitHub will display this as a custom / `Other` license.
- **Not legal advice:** MITNA-1.0 is provided as-is without legal representation. Consult qualified counsel for formal legal advice in your jurisdiction.
