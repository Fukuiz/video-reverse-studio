<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/assets/vrs-logo-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../../docs/assets/vrs-logo-light.png">
  <img src="../../docs/assets/vrs-logo-light.png" alt="VRS: Video Reverse Studio logo" width="340">
</picture>

# VRS: Video Reverse Studio

**ä¸€æ¬¡è§£æžä»»æ„å½±ç‰‡ï¼Œç›´æŽ¥äº¤ä»˜å°Žæ¼”ç´šæˆæžœã€‚**

å–®ä¸€æŠ€èƒ½æ¶µè“‹å¯¦æ‹ã€å»£å‘Šã€ç”¢å“è©•æ¸¬ã€å½±è¦–ç‰‡æ®µã€AI å½±ç‰‡ã€2D/3D å‹•ç•«ã€<br />
å‹•æ…‹åœ–å½¢èˆ‡èž¢å¹•éŒ„å½± â€”â€” åƒ…éœ€ä¸‹è¼‰ä¸€æ¬¡ï¼Œå››éšŽæ®µå®Œæˆå°ˆæ¥­æ‹†è§£ã€‚

[![GitHub stars](https://img.shields.io/github/stars/Fukuiz/video-reverse-studio?style=flat-square&logo=github)](https://github.com/Fukuiz/video-reverse-studio/stargazers)
[![Apache-2.0 license](https://img.shields.io/badge/license-Apache--2.0-f4c430?style=flat-square)](../../LICENSE)
[![Python 3.12](https://img.shields.io/badge/python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Agents](https://img.shields.io/badge/agents-Antigravity%20%7C%20Codex%20%7C%20Claude%20Code%20%7C%20Cursor-1f2937?style=flat-square)](#ç‚º-ai-ç·¨ç¨‹åŠ©æ‰‹å®‰è£)

<sub>[English](../../README.md) Â· [à¹„à¸—à¸¢](README_th.md) Â· [ç®€ä½“ä¸­æ–‡](README_zh.md) Â· **ç¹é«”ä¸­æ–‡** Â· [æ—¥æœ¬èªž](README_ja.md) Â· [í•œêµ­ì–´](README_ko.md) Â· [Tiáº¿ng Viá»‡t](README_vi.md) Â· [EspaÃ±ol](README_es.md) Â· [FranÃ§ais](README_fr.md) Â· [Deutsch](README_de.md) Â· [PortuguÃªs (Brasil)](README_pt-BR.md) Â· [Bahasa Indonesia](README_id.md)</sub>

<br />

<a href="#å¿«é€Ÿé–‹å§‹"><img alt="å¿«é€Ÿé–‹å§‹" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="https://github.com/Fukuiz/video-reverse-studio/issues"><img alt="Issues & Feedback" src="https://img.shields.io/badge/Issues%20%26%20Feedback-5865F2?style=for-the-badge&logo=github&logoColor=white" height="40"></a> <a href="https://x.com/intent/follow?screen_name=Fukuizzz"><img alt="Follow Fukuiz on X" src="https://img.shields.io/badge/Follow%20%40Fukuizzz%20on%20X-000000?style=for-the-badge&logo=x&logoColor=white" height="40"></a>

<br /><br />

<img src="../../docs/assets/readme/hero.jpg" alt="VRS ç‚ºç·¨ç¨‹åŠ©æ‰‹è§£æžå½±ç‰‡ä¸¦ç”Ÿæˆå°Žæ¼”æç¤ºè©žèˆ‡åˆ†é¡" width="1000" />

<sub>VRS æ­£åœ¨ç‚º AI ç·¨ç¨‹åŠ©æ‰‹é€†å‘è§£æžåƒè€ƒå½±ç‰‡ â€”â€” ä¸€æ¬¡ç”¢å‡ºåˆ†é¡æŽ¥è§¸è¡¨ã€å½±èª¿éŽ–å®šã€å‰ªè¼¯ç¯€å¥èˆ‡å°Žæ¼”äº¤ä»˜ä»¶ã€‚</sub>

</div>

## VRS èƒ½åšä»€éº¼

åœ¨å½±ç‰‡ä¸­çœ‹åˆ°å–œæ­¡çš„é‹é¡ã€å‰ªè¼¯ç¯€å¥æˆ–å…‰å½±è³ªæ„Ÿï¼Ÿè®“ä½ çš„ AI ç·¨ç¨‹åŠ©æ‰‹å‘¼å« **VRS (Video Reverse Studio)** å³å¯æ·±å…¥è§£æžã€‚å®ƒåªéœ€ä¸‹è¼‰ä¸€æ¬¡å½±ç‰‡ï¼Œå°‡åŽ»é‡å¾Œçš„é—œéµå¹€åˆæˆç‚ºå–®å¼µæŽ¥è§¸è¡¨ï¼ŒåŸ·è¡Œç•«é¢å–è­‰ï¼Œä¸¦è½‰åŒ–ç‚ºå¯åŸ·è¡Œçš„å°Žæ¼”ç´šæ–¹æ¡ˆã€‚

æ”¯æ´ **å¯¦æ‹ã€å»£å‘Šã€ç”¢å“è©•æ¸¬ã€å½±è¦–ç‰‡æ®µã€AI å½±ç‰‡ã€2D/3D å‹•ç•«ã€å‹•æ…‹åœ–å½¢èˆ‡èž¢å¹•éŒ„å½±**ã€‚

## å››å€‹éšŽæ®µ

<p align="center">
  <img src="../../docs/assets/readme/pipeline.jpg" alt="VRS å››éšŽæ®µæµç¨‹ï¼šAcquireã€Forensicsã€Directã€QA" width="900" />
</p>

1. **Acquireï¼ˆæŽ¡é›†ï¼‰ï¼š** ä½¿ç”¨ `yt-dlp` ä¸€æ¬¡ä¸‹è¼‰ç¶²å€æˆ–è®€å–æœ¬æ©Ÿæª”æ¡ˆï¼ŒåŽ»é‡é—œéµå¹€å¾Œç”Ÿæˆå–®å¼µ `survey_sheet.jpg`ï¼ˆæ¯æ ¼æ™‚é–“æˆ³è¨˜æ–¼ `survey.json`ï¼‰ã€‚
2. **Forensicsï¼ˆå–è­‰ï¼‰ï¼š** å°‡å½±ç‰‡äº¤çµ¦ `rea-video decompose`ï¼ˆåŠ ä¸Š `--no-packaging` å¯ç•¥éŽå­—å¹•èˆ‡è²¼ç´™ï¼‰ï¼Œåƒ…è®€å– `VIDEO.md`ã€`video/look.md` èˆ‡ `video/rhythm.md` ä¸¦å®Œæˆè¦–è¦ºè¤‡æ ¸ã€‚
3. **Directï¼ˆåŸ·å°Žï¼‰ï¼š** çµåˆ `references/shot-grammar.md`ï¼Œä¾æ‰€é¸æ¨¡å¼è¼¸å‡ºå°Žæ¼”ç´šæ–¹æ¡ˆã€‚
4. **QAï¼ˆå“ç®¡ï¼‰ï¼š** ä½¿ç”¨ Playwright æ“·å–é è¦½ç•«é¢ï¼Œé–‹ç™¼ä¼ºæœå™¨é€éŽ `scripts/with_server.py` ç®¡ç†ã€‚

## äº¤ä»˜æ¨¡å¼

| æ¨¡å¼ | ç”¢å‡ºå…§å®¹ | é©ç”¨æƒ…å¢ƒ |
|---|---|---|
| `prompt` | AI å½±ç‰‡æç¤ºè©žåŒ… | é©ç”¨æ–¼ Veoã€Soraã€Klingã€Runwayã€Seedanceã€Hailuoã€MiniMax |
| `shoot` | å¯¦æ‹åˆ†é¡èˆ‡ç‡ˆå…‰è—åœ– | æ©Ÿä½ã€é¡é ­ç„¦æ®µã€ä¸»/è¼”/è¼ªå»“å…‰é…ç½®ã€èª¿è‰²ã€å‰ªè¼¯ç¯€å¥ã€é“å…· |
| `code` | Remotion / Three.js / HyperFrames è¦æ ¼ | ä»¥ç¨‹å¼ç¢¼å»ºæ§‹å‹•æ…‹/3D å ´æ™¯ä¸¦ç”¨ Playwright é©—è­‰é è¦½ |
| `clone` | é¢¨æ ¼é…æ–¹ | å…¨æ–°åŽŸå‰µå…§å®¹é‡ç¾ç›¸åŒçµæ§‹ã€å½±èª¿ã€ç¯€å¥èˆ‡ç–ŠåŠ åœ–å½¢ç³»çµ± |

> **åŽŸå‰µåŽŸå‰‡ï¼š** `clone` æ¨¡å¼åŠä¾†è‡ªéžè‡ªæœ‰å½±ç‰‡çš„æç¤ºè©žï¼Œåƒ…å°‡æŠ€æ³•ã€å…‰å½±èˆ‡ç¯€å¥å¥—ç”¨æ–¼**å…¨æ–°ä¸»é«”ã€å°ç™½ã€æ¨™èªŒèˆ‡é…æ¨‚**ï¼Œçµ•ä¸è¤‡è£½åŽŸç‰‡è§’è‰²ã€å•†æ¨™æˆ–éŸ³è¨Šã€‚

## æ¡ˆä¾‹å±•ç¤º

### å»£å‘Šç‰‡ â†’ å¯¦æ‹åˆ†é¡èˆ‡ç‡ˆå…‰è—åœ–ï¼ˆ`--mode shoot`ï¼‰

<img src="../../docs/assets/readme/showcase-shoot.jpg" alt="VRS å°‡å»£å‘Šç‰‡è§£æžç‚ºä¸‰é»žå¸ƒå…‰åœ–ã€35mm æ©Ÿä½èˆ‡èª¿è‰²ç›¤" width="850" />

### å‹•æ…‹å»£å‘Š â†’ Remotion / Three.js è¦æ ¼ + Playwright QAï¼ˆ`--mode code`ï¼‰

<img src="../../docs/assets/readme/showcase-code-qa.jpg" alt="VRS å°‡å‹•æ…‹åœ–å½¢è½‰ç‚º Remotion ç¨‹å¼ç¢¼ä¸¦å®Œæˆ Playwright QA é—œéµå¹€é©—è­‰" width="850" />

## å¿«é€Ÿé–‹å§‹

### å…ˆæ±ºæ¢ä»¶

- **Python 3.12**ï¼ˆèˆ‡ `rea-video` å”åŒæ”¯æ´çš„ç‰ˆæœ¬ï¼‰
- **ffmpeg** èˆ‡ **ffprobe**

**macOS / Linuxï¼š**

```bash
bash scripts/setup.sh
bash scripts/setup.sh --install          # è‹¥ç¼ºå°‘ yt-dlp å‰‡å®‰è£
bash scripts/setup.sh --with-rea         # å¾ž GitHub å®‰è£ rea-video
bash scripts/setup.sh --with-playwright  # å®‰è£ Playwright èˆ‡ Chromium
```

**Windows (PowerShell)ï¼š**

```powershell
.\scripts\setup.ps1
.\scripts\setup.ps1 --install          # è‹¥ç¼ºå°‘ yt-dlp å‰‡å®‰è£
.\scripts\setup.ps1 --with-rea         # å¾ž GitHub å®‰è£ rea-video
.\scripts\setup.ps1 --with-playwright  # å®‰è£ Playwright èˆ‡ Chromium
```

### ç‚º AI ç·¨ç¨‹åŠ©æ‰‹å®‰è£

å°‡å„²å­˜åº«è¤‡è£½åˆ°å°æ‡‰åŠ©æ‰‹çš„æŠ€èƒ½ç›®éŒ„ï¼š

- **Antigravityï¼š** `~/.gemini/config/skills/video-reverse-studio` *ï¼ˆæˆ–å°ˆæ¡ˆ `.agents/skills/video-reverse-studio`ï¼‰*
- **Codexï¼š** `~/.codex/skills/video-reverse-studio` *ï¼ˆæˆ– `.agents/skills/video-reverse-studio`ï¼‰*
- **Claude Codeï¼š** `~/.claude/skills/video-reverse-studio`
- **Cursorï¼š** `~/.cursor/skills/video-reverse-studio` *ï¼ˆæˆ–å°ˆæ¡ˆ `.cursor/skills/video-reverse-studio`ï¼‰*

```bash
git clone https://github.com/Fukuiz/video-reverse-studio.git ~/.gemini/config/skills/video-reverse-studio
```

## ä½¿ç”¨ç¯„ä¾‹

```bash
python3 scripts/vrs.py run "https://example.com/clip.mp4" -o out/job --mode prompt --no-packaging
python3 scripts/vrs.py qa --html out/job/preview.html --times 0,1.5,3 -o out/job/qa
```

é–‹å•Ÿ `survey_sheet.jpg` å³å¯ä¸€è¦½å…¨ç‰‡ï¼Œæ¯æ ¼æ™‚é–“ä½æ–¼ `survey.json`ã€‚

## æŽˆæ¬Šèˆ‡è‡´è¬

ä½œè€…ï¼š**Fukuiz** ([X @Fukuizzz](https://x.com/Fukuizzz))

æŽ¡ç”¨ **Apache-2.0** æŽˆæ¬Šï¼Œå®Œæ•´æ­¸å±¬èªªæ˜Žè¦‹ [NOTICE](../../NOTICE) èˆ‡ [`THIRD_PARTY_LICENSES/`](../../THIRD_PARTY_LICENSES)ã€‚é¡é ­èªžæ³•è‡´è¬ Adrian Punk (`@AdrianPunk115`)ã€‚
