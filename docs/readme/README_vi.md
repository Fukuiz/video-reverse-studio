<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/assets/vrs-mark-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../../docs/assets/vrs-mark-light.png">
  <img src="../../docs/assets/vrs-mark-light.png" alt="VRS: Video Reverse Studio logo" width="340">
</picture>

# VRS: Video Reverse Studio

**PhÃƒÂ¢n tÃƒÂ­ch mÃ¡Â»Âi video chÃ¡Â»â€° trong mÃ¡Â»â„¢t lÃ†Â°Ã¡Â»Â£t. XuÃ¡ÂºÂ¥t bÃƒÂ n giao chuÃ¡ÂºÂ©n Ã„â€˜Ã¡ÂºÂ¡o diÃ¡Â»â€¦n.**

MÃ¡Â»â„¢t skill duy nhÃ¡ÂºÂ¥t cho phim ngÃ†Â°Ã¡Â»Âi Ã„â€˜ÃƒÂ³ng, quÃ¡ÂºÂ£ng cÃƒÂ¡o, review sÃ¡ÂºÂ£n phÃ¡ÂºÂ©m, AI video, hoÃ¡ÂºÂ¡t hÃƒÂ¬nh 2D/3D,<br />
motion graphics vÃƒÂ  quay mÃƒÂ n hÃƒÂ¬nh Ã¢â‚¬â€ tÃ¡ÂºÂ£i mÃ¡Â»â„¢t lÃ¡ÂºÂ§n, phÃƒÂ¢n tÃƒÂ­ch qua bÃ¡Â»â€˜n bÃ†Â°Ã¡Â»â€ºc.

[![GitHub stars](https://img.shields.io/github/stars/Fukuiz/video-reverse-studio?style=flat-square&logo=github)](https://github.com/Fukuiz/video-reverse-studio/stargazers)
[![Apache-2.0 license](https://img.shields.io/badge/license-Apache--2.0-f4c430?style=flat-square)](../../LICENSE)
[![Python 3.12](https://img.shields.io/badge/python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)

<sub>[English](../../README.md) Ã‚Â· [Ã Â¹â€žÃ Â¸â€”Ã Â¸Â¢](README_th.md) Ã‚Â· [Ã§Â®â‚¬Ã¤Â½â€œÃ¤Â¸Â­Ã¦â€“â€¡](README_zh.md) Ã‚Â· [Ã§Â¹ÂÃ©Â«â€Ã¤Â¸Â­Ã¦â€“â€¡](README_zh-TW.md) Ã‚Â· [Ã¦â€”Â¥Ã¦Å“Â¬Ã¨ÂªÅ¾](README_ja.md) Ã‚Â· [Ã­â€¢Å“ÃªÂµÂ­Ã¬â€“Â´](README_ko.md) Ã‚Â· **TiÃ¡ÂºÂ¿ng ViÃ¡Â»â€¡t** Ã‚Â· [EspaÃƒÂ±ol](README_es.md) Ã‚Â· [FranÃƒÂ§ais](README_fr.md) Ã‚Â· [Deutsch](README_de.md) Ã‚Â· [PortuguÃƒÂªs (Brasil)](README_pt-BR.md) Ã‚Â· [Bahasa Indonesia](README_id.md)</sub>

<br />

<a href="#bÃ¡ÂºÂ¯t-Ã„â€˜Ã¡ÂºÂ§u"><img alt="BÃ¡ÂºÂ¯t Ã„â€˜Ã¡ÂºÂ§u" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="https://github.com/Fukuiz/video-reverse-studio/issues"><img alt="Issues & Feedback" src="https://img.shields.io/badge/Issues%20%26%20Feedback-5865F2?style=for-the-badge&logo=github&logoColor=white" height="40"></a> <a href="https://x.com/intent/follow?screen_name=Fukuizzz"><img alt="Follow Fukuiz on X" src="https://img.shields.io/badge/Follow%20%40Fukuizzz%20on%20X-000000?style=for-the-badge&logo=x&logoColor=white" height="40"></a>

<br /><br />

<img src="../../docs/assets/readme/hero.jpg" alt="VRS phÃƒÂ¢n tÃƒÂ­ch video tham chiÃ¡ÂºÂ¿u cho coding agent" width="1000" />

<sub>VRS phÃƒÂ¢n tÃƒÂ­ch video tham chiÃ¡ÂºÂ¿u cho AI coding agent Ã¢â‚¬â€ contact sheet, look lock, nhÃ¡Â»â€¹p cÃ¡ÂºÂ¯t vÃƒÂ  tÃƒÂ i liÃ¡Â»â€¡u Ã„â€˜Ã¡ÂºÂ¡o diÃ¡Â»â€¦n trong mÃ¡Â»â„¢t lÃ†Â°Ã¡Â»Â£t.</sub>

</div>

## BÃ¡Â»â€˜n giai Ã„â€˜oÃ¡ÂºÂ¡n

<p align="center">
  <img src="../../docs/assets/readme/pipeline.jpg" alt="Quy trÃƒÂ¬nh 4 giai Ã„â€˜oÃ¡ÂºÂ¡n cÃ¡Â»Â§a VRS: Acquire, Forensics, Direct, QA" width="900" />
</p>

1. **Acquire:** TÃ¡ÂºÂ£i URL mÃ¡Â»â„¢t lÃ¡ÂºÂ§n bÃ¡ÂºÂ±ng `yt-dlp` hoÃ¡ÂºÂ·c dÃƒÂ¹ng file cÃ¡Â»Â¥c bÃ¡Â»â„¢, gÃ¡Â»â„¢p keyframe thÃƒÂ nh mÃ¡Â»â„¢t Ã¡ÂºÂ£nh `survey_sheet.jpg`.
2. **Forensics:** ChÃ¡ÂºÂ¡y `rea-video decompose` (`--no-packaging` Ã„â€˜Ã¡Â»Æ’ bÃ¡Â»Â qua phÃ¡Â»Â¥ Ã„â€˜Ã¡Â»Â/sticker), Ã„â€˜Ã¡Â»Âc `VIDEO.md`, `video/look.md`, `video/rhythm.md`.
3. **Direct:** ViÃ¡ÂºÂ¿t tÃƒÂ i liÃ¡Â»â€¡u Ã„â€˜Ã¡ÂºÂ¡o diÃ¡Â»â€¦n theo chÃ¡ÂºÂ¿ Ã„â€˜Ã¡Â»â„¢ Ã„â€˜ÃƒÂ£ chÃ¡Â»Ân dÃ¡Â»Â±a trÃƒÂªn `references/shot-grammar.md`.
4. **QA:** ChÃ¡Â»Â¥p Ã¡ÂºÂ£nh kiÃ¡Â»Æ’m tra bÃ¡ÂºÂ£n xem trÃ†Â°Ã¡Â»â€ºc bÃ¡ÂºÂ±ng Playwright qua `scripts/with_server.py`.

## ChÃ¡ÂºÂ¿ Ã„â€˜Ã¡Â»â„¢ bÃƒÂ n giao

| ChÃ¡ÂºÂ¿ Ã„â€˜Ã¡Â»â„¢ | KÃ¡ÂºÂ¿t quÃ¡ÂºÂ£ | DÃƒÂ¹ng cho |
|---|---|---|
| `prompt` | AI Video Prompt Pack | Veo, Sora, Kling, Runway, Seedance, Hailuo, MiniMax |
| `shoot` | BÃ¡ÂºÂ£n vÃ¡ÂºÂ½ quay phim | MÃƒÂ¡y quay, Ã¡Â»â€˜ng kÃƒÂ­nh, sÃ†Â¡ Ã„â€˜Ã¡Â»â€œ ÃƒÂ¡nh sÃƒÂ¡ng, mÃƒÂ u sÃ¡ÂºÂ¯c, nhÃ¡Â»â€¹p cÃ¡ÂºÂ¯t, Ã„â€˜Ã¡ÂºÂ¡o cÃ¡Â»Â¥ |
| `code` | Ã„ÂÃ¡ÂºÂ·c tÃ¡ÂºÂ£ Remotion / Three.js / HyperFrames | DÃ¡Â»Â±ng cÃ¡ÂºÂ£nh bÃ¡ÂºÂ±ng mÃƒÂ£ nguÃ¡Â»â€œn vÃƒÂ  kiÃ¡Â»Æ’m thÃ¡Â»Â­ bÃ¡ÂºÂ±ng Playwright |
| `clone` | CÃƒÂ´ng thÃ¡Â»Â©c phong cÃƒÂ¡ch | TÃ¡ÂºÂ¡o video mÃ¡Â»â€ºi vÃ¡Â»â€ºi nÃ¡Â»â„¢i dung gÃ¡Â»â€˜c giÃ¡Â»Â¯ nguyÃƒÂªn cÃ¡ÂºÂ¥u trÃƒÂºc vÃƒÂ  nhÃ¡Â»â€¹p Ã„â€˜iÃ¡Â»â€¡u |

## Minh hÃ¡Â»Âa thÃ¡Â»Â±c tÃ¡ÂºÂ¿

### QuÃ¡ÂºÂ£ng cÃƒÂ¡o Ã¢â€ â€™ BÃ¡ÂºÂ£n vÃ¡ÂºÂ½ quay phim & sÃ†Â¡ Ã„â€˜Ã¡Â»â€œ ÃƒÂ¡nh sÃƒÂ¡ng (`--mode shoot`)

<img src="../../docs/assets/readme/showcase-shoot.jpg" alt="VRS tÃ¡ÂºÂ¡o sÃ†Â¡ Ã„â€˜Ã¡Â»â€œ ÃƒÂ¡nh sÃƒÂ¡ng 3 Ã„â€˜iÃ¡Â»Æ’m vÃƒÂ  bÃ¡ÂºÂ£n vÃ¡ÂºÂ½ quay phim" width="850" />

### Motion ad Ã¢â€ â€™ Ã„ÂÃ¡ÂºÂ·c tÃ¡ÂºÂ£ Remotion / Three.js + Playwright QA (`--mode code`)

<img src="../../docs/assets/readme/showcase-code-qa.jpg" alt="VRS chuyÃ¡Â»Æ’n motion ad thÃƒÂ nh mÃƒÂ£ Remotion vÃƒÂ  kiÃ¡Â»Æ’m thÃ¡Â»Â­ bÃ¡ÂºÂ±ng Playwright QA" width="850" />

## BÃ¡ÂºÂ¯t Ã„â€˜Ã¡ÂºÂ§u

YÃƒÂªu cÃ¡ÂºÂ§u: **Python 3.12**, **ffmpeg**, **ffprobe**.

```bash
bash scripts/setup.sh --with-rea --with-playwright
```

```powershell
.\scripts\setup.ps1 --with-rea --with-playwright
```

TÃƒÂ¡c giÃ¡ÂºÂ£: **Fukuiz** ([X @Fukuizzz](https://x.com/Fukuizzz)) Ã‚Â· GiÃ¡ÂºÂ¥y phÃƒÂ©p **Apache-2.0** Ã‚Â· Chi tiÃ¡ÂºÂ¿t tÃ¡ÂºÂ¡i [NOTICE](../../NOTICE).
