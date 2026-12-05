<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/assets/vrs-mark-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../../docs/assets/vrs-mark-light.png">
  <img src="../../docs/assets/vrs-mark-light.png" alt="VRS: Video Reverse Studio logo" width="340">
</picture>

# VRS: Video Reverse Studio

**Faça engenharia reversa de qualquer vídeo em uma passada. Entregue no nível de diretor.**

Uma única skill para live action, anúncios, reviews de produtos, filmes, vídeo IA, animação 2D/3D,<br />
motion graphics e gravações de tela — baixado uma vez, analisado em quatro etapas.

[![GitHub stars](https://img.shields.io/github/stars/Fukuiz/video-reverse-studio?style=flat-square&logo=github)](https://github.com/Fukuiz/video-reverse-studio/stargazers)
[![Apache-2.0 license](https://img.shields.io/badge/license-Apache--2.0-f4c430?style=flat-square)](../../LICENSE)
[![Python 3.12](https://img.shields.io/badge/python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)

<sub>[English](../../README.md) · [ไทย](README_th.md) · [简体中文](README_zh.md) · [繁體中文](README_zh-TW.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · [Tiếng Việt](README_vi.md) · [Español](README_es.md) · [Français](README_fr.md) · [Deutsch](README_de.md) · **Português (Brasil)** · [Bahasa Indonesia](README_id.md)</sub>

<br />

<a href="#começar"><img alt="Começar" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="https://github.com/Fukuiz/video-reverse-studio/issues"><img alt="Issues & Feedback" src="https://img.shields.io/badge/Issues%20%26%20Feedback-5865F2?style=for-the-badge&logo=github&logoColor=white" height="40"></a> <a href="https://x.com/intent/follow?screen_name=Fukuizzz"><img alt="Follow Fukuiz on X" src="https://img.shields.io/badge/Follow%20%40Fukuizzz%20on%20X-000000?style=for-the-badge&logo=x&logoColor=white" height="40"></a>

<br /><br />

<img src="../../docs/assets/readme/hero.jpg" alt="VRS analisando um vídeo de referência para um agente de código" width="1000" />

<sub>VRS analisando um clipe de referência para um agente de IA — folha de contato, look lock, ritmo de corte e entregáveis de direção.</sub>

</div>

## Quatro etapas

<p align="center">
  <img src="../../docs/assets/readme/pipeline.jpg" alt="Pipeline de 4 etapas do VRS: Acquire, Forensics, Direct, QA" width="900" />
</p>

1. **Acquire:** Baixe uma URL uma única vez com `yt-dlp` ou use um arquivo local para gerar `survey_sheet.jpg`.
2. **Forensics:** Execute `rea-video decompose` (`--no-packaging` ignora legendas e stickers) e leia `VIDEO.md`, `video/look.md` e `video/rhythm.md`.
3. **Direct:** Gere o entregável escolhido em linguagem de direção com `references/shot-grammar.md`.
4. **QA:** Valide prévias com Playwright via `scripts/with_server.py`.

## Modos de entrega

| Modo | Saída | Uso |
|---|---|---|
| `prompt` | Pacote de prompts de vídeo IA | Veo, Sora, Kling, Runway, Seedance, Hailuo, MiniMax |
| `shoot` | Plano de filmagem | Câmera, lente, iluminação, colorização, ritmo, objetos |
| `code` | Especificação Remotion / Three.js / HyperFrames | Construir cenas em código e validar com Playwright |
| `clone` | Fórmula de estilo | Novo vídeo com conteúdo original mantendo estrutura e ritmo |

## Demonstrações

### Comercial → Plano de filmagem e iluminação (`--mode shoot`)

<img src="../../docs/assets/readme/showcase-shoot.jpg" alt="VRS gerando diagrama de iluminação em 3 pontos e bloqueio de câmera" width="850" />

### Motion ad → Especificação Remotion / Three.js + Playwright QA (`--mode code`)

<img src="../../docs/assets/readme/showcase-code-qa.jpg" alt="VRS gerando código Remotion e validando quadros com Playwright QA" width="850" />

## Começar

Pré-requisitos: **Python 3.12**, **ffmpeg**, **ffprobe**.

```bash
bash scripts/setup.sh --with-rea --with-playwright
```

```powershell
.\scripts\setup.ps1 --with-rea --with-playwright
```

Autor: **Fukuiz** ([X @Fukuizzz](https://x.com/Fukuizzz)) · Licença **Apache-2.0** · Ver [NOTICE](../../NOTICE).
