<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/assets/vrs-mark-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../../docs/assets/vrs-mark-light.png">
  <img src="../../docs/assets/vrs-mark-light.png" alt="VRS: Video Reverse Studio logo" width="340">
</picture>

# VRS: Video Reverse Studio

**모든 영상을 한 번에 역설계하고, 감독 수준의 결과물을 받아보세요.**

실사, 광고, 제품 리뷰, 영화 클립, AI 비디오, 2D/3D 애니메이션, 모션 그래픽,<br />
화면 녹화까지 — 한 번만 다운로드해 4단계로 완벽히 분석합니다.

[![GitHub stars](https://img.shields.io/github/stars/Fukuiz/video-reverse-studio?style=flat-square&logo=github)](https://github.com/Fukuiz/video-reverse-studio/stargazers)
[![Apache-2.0 license](https://img.shields.io/badge/license-Apache--2.0-f4c430?style=flat-square)](../../LICENSE)
[![Python 3.12](https://img.shields.io/badge/python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Agents](https://img.shields.io/badge/agents-Antigravity%20%7C%20Codex%20%7C%20Claude%20Code%20%7C%20Cursor-1f2937?style=flat-square)](#ai-코딩-에이전트-설치)

<sub>[English](../../README.md) · [ไทย](README_th.md) · [简体中文](README_zh.md) · [繁體中文](README_zh-TW.md) · [日本語](README_ja.md) · **한국어** · [Tiếng Việt](README_vi.md) · [Español](README_es.md) · [Français](README_fr.md) · [Deutsch](README_de.md) · [Português (Brasil)](README_pt-BR.md) · [Bahasa Indonesia](README_id.md)</sub>

<br />

<a href="#시작하기"><img alt="시작하기" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="https://github.com/Fukuiz/video-reverse-studio/issues"><img alt="Issues & Feedback" src="https://img.shields.io/badge/Issues%20%26%20Feedback-5865F2?style=for-the-badge&logo=github&logoColor=white" height="40"></a> <a href="https://x.com/intent/follow?screen_name=Fukuizzz"><img alt="Follow Fukuiz on X" src="https://img.shields.io/badge/Follow%20%40Fukuizzz%20on%20X-000000?style=for-the-badge&logo=x&logoColor=white" height="40"></a>

<br /><br />

<img src="../../docs/assets/readme/hero.jpg" alt="코딩 에이전트를 위해 레퍼런스 영상을 분석하는 VRS 쇼케이스" width="1000" />

<sub>AI 코딩 에이전트를 위해 레퍼런스 영상을 분석하는 VRS — 컨택트 시트, 룩 락, 컷 리듬, 디렉터 산출물을 한 번에 추출합니다.</sub>

</div>

## 4단계 파이프라인

<p align="center">
  <img src="../../docs/assets/readme/pipeline.jpg" alt="VRS 4단계 파이프라인: Acquire, Forensics, Direct, QA" width="900" />
</p>

1. **Acquire:** `yt-dlp`로 URL을 한 번만 다운로드하거나 로컬 파일을 불러와 중복 제거된 키프레임을 `survey_sheet.jpg` 한 장으로 생성합니다.
2. **Forensics:** `rea-video decompose`를 실행하고(`--no-packaging`으로 자막/스티커 제외 가능), `VIDEO.md`, `video/look.md`, `video/rhythm.md`만 읽어 시각 리뷰를 완료합니다.
3. **Direct:** `references/shot-grammar.md`를 바탕으로 선택한 모드의 감독 지시서를 작성합니다.
4. **QA:** Playwright로 프리뷰 스크린샷을 검증합니다(`scripts/with_server.py` 사용).

## 산출물 모드

| 모드 | 결과물 | 용도 |
|---|---|---|
| `prompt` | AI 비디오 프롬프트 팩 | Veo, Sora, Kling, Runway, Seedance, Hailuo, MiniMax |
| `shoot` | 실사 촬영 블루프린트 | 카메라, 렌즈, 키/필/림 조명 배치, 색보정, 컷 리듬, 소품 |
| `code` | Remotion / Three.js / HyperFrames 스펙 | 코드 기반 모션/3D 제작 및 Playwright 프리뷰 검증 |
| `clone` | 스타일 포뮬러 | 구조·톤·리듬·오버레이 시스템을 유지한 완전히 새로운 오리지널 영상 제작 |

## 쇼케이스

### 광고 → 실사 촬영 블루프린트 및 조명 배치도 (`--mode shoot`)

<img src="../../docs/assets/readme/showcase-shoot.jpg" alt="VRS 실사 촬영 블루프린트 및 3점 조명 배치도 쇼케이스" width="850" />

### 모션 광고 → Remotion / Three.js 스펙 + Playwright QA (`--mode code`)

<img src="../../docs/assets/readme/showcase-code-qa.jpg" alt="VRS Remotion 코드 스펙 및 Playwright QA 검증 쇼케이스" width="850" />

## 시작하기

필수 환경: **Python 3.12**, **ffmpeg**, **ffprobe**

```bash
bash scripts/setup.sh
bash scripts/setup.sh --install
bash scripts/setup.sh --with-rea
bash scripts/setup.sh --with-playwright
```

```powershell
.\scripts\setup.ps1
.\scripts\setup.ps1 --install
.\scripts\setup.ps1 --with-rea
.\scripts\setup.ps1 --with-playwright
```

### AI 코딩 에이전트 설치

- **Antigravity:** `~/.gemini/config/skills/video-reverse-studio`
- **Codex:** `~/.codex/skills/video-reverse-studio`
- **Claude Code:** `~/.claude/skills/video-reverse-studio`
- **Cursor:** `~/.cursor/skills/video-reverse-studio`

## 라이선스 및 크레딧

제작: **Fukuiz** ([X @Fukuizzz](https://x.com/Fukuizzz)) · **Apache-2.0** · 상세 내역: [NOTICE](../../NOTICE)
