<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/assets/vrs-mark-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../../docs/assets/vrs-mark-light.png">
  <img src="../../docs/assets/vrs-mark-light.png" alt="VRS: Video Reverse Studio logo" width="340">
</picture>

# VRS: Video Reverse Studio

**Analysiere jedes Video in einem Durchgang. Liefere Ergebnisse auf Regie-Niveau.**

Ein Skill fÃƒÂ¼r Realfilm, Werbung, Produktreviews, Filmszenen, KI-Videos, 2D/3D-Animation,<br />
Motion Graphics und Bildschirmaufnahmen Ã¢â‚¬â€ einmal geladen, in vier Phasen analysiert.

[![GitHub stars](https://img.shields.io/github/stars/Fukuiz/video-reverse-studio?style=flat-square&logo=github)](https://github.com/Fukuiz/video-reverse-studio/stargazers)
[![Apache-2.0 license](https://img.shields.io/badge/license-Apache--2.0-f4c430?style=flat-square)](../../LICENSE)
[![Python 3.12](https://img.shields.io/badge/python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)

<sub>[English](../../README.md) Ã‚Â· [Ã Â¹â€žÃ Â¸â€”Ã Â¸Â¢](README_th.md) Ã‚Â· [Ã§Â®â‚¬Ã¤Â½â€œÃ¤Â¸Â­Ã¦â€“â€¡](README_zh.md) Ã‚Â· [Ã§Â¹ÂÃ©Â«â€Ã¤Â¸Â­Ã¦â€“â€¡](README_zh-TW.md) Ã‚Â· [Ã¦â€”Â¥Ã¦Å“Â¬Ã¨ÂªÅ¾](README_ja.md) Ã‚Â· [Ã­â€¢Å“ÃªÂµÂ­Ã¬â€“Â´](README_ko.md) Ã‚Â· [TiÃ¡ÂºÂ¿ng ViÃ¡Â»â€¡t](README_vi.md) Ã‚Â· [EspaÃƒÂ±ol](README_es.md) Ã‚Â· [FranÃƒÂ§ais](README_fr.md) Ã‚Â· **Deutsch** Ã‚Â· [PortuguÃƒÂªs (Brasil)](README_pt-BR.md) Ã‚Â· [Bahasa Indonesia](README_id.md)</sub>

<br />

<a href="#erste-schritte"><img alt="Erste Schritte" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="https://github.com/Fukuiz/video-reverse-studio/issues"><img alt="Issues & Feedback" src="https://img.shields.io/badge/Issues%20%26%20Feedback-5865F2?style=for-the-badge&logo=github&logoColor=white" height="40"></a> <a href="https://x.com/intent/follow?screen_name=Fukuizzz"><img alt="Follow Fukuiz on X" src="https://img.shields.io/badge/Follow%20%40Fukuizzz%20on%20X-000000?style=for-the-badge&logo=x&logoColor=white" height="40"></a>

<br /><br />

<img src="../../docs/assets/readme/hero.jpg" alt="VRS analysiert ein Referenzvideo fÃƒÂ¼r einen Coding-Agenten" width="1000" />

<sub>VRS analysiert einen Referenzclip fÃƒÂ¼r einen KI-Coding-Agenten Ã¢â‚¬â€ Kontaktbogen, Look-Lock, Schnittrhythmus und Regie-Dokumente in einem Durchgang.</sub>

</div>

## Vier Phasen

<p align="center">
  <img src="../../docs/assets/readme/pipeline.jpg" alt="VRS 4-Phasen-Pipeline: Acquire, Forensics, Direct, QA" width="900" />
</p>

1. **Acquire:** URL einmal mit `yt-dlp` laden oder lokale Datei nutzen und deduplizierte Keyframes als `survey_sheet.jpg` speichern.
2. **Forensics:** `rea-video decompose` ausfÃƒÂ¼hren (`--no-packaging` ÃƒÂ¼berspringt Untertitel/Sticker) und `VIDEO.md`, `video/look.md`, `video/rhythm.md` auslesen.
3. **Direct:** Das gewÃƒÂ¤hlte Ergebnis mithilfe von `references/shot-grammar.md` in Regie-Sprache verfassen.
4. **QA:** Vorschauen mit Playwright ÃƒÂ¼ber `scripts/with_server.py` prÃƒÂ¼fen.

## Liefermodi

| Modus | Ergebnis | Einsatzbereich |
|---|---|---|
| `prompt` | KI-Video-Prompt-Pack | Veo, Sora, Kling, Runway, Seedance, Hailuo, MiniMax |
| `shoot` | Dreh-Blueprint | Kamera, Objektiv, Licht-Setup, Color Grading, Schnitt, Requisiten |
| `code` | Remotion / Three.js / HyperFrames Spec | Szenen in Code bauen und mit Playwright verifizieren |
| `clone` | Stil-Formel | Neues Video mit Originalinhalten bei gleicher Struktur und Ãƒâ€žsthetik |

## Showcases

### Werbespot Ã¢â€ â€™ Dreh-Blueprint & Licht-Setup (`--mode shoot`)

<img src="../../docs/assets/readme/showcase-shoot.jpg" alt="VRS erstellt einen 3-Punkt-Lichtplan, Kamera-Blocking und Farbpalette" width="850" />

### Motion-Ad Ã¢â€ â€™ Remotion / Three.js Spec + Playwright QA (`--mode code`)

<img src="../../docs/assets/readme/showcase-code-qa.jpg" alt="VRS generiert Remotion-Code und prÃƒÂ¼ft Keyframes automatisch mit Playwright QA" width="850" />

## Erste Schritte

Voraussetzungen: **Python 3.12**, **ffmpeg**, **ffprobe**.

```bash
bash scripts/setup.sh --with-rea --with-playwright
```

```powershell
.\scripts\setup.ps1 --with-rea --with-playwright
```

Autor: **Fukuiz** ([X @Fukuizzz](https://x.com/Fukuizzz)) Ã‚Â· Lizenz **Apache-2.0** Ã‚Â· Siehe [NOTICE](../../NOTICE).
