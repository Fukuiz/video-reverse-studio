<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/assets/vrs-logo-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../../docs/assets/vrs-logo-light.png">
  <img src="../../docs/assets/vrs-logo-light.png" alt="VRS: Video Reverse Studio logo" width="340">
</picture>

# VRS: Video Reverse Studio

**ëª¨ë“  ì˜ìƒì„ í•œ ë²ˆì— ì—­ì„¤ê³„í•˜ê³ , ê°ë… ìˆ˜ì¤€ì˜ ê²°ê³¼ë¬¼ì„ ë°›ì•„ë³´ì„¸ìš”.**

ì‹¤ì‚¬, ê´‘ê³ , ì œí’ˆ ë¦¬ë·°, ì˜í™” í´ë¦½, AI ë¹„ë””ì˜¤, 2D/3D ì• ë‹ˆë©”ì´ì…˜, ëª¨ì…˜ ê·¸ëž˜í”½,<br />
í™”ë©´ ë…¹í™”ê¹Œì§€ â€” í•œ ë²ˆë§Œ ë‹¤ìš´ë¡œë“œí•´ 4ë‹¨ê³„ë¡œ ì™„ë²½ížˆ ë¶„ì„í•©ë‹ˆë‹¤.

[![GitHub stars](https://img.shields.io/github/stars/Fukuiz/video-reverse-studio?style=flat-square&logo=github)](https://github.com/Fukuiz/video-reverse-studio/stargazers)
[![Apache-2.0 license](https://img.shields.io/badge/license-Apache--2.0-f4c430?style=flat-square)](../../LICENSE)
[![Python 3.12](https://img.shields.io/badge/python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Agents](https://img.shields.io/badge/agents-Antigravity%20%7C%20Codex%20%7C%20Claude%20Code%20%7C%20Cursor-1f2937?style=flat-square)](#ai-ì½”ë”©-ì—ì´ì „íŠ¸-ì„¤ì¹˜)

<sub>[English](../../README.md) Â· [à¹„à¸—à¸¢](README_th.md) Â· [ç®€ä½“ä¸­æ–‡](README_zh.md) Â· [ç¹é«”ä¸­æ–‡](README_zh-TW.md) Â· [æ—¥æœ¬èªž](README_ja.md) Â· **í•œêµ­ì–´** Â· [Tiáº¿ng Viá»‡t](README_vi.md) Â· [EspaÃ±ol](README_es.md) Â· [FranÃ§ais](README_fr.md) Â· [Deutsch](README_de.md) Â· [PortuguÃªs (Brasil)](README_pt-BR.md) Â· [Bahasa Indonesia](README_id.md)</sub>

<br />

<a href="#ì‹œìž‘í•˜ê¸°"><img alt="ì‹œìž‘í•˜ê¸°" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="https://github.com/Fukuiz/video-reverse-studio/issues"><img alt="Issues & Feedback" src="https://img.shields.io/badge/Issues%20%26%20Feedback-5865F2?style=for-the-badge&logo=github&logoColor=white" height="40"></a> <a href="https://x.com/intent/follow?screen_name=Fukuizzz"><img alt="Follow Fukuiz on X" src="https://img.shields.io/badge/Follow%20%40Fukuizzz%20on%20X-000000?style=for-the-badge&logo=x&logoColor=white" height="40"></a>

<br /><br />

<img src="../../docs/assets/readme/hero.jpg" alt="ì½”ë”© ì—ì´ì „íŠ¸ë¥¼ ìœ„í•´ ë ˆí¼ëŸ°ìŠ¤ ì˜ìƒì„ ë¶„ì„í•˜ëŠ” VRS ì‡¼ì¼€ì´ìŠ¤" width="1000" />

<sub>AI ì½”ë”© ì—ì´ì „íŠ¸ë¥¼ ìœ„í•´ ë ˆí¼ëŸ°ìŠ¤ ì˜ìƒì„ ë¶„ì„í•˜ëŠ” VRS â€” ì»¨íƒíŠ¸ ì‹œíŠ¸, ë£© ë½, ì»· ë¦¬ë“¬, ë””ë ‰í„° ì‚°ì¶œë¬¼ì„ í•œ ë²ˆì— ì¶”ì¶œí•©ë‹ˆë‹¤.</sub>

</div>

## 4ë‹¨ê³„ íŒŒì´í”„ë¼ì¸

<p align="center">
  <img src="../../docs/assets/readme/pipeline.jpg" alt="VRS 4ë‹¨ê³„ íŒŒì´í”„ë¼ì¸: Acquire, Forensics, Direct, QA" width="900" />
</p>

1. **Acquire:** `yt-dlp`ë¡œ URLì„ í•œ ë²ˆë§Œ ë‹¤ìš´ë¡œë“œí•˜ê±°ë‚˜ ë¡œì»¬ íŒŒì¼ì„ ë¶ˆëŸ¬ì™€ ì¤‘ë³µ ì œê±°ëœ í‚¤í”„ë ˆìž„ì„ `survey_sheet.jpg` í•œ ìž¥ìœ¼ë¡œ ìƒì„±í•©ë‹ˆë‹¤.
2. **Forensics:** `rea-video decompose`ë¥¼ ì‹¤í–‰í•˜ê³ (`--no-packaging`ìœ¼ë¡œ ìžë§‰/ìŠ¤í‹°ì»¤ ì œì™¸ ê°€ëŠ¥), `VIDEO.md`, `video/look.md`, `video/rhythm.md`ë§Œ ì½ì–´ ì‹œê° ë¦¬ë·°ë¥¼ ì™„ë£Œí•©ë‹ˆë‹¤.
3. **Direct:** `references/shot-grammar.md`ë¥¼ ë°”íƒ•ìœ¼ë¡œ ì„ íƒí•œ ëª¨ë“œì˜ ê°ë… ì§€ì‹œì„œë¥¼ ìž‘ì„±í•©ë‹ˆë‹¤.
4. **QA:** Playwrightë¡œ í”„ë¦¬ë·° ìŠ¤í¬ë¦°ìƒ·ì„ ê²€ì¦í•©ë‹ˆë‹¤(`scripts/with_server.py` ì‚¬ìš©).

## ì‚°ì¶œë¬¼ ëª¨ë“œ

| ëª¨ë“œ | ê²°ê³¼ë¬¼ | ìš©ë„ |
|---|---|---|
| `prompt` | AI ë¹„ë””ì˜¤ í”„ë¡¬í”„íŠ¸ íŒ© | Veo, Sora, Kling, Runway, Seedance, Hailuo, MiniMax |
| `shoot` | ì‹¤ì‚¬ ì´¬ì˜ ë¸”ë£¨í”„ë¦°íŠ¸ | ì¹´ë©”ë¼, ë Œì¦ˆ, í‚¤/í•„/ë¦¼ ì¡°ëª… ë°°ì¹˜, ìƒ‰ë³´ì •, ì»· ë¦¬ë“¬, ì†Œí’ˆ |
| `code` | Remotion / Three.js / HyperFrames ìŠ¤íŽ™ | ì½”ë“œ ê¸°ë°˜ ëª¨ì…˜/3D ì œìž‘ ë° Playwright í”„ë¦¬ë·° ê²€ì¦ |
| `clone` | ìŠ¤íƒ€ì¼ í¬ë®¬ëŸ¬ | êµ¬ì¡°Â·í†¤Â·ë¦¬ë“¬Â·ì˜¤ë²„ë ˆì´ ì‹œìŠ¤í…œì„ ìœ ì§€í•œ ì™„ì „ížˆ ìƒˆë¡œìš´ ì˜¤ë¦¬ì§€ë„ ì˜ìƒ ì œìž‘ |

## ì‡¼ì¼€ì´ìŠ¤

### ê´‘ê³  â†’ ì‹¤ì‚¬ ì´¬ì˜ ë¸”ë£¨í”„ë¦°íŠ¸ ë° ì¡°ëª… ë°°ì¹˜ë„ (`--mode shoot`)

<img src="../../docs/assets/readme/showcase-shoot.jpg" alt="VRS ì‹¤ì‚¬ ì´¬ì˜ ë¸”ë£¨í”„ë¦°íŠ¸ ë° 3ì  ì¡°ëª… ë°°ì¹˜ë„ ì‡¼ì¼€ì´ìŠ¤" width="850" />

### ëª¨ì…˜ ê´‘ê³  â†’ Remotion / Three.js ìŠ¤íŽ™ + Playwright QA (`--mode code`)

<img src="../../docs/assets/readme/showcase-code-qa.jpg" alt="VRS Remotion ì½”ë“œ ìŠ¤íŽ™ ë° Playwright QA ê²€ì¦ ì‡¼ì¼€ì´ìŠ¤" width="850" />

## ì‹œìž‘í•˜ê¸°

í•„ìˆ˜ í™˜ê²½: **Python 3.12**, **ffmpeg**, **ffprobe**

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

### AI ì½”ë”© ì—ì´ì „íŠ¸ ì„¤ì¹˜

- **Antigravity:** `~/.gemini/config/skills/video-reverse-studio`
- **Codex:** `~/.codex/skills/video-reverse-studio`
- **Claude Code:** `~/.claude/skills/video-reverse-studio`
- **Cursor:** `~/.cursor/skills/video-reverse-studio`

## ë¼ì´ì„ ìŠ¤ ë° í¬ë ˆë”§

ì œìž‘: **Fukuiz** ([X @Fukuizzz](https://x.com/Fukuizzz)) Â· **Apache-2.0** Â· ìƒì„¸ ë‚´ì—­: [NOTICE](../../NOTICE)
