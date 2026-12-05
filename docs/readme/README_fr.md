<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/assets/vrs-mark-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../../docs/assets/vrs-mark-light.png">
  <img src="../../docs/assets/vrs-mark-light.png" alt="VRS: Video Reverse Studio logo" width="340">
</picture>

# VRS: Video Reverse Studio

**Analysez n'importe quelle vidÃƒÂ©o en une passe. Livrez des spÃƒÂ©cifications de rÃƒÂ©alisateur.**

Une seule skill pour prise de vue rÃƒÂ©elle, publicitÃƒÂ©s, tests produits, cinÃƒÂ©ma, vidÃƒÂ©o IA, animation 2D/3D,<br />
motion design et captures d'ÃƒÂ©cran Ã¢â‚¬â€ tÃƒÂ©lÃƒÂ©chargÃƒÂ©e une fois, analysÃƒÂ©e en quatre ÃƒÂ©tapes.

[![GitHub stars](https://img.shields.io/github/stars/Fukuiz/video-reverse-studio?style=flat-square&logo=github)](https://github.com/Fukuiz/video-reverse-studio/stargazers)
[![Apache-2.0 license](https://img.shields.io/badge/license-Apache--2.0-f4c430?style=flat-square)](../../LICENSE)
[![Python 3.12](https://img.shields.io/badge/python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)

<sub>[English](../../README.md) Ã‚Â· [Ã Â¹â€žÃ Â¸â€”Ã Â¸Â¢](README_th.md) Ã‚Â· [Ã§Â®â‚¬Ã¤Â½â€œÃ¤Â¸Â­Ã¦â€“â€¡](README_zh.md) Ã‚Â· [Ã§Â¹ÂÃ©Â«â€Ã¤Â¸Â­Ã¦â€“â€¡](README_zh-TW.md) Ã‚Â· [Ã¦â€”Â¥Ã¦Å“Â¬Ã¨ÂªÅ¾](README_ja.md) Ã‚Â· [Ã­â€¢Å“ÃªÂµÂ­Ã¬â€“Â´](README_ko.md) Ã‚Â· [TiÃ¡ÂºÂ¿ng ViÃ¡Â»â€¡t](README_vi.md) Ã‚Â· [EspaÃƒÂ±ol](README_es.md) Ã‚Â· **FranÃƒÂ§ais** Ã‚Â· [Deutsch](README_de.md) Ã‚Â· [PortuguÃƒÂªs (Brasil)](README_pt-BR.md) Ã‚Â· [Bahasa Indonesia](README_id.md)</sub>

<br />

<a href="#dÃƒÂ©marrer"><img alt="DÃƒÂ©marrer" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="https://github.com/Fukuiz/video-reverse-studio/issues"><img alt="Issues & Feedback" src="https://img.shields.io/badge/Issues%20%26%20Feedback-5865F2?style=for-the-badge&logo=github&logoColor=white" height="40"></a> <a href="https://x.com/intent/follow?screen_name=Fukuizzz"><img alt="Follow Fukuiz on X" src="https://img.shields.io/badge/Follow%20%40Fukuizzz%20on%20X-000000?style=for-the-badge&logo=x&logoColor=white" height="40"></a>

<br /><br />

<img src="../../docs/assets/readme/hero.jpg" alt="VRS analysant une vidÃƒÂ©o de rÃƒÂ©fÃƒÂ©rence pour un agent de code" width="1000" />

<sub>VRS analysant un extrait de rÃƒÂ©fÃƒÂ©rence pour un agent de code IA Ã¢â‚¬â€ planche-contact, look lock, rythme de montage et livrables de rÃƒÂ©alisation.</sub>

</div>

## Quatre ÃƒÂ©tapes

<p align="center">
  <img src="../../docs/assets/readme/pipeline.jpg" alt="Pipeline en 4 ÃƒÂ©tapes VRS : Acquire, Forensics, Direct, QA" width="900" />
</p>

1. **Acquire :** TÃƒÂ©lÃƒÂ©chargez une URL une fois avec `yt-dlp` ou utilisez un fichier local pour gÃƒÂ©nÃƒÂ©rer `survey_sheet.jpg`.
2. **Forensics :** ExÃƒÂ©cutez `rea-video decompose` (`--no-packaging` ignore sous-titres et autocollants) et lisez `VIDEO.md`, `video/look.md` et `video/rhythm.md`.
3. **Direct :** RÃƒÂ©digez le livrable choisi en langage de rÃƒÂ©alisation via `references/shot-grammar.md`.
4. **QA :** VÃƒÂ©rifiez les aperÃƒÂ§us avec Playwright via `scripts/with_server.py`.

## Modes de livraison

| Mode | Sortie | Usage |
|---|---|---|
| `prompt` | Pack de prompts vidÃƒÂ©o IA | Veo, Sora, Kling, Runway, Seedance, Hailuo, MiniMax |
| `shoot` | Plan de tournage | CamÃƒÂ©ra, optique, plan d'ÃƒÂ©clairage, ÃƒÂ©talonnage, rythme, accessoires |
| `code` | SpÃƒÂ©cification Remotion / Three.js / HyperFrames | Construire la scÃƒÂ¨ne en code et vÃƒÂ©rifier avec Playwright |
| `clone` | Formule de style | Nouvelle vidÃƒÂ©o originale conservant structure, look et rythme |

## DÃƒÂ©monstrations

### PublicitÃƒÂ© Ã¢â€ â€™ Plan de tournage et ÃƒÂ©clairage (`--mode shoot`)

<img src="../../docs/assets/readme/showcase-shoot.jpg" alt="VRS gÃƒÂ©nÃƒÂ©rant un plan d'ÃƒÂ©clairage 3 points et les rÃƒÂ©glages camÃƒÂ©ra" width="850" />

### Motion ad Ã¢â€ â€™ SpÃƒÂ©cification Remotion / Three.js + Playwright QA (`--mode code`)

<img src="../../docs/assets/readme/showcase-code-qa.jpg" alt="VRS gÃƒÂ©nÃƒÂ©rant du code Remotion et vÃƒÂ©rifiant les images clÃƒÂ©s avec Playwright QA" width="850" />

## DÃƒÂ©marrer

PrÃƒÂ©requis : **Python 3.12**, **ffmpeg**, **ffprobe**.

```bash
bash scripts/setup.sh --with-rea --with-playwright
```

```powershell
.\scripts\setup.ps1 --with-rea --with-playwright
```

Auteur : **Fukuiz** ([X @Fukuizzz](https://x.com/Fukuizzz)) Ã‚Â· Licence **Apache-2.0** Ã‚Â· Voir [NOTICE](../../NOTICE).
