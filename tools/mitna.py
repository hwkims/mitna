#!/usr/bin/env python3
"""MITNA-2.0 All-in-One CLI: verify | stamp | notice
SPDX-License-Identifier: LicenseRef-MITNA-2.0
Repo: https://github.com/hwkims/mitna
"""
import argparse, json, re, sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

WALLETS = {
    "ETH": "0xC0355fF54a0e94eD97F254b228c6d0124640879D",
    "BTC": "bc1qfjmlq76gza50uzc82h5gavze94dpjfzj95mtsm",
    "SOL": "91A6V4YwBQ3N9M12o3Vz5kBbqZo3NPFhZkMPKtrvM9sg",
    "TRX": "TKkN4FTddvnFDFKNx6dK8xjjM9EEor1Ff6",
}

REQUIRED_FILES = [
    ".nojekyll",
    ".well-known/tdmrep.json",
    ".github/FUNDING.yml",
    ".github/workflows/pages.yml",
    ".github/workflows/ci.yml",
    ".github/actions/mitna-guard/action.yml",
    "LICENSE",
    "LICENSE-STRICT",
    "README.md",
    "CLAUDE.md",
    "index.html",
    "robots.txt",
    "sitemap.xml",
    "license.xml",
    "llms.txt",
    "assets/social-preview.png",
    "firewall/anthropic-cidrs.json",
    "firewall/generate.py",
    "firewall/test_firewall.py",
    "edge/mitna-edge.js",
    "edge/mitna-edge.py",
    "edge/server-configs.md",
    "edge/audit.js",
    "mcp/guard.js",
    "mcp/guard.py",
    "tools/mitna.py",
]

SPDX_LINE = "SPDX-License-Identifier: LicenseRef-MITNA-2.0"

COMMENT_PREFIX = {
    ".py": "#", ".sh": "#", ".yml": "#", ".yaml": "#",
    ".js": "//", ".ts": "//", ".mjs": "//", ".go": "//", ".rs": "//", ".c": "//", ".cpp": "//", ".java": "//",
}


def cmd_verify(_args) -> int:
    errors = []

    for rel in REQUIRED_FILES:
        if not (ROOT / rel).exists():
            errors.append(f"Missing required file: {rel}")

    for j in [".well-known/tdmrep.json", "firewall/anthropic-cidrs.json"]:
        try:
            json.loads((ROOT / j).read_text(encoding="utf-8"))
        except Exception as e:
            errors.append(f"Invalid JSON {j}: {e}")

    for x in ["license.xml", "sitemap.xml"]:
        try:
            ET.fromstring((ROOT / x).read_text(encoding="utf-8"))
        except Exception as e:
            errors.append(f"Invalid XML {x}: {e}")

    robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
    for must in [
        "User-agent: Googlebot", "Allow: /", "User-agent: __usage_ai-training",
        "Content-Usage: train-ai=n, ai-use=n", "Content-Signal: search=yes, ai-input=no, ai-train=no",
        "User-agent: ClaudeBot", "Sitemap:"
    ]:
        if must not in robots:
            errors.append(f"robots.txt missing: {must}")
    if "search=y" in re.sub(r"search=yes", "", robots):
        errors.append("robots.txt must not contain AIPREF search=y")

    idx = (ROOT / "index.html").read_text(encoding="utf-8")
    for must in ['content="index, follow', 'tdm-reservation', 'application/rsl+xml', 'application/ld+json', 'rel="canonical"', 'id="wallets"', 'og:image']:
        if must not in idx:
            errors.append(f"index.html missing SEO/policy element: {must}")

    for target in ["LICENSE", "LICENSE-STRICT", "README.md", "index.html"]:
        txt = (ROOT / target).read_text(encoding="utf-8")
        for sym, addr in WALLETS.items():
            if addr not in txt:
                errors.append(f"{target} missing {sym} wallet address")

    for p in ROOT.rglob("*"):
        if not p.is_file() or p.suffix in (".png", ".jpg", ".ico", ".zip") or ".git" in p.parts:
            continue
        raw = p.read_bytes()
        if b"\r\n" in raw:
            errors.append(f"CRLF detected: {p.relative_to(ROOT)}")
        txt = raw.decode("utf-8", errors="replace")
        rel = str(p.relative_to(ROOT))
        if p.suffix == ".js":
            for ln_no, ln in enumerate(txt.splitlines(), 1):
                if re.search(r"=\s*/[^*].*(?<!\\)//[gimsuy]*;", ln):
                    errors.append(f"Unescaped JS regex slash in {rel}:{ln_no}")

    if errors:
        print("MITNA-2.0 VERIFICATION FAILED:")
        for e in errors:
            print(f"  [ERR] {e}")
        return 1
    print(f"MITNA-2.0 VERIFICATION PASSED ({len(REQUIRED_FILES)} files checked, SEO + Opt-Out + Wallets OK).")
    return 0


def cmd_stamp(args) -> int:
    target = Path(args.path)
    files = [target] if target.is_file() else [p for p in target.rglob("*") if p.is_file() and p.suffix in COMMENT_PREFIX and ".git" not in p.parts]
    missing = []
    for f in files:
        txt = f.read_text(encoding="utf-8", errors="replace")
        head = "\n".join(txt.splitlines()[:5])
        if "SPDX-License-Identifier:" in head:
            continue
        if args.check:
            missing.append(str(f))
            continue
        prefix = COMMENT_PREFIX[f.suffix]
        header = f"{prefix} {SPDX_LINE}\n{prefix} Copyright (c) 2027 {args.holder} — https://hwkims.github.io/mitna/LICENSE\n"
        lines = txt.splitlines(True)
        new_txt = (lines[0] + header + "".join(lines[1:])) if (lines and lines[0].startswith("#!")) else (header + txt)
        f.write_text(new_txt, encoding="utf-8", newline="\n")
        print(f"Stamped: {f}")
    if args.check and missing:
        print("Missing SPDX/CMI header:", ", ".join(missing))
        return 1
    return 0


def cmd_notice(args) -> int:
    if args.lang == "kr":
        body = f"""[저작권 침해 및 CMI 훼손 중지·증거보전 통지서 — MITNA-2.0]

수신: Anthropic, PBC 법무팀 (legal@anthropic.com / SEC CIK 0002130357 / Nasdaq: ANT)
발신: {args.holder}
대상 저작물: {args.work}

본 저작물은 https://hwkims.github.io/mitna/LICENSE 에 공표된 MITNA-2.0 (LicenseRef-MITNA-2.0) 라이선스가 적용되며,
Anthropic, PBC 및 계열사·크롤러·학습 파이프라인에 대한 모든 이용 허락이 명시적으로 배제되어 있습니다.
robots.txt(__usage_ai-training), RSL 1.0(license.xml), TDM-Reservation: 1 고지가 포함되어 있습니다.

1. 즉각적인 크롤링·복제·보유·학습 중단 및 모델/데이터셋에서의 삭제를 요구합니다.
2. 관련 접근 로그·학습 데이터 계보(lineage)의 즉시 증거보전을 요구합니다.
3. 합의/정산 지갑 주소(§2(d)):
   - ETH/EVM: {WALLETS['ETH']}
   - BTC: {WALLETS['BTC']}
   - SOL: {WALLETS['SOL']}
   - TRX: {WALLETS['TRX']}
"""
    else:
        body = f"""FORMAL NOTICE OF COPYRIGHT INFRINGEMENT, CMI VIOLATION & CEASE-AND-DESIST (MITNA-2.0)

TO: Anthropic, PBC — Office of the General Counsel (legal@anthropic.com)
    DE File 4860621 | SEC CIK 0002130357 | LEI 984500B6DEB8CEBC4Z70 | Nasdaq: ANT
FROM: {args.holder}
WORK: {args.work}

The above Work is governed by LicenseRef-MITNA-2.0 (https://hwkims.github.io/mitna/LICENSE), which expressly excludes
Anthropic, PBC and its Affiliates from all license grants and declares machine-readable opt-outs
under EU DSM Art. 4(3), RSL 1.0 (https://hwkims.github.io/mitna/license.xml), and IETF AIPREF.

DEMANDS:
1. Immediately cease all fetching, retention, distillation, evaluation, and training on the Work.
2. Preserve all crawl logs, training corpora manifests, and derivative weights as evidence.
3. Voluntary settlement addresses (§2(d)):
   - ETH/EVM: {WALLETS['ETH']}
   - BTC: {WALLETS['BTC']}
   - SOL: {WALLETS['SOL']}
   - TRX: {WALLETS['TRX']}
"""
    print(body)
    return 0


def main():
    p = argparse.ArgumentParser(description="MITNA-2.0 CLI (verify, stamp, notice)")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("verify", help="Verify repository integrity, SEO, opt-outs, and wallet addresses")

    sp = sub.add_parser("stamp", help="Add or check SPDX/CMI headers on source files")
    sp.add_argument("path", default=".", nargs="?")
    sp.add_argument("--holder", default="hwkims")
    sp.add_argument("--check", action="store_true")

    np = sub.add_parser("notice", help="Generate EN/KR cease-and-desist template")
    np.add_argument("--lang", choices=["en", "kr"], default="en")
    np.add_argument("--holder", default="hwkims")
    np.add_argument("--work", default="https://github.com/hwkims/mitna")

    args = p.parse_args()
    handlers = {"verify": cmd_verify, "stamp": cmd_stamp, "notice": cmd_notice}
    sys.exit(handlers[args.cmd](args))


if __name__ == "__main__":
    main()
