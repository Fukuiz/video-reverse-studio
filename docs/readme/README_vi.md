<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/assets/vrs-logo-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../../docs/assets/vrs-logo-light.png">
  <img src="../../docs/assets/vrs-logo-light.png" alt="VRS: Video Reverse Studio logo" width="340">
</picture>

# VRS: Video Reverse Studio

**PhÃ¢n tÃ­ch má»i video chá»‰ trong má»™t lÆ°á»£t. Xuáº¥t bÃ n giao chuáº©n Ä‘áº¡o diá»…n.**

Má»™t skill duy nháº¥t cho phim ngÆ°á»i Ä‘Ã³ng, quáº£ng cÃ¡o, review sáº£n pháº©m, AI video, hoáº¡t hÃ¬nh 2D/3D,<br />
motion graphics vÃ  quay mÃ n hÃ¬nh â€” táº£i má»™t láº§n, phÃ¢n tÃ­ch qua bá»‘n bÆ°á»›c.

[![GitHub stars](https://img.shields.io/github/stars/Fukuiz/video-reverse-studio?style=flat-square&logo=github)](https://github.com/Fukuiz/video-reverse-studio/stargazers)
[![Apache-2.0 license](https://img.shields.io/badge/license-Apache--2.0-f4c430?style=flat-square)](../../LICENSE)
[![Python 3.12](https://img.shields.io/badge/python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)

<sub>[English](../../README.md) Â· [à¹„à¸—à¸¢](README_th.md) Â· [ç®€ä½“ä¸­æ–‡](README_zh.md) Â· [ç¹é«”ä¸­æ–‡](README_zh-TW.md) Â· [æ—¥æœ¬èªž](README_ja.md) Â· [í•œêµ­ì–´](README_ko.md) Â· **Tiáº¿ng Viá»‡t** Â· [EspaÃ±ol](README_es.md) Â· [FranÃ§ais](README_fr.md) Â· [Deutsch](README_de.md) Â· [PortuguÃªs (Brasil)](README_pt-BR.md) Â· [Bahasa Indonesia](README_id.md)</sub>

<br />

<a href="#báº¯t-Ä‘áº§u"><img alt="Báº¯t Ä‘áº§u" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="https://github.com/Fukuiz/video-reverse-studio/issues"><img alt="Issues & Feedback" src="https://img.shields.io/badge/Issues%20%26%20Feedback-5865F2?style=for-the-badge&logo=github&logoColor=white" height="40"></a> <a href="https://x.com/intent/follow?screen_name=Fukuizzz"><img alt="Follow Fukuiz on X" src="https://img.shields.io/badge/Follow%20%40Fukuizzz%20on%20X-000000?style=for-the-badge&logo=x&logoColor=white" height="40"></a>

<br /><br />

<img src="../../docs/assets/readme/hero.jpg" alt="VRS phÃ¢n tÃ­ch video tham chiáº¿u cho coding agent" width="1000" />

<sub>VRS phÃ¢n tÃ­ch video tham chiáº¿u cho AI coding agent â€” contact sheet, look lock, nhá»‹p cáº¯t vÃ  tÃ i liá»‡u Ä‘áº¡o diá»…n trong má»™t lÆ°á»£t.</sub>

</div>

## Bá»‘n giai Ä‘oáº¡n

<p align="center">
  <img src="../../docs/assets/readme/pipeline.jpg" alt="Quy trÃ¬nh 4 giai Ä‘oáº¡n cá»§a VRS: Acquire, Forensics, Direct, QA" width="900" />
</p>

1. **Acquire:** Táº£i URL má»™t láº§n báº±ng `yt-dlp` hoáº·c dÃ¹ng file cá»¥c bá»™, gá»™p keyframe thÃ nh má»™t áº£nh `survey_sheet.jpg`.
2. **Forensics:** Cháº¡y `rea-video decompose` (`--no-packaging` Ä‘á»ƒ bá» qua phá»¥ Ä‘á»/sticker), Ä‘á»c `VIDEO.md`, `video/look.md`, `video/rhythm.md`.
3. **Direct:** Viáº¿t tÃ i liá»‡u Ä‘áº¡o diá»…n theo cháº¿ Ä‘á»™ Ä‘Ã£ chá»n dá»±a trÃªn `references/shot-grammar.md`.
4. **QA:** Chá»¥p áº£nh kiá»ƒm tra báº£n xem trÆ°á»›c báº±ng Playwright qua `scripts/with_server.py`.

## Cháº¿ Ä‘á»™ bÃ n giao

| Cháº¿ Ä‘á»™ | Káº¿t quáº£ | DÃ¹ng cho |
|---|---|---|
| `prompt` | AI Video Prompt Pack | Veo, Sora, Kling, Runway, Seedance, Hailuo, MiniMax |
| `shoot` | Báº£n váº½ quay phim | MÃ¡y quay, á»‘ng kÃ­nh, sÆ¡ Ä‘á»“ Ã¡nh sÃ¡ng, mÃ u sáº¯c, nhá»‹p cáº¯t, Ä‘áº¡o cá»¥ |
| `code` | Äáº·c táº£ Remotion / Three.js / HyperFrames | Dá»±ng cáº£nh báº±ng mÃ£ nguá»“n vÃ  kiá»ƒm thá»­ báº±ng Playwright |
| `clone` | CÃ´ng thá»©c phong cÃ¡ch | Táº¡o video má»›i vá»›i ná»™i dung gá»‘c giá»¯ nguyÃªn cáº¥u trÃºc vÃ  nhá»‹p Ä‘iá»‡u |

## Minh há»a thá»±c táº¿

### Quáº£ng cÃ¡o â†’ Báº£n váº½ quay phim & sÆ¡ Ä‘á»“ Ã¡nh sÃ¡ng (`--mode shoot`)

<img src="../../docs/assets/readme/showcase-shoot.jpg" alt="VRS táº¡o sÆ¡ Ä‘á»“ Ã¡nh sÃ¡ng 3 Ä‘iá»ƒm vÃ  báº£n váº½ quay phim" width="850" />

### Motion ad â†’ Äáº·c táº£ Remotion / Three.js + Playwright QA (`--mode code`)

<img src="../../docs/assets/readme/showcase-code-qa.jpg" alt="VRS chuyá»ƒn motion ad thÃ nh mÃ£ Remotion vÃ  kiá»ƒm thá»­ báº±ng Playwright QA" width="850" />

## Báº¯t Ä‘áº§u

YÃªu cáº§u: **Python 3.12**, **ffmpeg**, **ffprobe**.

```bash
bash scripts/setup.sh --with-rea --with-playwright
```

```powershell
.\scripts\setup.ps1 --with-rea --with-playwright
```

TÃ¡c giáº£: **Fukuiz** ([X @Fukuizzz](https://x.com/Fukuizzz)) Â· Giáº¥y phÃ©p **Apache-2.0** Â· Chi tiáº¿t táº¡i [NOTICE](../../NOTICE).
