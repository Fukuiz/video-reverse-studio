<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/assets/vrs-logo-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../../docs/assets/vrs-logo-light.png">
  <img src="../../docs/assets/vrs-logo-light.png" alt="VRS: Video Reverse Studio logo" width="340">
</picture>

# VRS: Video Reverse Studio

**Analysez n'importe quelle vidÃ©o en une passe. Livrez des spÃ©cifications de rÃ©alisateur.**

Une seule skill pour prise de vue rÃ©elle, publicitÃ©s, tests produits, cinÃ©ma, vidÃ©o IA, animation 2D/3D,<br />
motion design et captures d'Ã©cran â€” tÃ©lÃ©chargÃ©e une fois, analysÃ©e en quatre Ã©tapes.

[![GitHub stars](https://img.shields.io/github/stars/Fukuiz/video-reverse-studio?style=flat-square&logo=github)](https://github.com/Fukuiz/video-reverse-studio/stargazers)
[![Apache-2.0 license](https://img.shields.io/badge/license-Apache--2.0-f4c430?style=flat-square)](../../LICENSE)
[![Python 3.12](https://img.shields.io/badge/python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)

<sub>[English](../../README.md) Â· [à¹„à¸—à¸¢](README_th.md) Â· [ç®€ä½“ä¸­æ–‡](README_zh.md) Â· [ç¹é«”ä¸­æ–‡](README_zh-TW.md) Â· [æ—¥æœ¬èªž](README_ja.md) Â· [í•œêµ­ì–´](README_ko.md) Â· [Tiáº¿ng Viá»‡t](README_vi.md) Â· [EspaÃ±ol](README_es.md) Â· **FranÃ§ais** Â· [Deutsch](README_de.md) Â· [PortuguÃªs (Brasil)](README_pt-BR.md) Â· [Bahasa Indonesia](README_id.md)</sub>

<br />

<a href="#dÃ©marrer"><img alt="DÃ©marrer" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="https://github.com/Fukuiz/video-reverse-studio/issues"><img alt="Issues & Feedback" src="https://img.shields.io/badge/Issues%20%26%20Feedback-5865F2?style=for-the-badge&logo=github&logoColor=white" height="40"></a> <a href="https://x.com/intent/follow?screen_name=Fukuizzz"><img alt="Follow Fukuiz on X" src="https://img.shields.io/badge/Follow%20%40Fukuizzz%20on%20X-000000?style=for-the-badge&logo=x&logoColor=white" height="40"></a>

<br /><br />

<img src="../../docs/assets/readme/hero.jpg" alt="VRS analysant une vidÃ©o de rÃ©fÃ©rence pour un agent de code" width="1000" />

<sub>VRS analysant un extrait de rÃ©fÃ©rence pour un agent de code IA â€” planche-contact, look lock, rythme de montage et livrables de rÃ©alisation.</sub>

</div>

## Quatre Ã©tapes

<p align="center">
  <img src="../../docs/assets/readme/pipeline.jpg" alt="Pipeline en 4 Ã©tapes VRS : Acquire, Forensics, Direct, QA" width="900" />
</p>

1. **Acquire :** TÃ©lÃ©chargez une URL une fois avec `yt-dlp` ou utilisez un fichier local pour gÃ©nÃ©rer `survey_sheet.jpg`.
2. **Forensics :** ExÃ©cutez `rea-video decompose` (`--no-packaging` ignore sous-titres et autocollants) et lisez `VIDEO.md`, `video/look.md` et `video/rhythm.md`.
3. **Direct :** RÃ©digez le livrable choisi en langage de rÃ©alisation via `references/shot-grammar.md`.
4. **QA :** VÃ©rifiez les aperÃ§us avec Playwright via `scripts/with_server.py`.

## Modes de livraison

| Mode | Sortie | Usage |
|---|---|---|
| `prompt` | Pack de prompts vidÃ©o IA | Veo, Sora, Kling, Runway, Seedance, Hailuo, MiniMax |
| `shoot` | Plan de tournage | CamÃ©ra, optique, plan d'Ã©clairage, Ã©talonnage, rythme, accessoires |
| `code` | SpÃ©cification Remotion / Three.js / HyperFrames | Construire la scÃ¨ne en code et vÃ©rifier avec Playwright |
| `clone` | Formule de style | Nouvelle vidÃ©o originale conservant structure, look et rythme |

## DÃ©monstrations

### PublicitÃ© â†’ Plan de tournage et Ã©clairage (`--mode shoot`)

<img src="../../docs/assets/readme/showcase-shoot.jpg" alt="VRS gÃ©nÃ©rant un plan d'Ã©clairage 3 points et les rÃ©glages camÃ©ra" width="850" />

### Motion ad â†’ SpÃ©cification Remotion / Three.js + Playwright QA (`--mode code`)

<img src="../../docs/assets/readme/showcase-code-qa.jpg" alt="VRS gÃ©nÃ©rant du code Remotion et vÃ©rifiant les images clÃ©s avec Playwright QA" width="850" />

## DÃ©marrer

PrÃ©requis : **Python 3.12**, **ffmpeg**, **ffprobe**.

```bash
bash scripts/setup.sh --with-rea --with-playwright
```

```powershell
.\scripts\setup.ps1 --with-rea --with-playwright
```

Auteur : **Fukuiz** ([X @Fukuizzz](https://x.com/Fukuizzz)) Â· Licence **Apache-2.0** Â· Voir [NOTICE](../../NOTICE).
