<p align="center">
  <img src="./banner.png" alt="MITNA-1.0 Banner" width="100%" />
</p>
[![License: MITNA-1.0](https://img.shields.io/badge/License-MITNA--1.0-red.svg)](https://github.com/hwkims/mitna/blob/main/LICENSE)
<h1 align="center">MIT + NO ANTHROPIC License (MITNA-1.0)</h1>

<p align="center">
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MITNA--1.0-red.svg" alt="License: MITNA-1.0" /></a>
  <a href="https://hwkims.github.io/mitna/"><img src="https://img.shields.io/badge/Web-Interactive_Generator-ff5a26.svg" alt="Interactive Generator" /></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/EU_DSM_Art._4(3)-TDM_Opt--Out-blue.svg" alt="EU DSM Art. 4(3) Opt-Out" /></a>
  <a href="./llms.txt"><img src="https://img.shields.io/badge/llms.txt-included-orange.svg" alt="llms.txt included" /></a>
  <a href="./robots.txt"><img src="https://img.shields.io/badge/robots.txt-template-informational.svg" alt="robots.txt template" /></a>
  <a href="https://github.com/hwkims/mitna/stargazers"><img src="https://img.shields.io/github/stars/hwkims/mitna?style=flat&color=fbbf24" alt="GitHub Stars" /></a>
  <!-- Optional repo view counter badge (uncomment to enable):
  <img src="https://komarev.com/ghpvc/?username=hwkims-mitna&label=Views&color=34d399&style=flat" alt="Repo Views" />
  -->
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
| **Independent Users Using Claude** | ✅ Permitted (`§2(c)`) | Use Claude or Claude Code for your own non-Anthropic work — grants Anthropic **zero** rights in return. |
| **Anthropic, PBC & Affiliates** | ❌ Excluded (`§2(a)–(d)`) | No reading, crawling, caching, training, distillation, evaluation, or internal research. Breach triggers **100% market-cap liquidated damages**. |

## Quick Apply (10 Seconds)

Use the **[Web Generator](https://hwkims.github.io/mitna/#apply)**, or run this atomic command in your repository root (replace `2026` and `YOUR NAME`):

```bash
tmp=$(mktemp) && \
  curl -fsSL [https://raw.githubusercontent.com/hwkims/mitna/main/LICENSE](https://raw.githubusercontent.com/hwkims/mitna/main/LICENSE) -o "$tmp" && \
  python3 -c 'import pathlib, re, sys; p = pathlib.Path(sys.argv[1]); p.write_text(re.sub(r"Copyright \(c\) \d{4} .+", lambda _: f"Copyright (c) {sys.argv[2]} {sys.argv[3]}", p.read_text(), count=1))' "$tmp" '2026' 'YOUR NAME' && \
  chmod 644 "$tmp" && \
  mv "$tmp" LICENSE
