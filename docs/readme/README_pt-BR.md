<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/assets/vrs-logo-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../../docs/assets/vrs-logo-light.png">
  <img src="../../docs/assets/vrs-logo-light.png" alt="VRS: Video Reverse Studio logo" width="340">
</picture>

# VRS: Video Reverse Studio

**FaÃ§a engenharia reversa de qualquer vÃ­deo em uma passada. Entregue no nÃ­vel de diretor.**

Uma Ãºnica skill para live action, anÃºncios, reviews de produtos, filmes, vÃ­deo IA, animaÃ§Ã£o 2D/3D,<br />
motion graphics e gravaÃ§Ãµes de tela â€” baixado uma vez, analisado em quatro etapas.

[![GitHub stars](https://img.shields.io/github/stars/Fukuiz/video-reverse-studio?style=flat-square&logo=github)](https://github.com/Fukuiz/video-reverse-studio/stargazers)
[![Apache-2.0 license](https://img.shields.io/badge/license-Apache--2.0-f4c430?style=flat-square)](../../LICENSE)
[![Python 3.12](https://img.shields.io/badge/python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)

<sub>[English](../../README.md) Â· [à¹„à¸—à¸¢](README_th.md) Â· [ç®€ä½“ä¸­æ–‡](README_zh.md) Â· [ç¹é«”ä¸­æ–‡](README_zh-TW.md) Â· [æ—¥æœ¬èªž](README_ja.md) Â· [í•œêµ­ì–´](README_ko.md) Â· [Tiáº¿ng Viá»‡t](README_vi.md) Â· [EspaÃ±ol](README_es.md) Â· [FranÃ§ais](README_fr.md) Â· [Deutsch](README_de.md) Â· **PortuguÃªs (Brasil)** Â· [Bahasa Indonesia](README_id.md)</sub>

<br />

<a href="#comeÃ§ar"><img alt="ComeÃ§ar" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="https://github.com/Fukuiz/video-reverse-studio/issues"><img alt="Issues & Feedback" src="https://img.shields.io/badge/Issues%20%26%20Feedback-5865F2?style=for-the-badge&logo=github&logoColor=white" height="40"></a> <a href="https://x.com/intent/follow?screen_name=Fukuizzz"><img alt="Follow Fukuiz on X" src="https://img.shields.io/badge/Follow%20%40Fukuizzz%20on%20X-000000?style=for-the-badge&logo=x&logoColor=white" height="40"></a>

<br /><br />

<img src="../../docs/assets/readme/hero.jpg" alt="VRS analisando um vÃ­deo de referÃªncia para um agente de cÃ³digo" width="1000" />

<sub>VRS analisando um clipe de referÃªncia para um agente de IA â€” folha de contato, look lock, ritmo de corte e entregÃ¡veis de direÃ§Ã£o.</sub>

</div>

## Quatro etapas

<p align="center">
  <img src="../../docs/assets/readme/pipeline.jpg" alt="Pipeline de 4 etapas do VRS: Acquire, Forensics, Direct, QA" width="900" />
</p>

1. **Acquire:** Baixe uma URL uma Ãºnica vez com `yt-dlp` ou use um arquivo local para gerar `survey_sheet.jpg`.
2. **Forensics:** Execute `rea-video decompose` (`--no-packaging` ignora legendas e stickers) e leia `VIDEO.md`, `video/look.md` e `video/rhythm.md`.
3. **Direct:** Gere o entregÃ¡vel escolhido em linguagem de direÃ§Ã£o com `references/shot-grammar.md`.
4. **QA:** Valide prÃ©vias com Playwright via `scripts/with_server.py`.

## Modos de entrega

| Modo | SaÃ­da | Uso |
|---|---|---|
| `prompt` | Pacote de prompts de vÃ­deo IA | Veo, Sora, Kling, Runway, Seedance, Hailuo, MiniMax |
| `shoot` | Plano de filmagem | CÃ¢mera, lente, iluminaÃ§Ã£o, colorizaÃ§Ã£o, ritmo, objetos |
| `code` | EspecificaÃ§Ã£o Remotion / Three.js / HyperFrames | Construir cenas em cÃ³digo e validar com Playwright |
| `clone` | FÃ³rmula de estilo | Novo vÃ­deo com conteÃºdo original mantendo estrutura e ritmo |

## DemonstraÃ§Ãµes

### Comercial â†’ Plano de filmagem e iluminaÃ§Ã£o (`--mode shoot`)

<img src="../../docs/assets/readme/showcase-shoot.jpg" alt="VRS gerando diagrama de iluminaÃ§Ã£o em 3 pontos e bloqueio de cÃ¢mera" width="850" />

### Motion ad â†’ EspecificaÃ§Ã£o Remotion / Three.js + Playwright QA (`--mode code`)

<img src="../../docs/assets/readme/showcase-code-qa.jpg" alt="VRS gerando cÃ³digo Remotion e validando quadros com Playwright QA" width="850" />

## ComeÃ§ar

PrÃ©-requisitos: **Python 3.12**, **ffmpeg**, **ffprobe**.

```bash
bash scripts/setup.sh --with-rea --with-playwright
```

```powershell
.\scripts\setup.ps1 --with-rea --with-playwright
```

Autor: **Fukuiz** ([X @Fukuizzz](https://x.com/Fukuizzz)) Â· LicenÃ§a **Apache-2.0** Â· Ver [NOTICE](../../NOTICE).
