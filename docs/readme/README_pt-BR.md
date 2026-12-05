<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/assets/vrs-mark-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../../docs/assets/vrs-mark-light.png">
  <img src="../../docs/assets/vrs-mark-light.png" alt="VRS: Video Reverse Studio logo" width="340">
</picture>

# VRS: Video Reverse Studio

**FaÃƒÂ§a engenharia reversa de qualquer vÃƒÂ­deo em uma passada. Entregue no nÃƒÂ­vel de diretor.**

Uma ÃƒÂºnica skill para live action, anÃƒÂºncios, reviews de produtos, filmes, vÃƒÂ­deo IA, animaÃƒÂ§ÃƒÂ£o 2D/3D,<br />
motion graphics e gravaÃƒÂ§ÃƒÂµes de tela Ã¢â‚¬â€ baixado uma vez, analisado em quatro etapas.

[![GitHub stars](https://img.shields.io/github/stars/Fukuiz/video-reverse-studio?style=flat-square&logo=github)](https://github.com/Fukuiz/video-reverse-studio/stargazers)
[![Apache-2.0 license](https://img.shields.io/badge/license-Apache--2.0-f4c430?style=flat-square)](../../LICENSE)
[![Python 3.12](https://img.shields.io/badge/python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)

<sub>[English](../../README.md) Ã‚Â· [Ã Â¹â€žÃ Â¸â€”Ã Â¸Â¢](README_th.md) Ã‚Â· [Ã§Â®â‚¬Ã¤Â½â€œÃ¤Â¸Â­Ã¦â€“â€¡](README_zh.md) Ã‚Â· [Ã§Â¹ÂÃ©Â«â€Ã¤Â¸Â­Ã¦â€“â€¡](README_zh-TW.md) Ã‚Â· [Ã¦â€”Â¥Ã¦Å“Â¬Ã¨ÂªÅ¾](README_ja.md) Ã‚Â· [Ã­â€¢Å“ÃªÂµÂ­Ã¬â€“Â´](README_ko.md) Ã‚Â· [TiÃ¡ÂºÂ¿ng ViÃ¡Â»â€¡t](README_vi.md) Ã‚Â· [EspaÃƒÂ±ol](README_es.md) Ã‚Â· [FranÃƒÂ§ais](README_fr.md) Ã‚Â· [Deutsch](README_de.md) Ã‚Â· **PortuguÃƒÂªs (Brasil)** Ã‚Â· [Bahasa Indonesia](README_id.md)</sub>

<br />

<a href="#comeÃƒÂ§ar"><img alt="ComeÃƒÂ§ar" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="https://github.com/Fukuiz/video-reverse-studio/issues"><img alt="Issues & Feedback" src="https://img.shields.io/badge/Issues%20%26%20Feedback-5865F2?style=for-the-badge&logo=github&logoColor=white" height="40"></a> <a href="https://x.com/intent/follow?screen_name=Fukuizzz"><img alt="Follow Fukuiz on X" src="https://img.shields.io/badge/Follow%20%40Fukuizzz%20on%20X-000000?style=for-the-badge&logo=x&logoColor=white" height="40"></a>

<br /><br />

<img src="../../docs/assets/readme/hero.jpg" alt="VRS analisando um vÃƒÂ­deo de referÃƒÂªncia para um agente de cÃƒÂ³digo" width="1000" />

<sub>VRS analisando um clipe de referÃƒÂªncia para um agente de IA Ã¢â‚¬â€ folha de contato, look lock, ritmo de corte e entregÃƒÂ¡veis de direÃƒÂ§ÃƒÂ£o.</sub>

</div>

## Quatro etapas

<p align="center">
  <img src="../../docs/assets/readme/pipeline.jpg" alt="Pipeline de 4 etapas do VRS: Acquire, Forensics, Direct, QA" width="900" />
</p>

1. **Acquire:** Baixe uma URL uma ÃƒÂºnica vez com `yt-dlp` ou use um arquivo local para gerar `survey_sheet.jpg`.
2. **Forensics:** Execute `rea-video decompose` (`--no-packaging` ignora legendas e stickers) e leia `VIDEO.md`, `video/look.md` e `video/rhythm.md`.
3. **Direct:** Gere o entregÃƒÂ¡vel escolhido em linguagem de direÃƒÂ§ÃƒÂ£o com `references/shot-grammar.md`.
4. **QA:** Valide prÃƒÂ©vias com Playwright via `scripts/with_server.py`.

## Modos de entrega

| Modo | SaÃƒÂ­da | Uso |
|---|---|---|
| `prompt` | Pacote de prompts de vÃƒÂ­deo IA | Veo, Sora, Kling, Runway, Seedance, Hailuo, MiniMax |
| `shoot` | Plano de filmagem | CÃƒÂ¢mera, lente, iluminaÃƒÂ§ÃƒÂ£o, colorizaÃƒÂ§ÃƒÂ£o, ritmo, objetos |
| `code` | EspecificaÃƒÂ§ÃƒÂ£o Remotion / Three.js / HyperFrames | Construir cenas em cÃƒÂ³digo e validar com Playwright |
| `clone` | FÃƒÂ³rmula de estilo | Novo vÃƒÂ­deo com conteÃƒÂºdo original mantendo estrutura e ritmo |

## DemonstraÃƒÂ§ÃƒÂµes

### Comercial Ã¢â€ â€™ Plano de filmagem e iluminaÃƒÂ§ÃƒÂ£o (`--mode shoot`)

<img src="../../docs/assets/readme/showcase-shoot.jpg" alt="VRS gerando diagrama de iluminaÃƒÂ§ÃƒÂ£o em 3 pontos e bloqueio de cÃƒÂ¢mera" width="850" />

### Motion ad Ã¢â€ â€™ EspecificaÃƒÂ§ÃƒÂ£o Remotion / Three.js + Playwright QA (`--mode code`)

<img src="../../docs/assets/readme/showcase-code-qa.jpg" alt="VRS gerando cÃƒÂ³digo Remotion e validando quadros com Playwright QA" width="850" />

## ComeÃƒÂ§ar

PrÃƒÂ©-requisitos: **Python 3.12**, **ffmpeg**, **ffprobe**.

```bash
bash scripts/setup.sh --with-rea --with-playwright
```

```powershell
.\scripts\setup.ps1 --with-rea --with-playwright
```

Autor: **Fukuiz** ([X @Fukuizzz](https://x.com/Fukuizzz)) Ã‚Â· LicenÃƒÂ§a **Apache-2.0** Ã‚Â· Ver [NOTICE](../../NOTICE).
