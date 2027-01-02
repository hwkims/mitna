<div align="center">

<img src="./banner.png" alt="mitna banner" width="100%" />

# mitna

**hwkims가 만들고 운영하는 공개 프로젝트 `mitna` 저장소입니다.**

<!-- 한 줄 설명과 핵심 가치에 맞게 아래 문장을 다듬어 쓰세요. -->

[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Live-2563eb)](https://hwkims.github.io/mitna/)
[![GitHub Stars](https://img.shields.io/github/stars/hwkims/mitna?style=flat)](https://github.com/hwkims/mitna/stargazers)
[![Last Commit](https://img.shields.io/github/last-commit/hwkims/mitna)](https://github.com/hwkims/mitna/commits/main)
[![License](https://img.shields.io/github/license/hwkims/mitna)](./LICENSE)

[공식 페이지 열기](https://hwkims.github.io/mitna/) · [이슈 제보](https://github.com/hwkims/mitna/issues) · [사이트맵](https://hwkims.github.io/mitna/sitemap.xml)

</div>

---

## 소개

`mitna`의 웹 페이지, 문서, 검색 크롤링 설정 파일을 관리하는 저장소입니다.

> **안내:** 프로젝트가 해결하는 문제, 대상 사용자, 핵심 기능 3~4줄을 이 섹션에 직접 채워 넣으면 검색 노출과 스타 전환에 훨씬 유리합니다.

## 바로가기

- **라이브 페이지:** https://hwkims.github.io/mitna/
- **저장소:** https://github.com/hwkims/mitna
- **사이트맵:** https://hwkims.github.io/mitna/sitemap.xml
- **robots.txt:** https://hwkims.github.io/mitna/robots.txt
- **llms.txt:** https://hwkims.github.io/mitna/llms.txt

## 주요 구성

| 파일 | 역할 |
| --- | --- |
| `index.html` | GitHub Pages 메인 랜딩 페이지 (다크·라이트 테마, Open Graph, JSON-LD, 복사 버튼 포함) |
| `README.md` | GitHub 저장소 메인 소개 및 안내 문서 |
| `banner.png` | 저장소 및 Open Graph(`og:image`) 대표 배너 이미지 |
| `sitemap.xml` | Google Search Console·네이버 서치어드바이저 제출용 정적 사이트맵 |
| `robots.txt` | 검색엔진 크롤러 허용 규칙 및 `sitemap.xml` 경로 안내 |
| `llms.txt` | 언어 모델·에이전트용 마크다운 요약 인덱스 |
| `LICENSE` | 라이선스 고지 파일 (MIT License) |

## 배포 및 운영 체크리스트

1. `index.html` 상단 `[수정 포인트 1~3]` 주석을 찾아 제목, 설명, 핵심 기능 문구를 실제 내용으로 수정합니다.
2. GitHub 저장소 **About(톱니바퀴)** 에서 Description, Website(`https://hwkims.github.io/mitna/`), Topics 태그를 등록합니다.
3. **Settings → General → Social preview** 에 `banner.png`를 업로드합니다.
4. `https://hwkims.github.io/mitna/sitemap.xml`이 정상으로 열리는지 확인한 뒤 Google Search Console과 네이버 서치어드바이저에 등록합니다.
5. `index.html` 주석의 `google-site-verification` / `naver-site-verification` 메타 태그를 채워 소유 확인을 마칩니다.

## 로컬 확인

```bash
git clone https://github.com/hwkims/mitna.git
cd mitna
# 브라우저에서 index.html 열기 또는 간단한 로컬 서버 실행
python3 -m http.server 8000
```

## 기여 및 문의

오타 수정, 기능 제안, 버그 제보는 [Issues](https://github.com/hwkims/mitna/issues) 또는 Pull Request로 남겨주세요.

## 라이선스

이 저장소는 [MIT License](./LICENSE)를 따릅니다. (다른 오픈소스 코드·이미지를 함께 포함할 경우 해당 원저작자의 저작권 고지를 유지하세요.)
