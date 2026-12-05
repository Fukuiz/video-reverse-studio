<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/assets/vrs-mark-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../../docs/assets/vrs-mark-light.png">
  <img src="../../docs/assets/vrs-mark-light.png" alt="VRS: Video Reverse Studio logo" width="340">
</picture>

# VRS: Video Reverse Studio

**Analiza cualquier video en una sola pasada. Entrega resultados nivel director.**

Una sola skill para acciÃƒÂ³n real, anuncios, reseÃƒÂ±as, clips de cine, video IA, animaciÃƒÂ³n 2D/3D,<br />
motion graphics y grabaciones de pantalla Ã¢â‚¬â€ descargado una vez, analizado en cuatro etapas.

[![GitHub stars](https://img.shields.io/github/stars/Fukuiz/video-reverse-studio?style=flat-square&logo=github)](https://github.com/Fukuiz/video-reverse-studio/stargazers)
[![Apache-2.0 license](https://img.shields.io/badge/license-Apache--2.0-f4c430?style=flat-square)](../../LICENSE)
[![Python 3.12](https://img.shields.io/badge/python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)

<sub>[English](../../README.md) Ã‚Â· [Ã Â¹â€žÃ Â¸â€”Ã Â¸Â¢](README_th.md) Ã‚Â· [Ã§Â®â‚¬Ã¤Â½â€œÃ¤Â¸Â­Ã¦â€“â€¡](README_zh.md) Ã‚Â· [Ã§Â¹ÂÃ©Â«â€Ã¤Â¸Â­Ã¦â€“â€¡](README_zh-TW.md) Ã‚Â· [Ã¦â€”Â¥Ã¦Å“Â¬Ã¨ÂªÅ¾](README_ja.md) Ã‚Â· [Ã­â€¢Å“ÃªÂµÂ­Ã¬â€“Â´](README_ko.md) Ã‚Â· [TiÃ¡ÂºÂ¿ng ViÃ¡Â»â€¡t](README_vi.md) Ã‚Â· **EspaÃƒÂ±ol** Ã‚Â· [FranÃƒÂ§ais](README_fr.md) Ã‚Â· [Deutsch](README_de.md) Ã‚Â· [PortuguÃƒÂªs (Brasil)](README_pt-BR.md) Ã‚Â· [Bahasa Indonesia](README_id.md)</sub>

<br />

<a href="#empezar"><img alt="Empezar" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="https://github.com/Fukuiz/video-reverse-studio/issues"><img alt="Issues & Feedback" src="https://img.shields.io/badge/Issues%20%26%20Feedback-5865F2?style=for-the-badge&logo=github&logoColor=white" height="40"></a> <a href="https://x.com/intent/follow?screen_name=Fukuizzz"><img alt="Follow Fukuiz on X" src="https://img.shields.io/badge/Follow%20%40Fukuizzz%20on%20X-000000?style=for-the-badge&logo=x&logoColor=white" height="40"></a>

<br /><br />

<img src="../../docs/assets/readme/hero.jpg" alt="VRS analizando un video de referencia para un agente de programaciÃƒÂ³n" width="1000" />

<sub>VRS analizando un clip de referencia para un agente de IA Ã¢â‚¬â€ hoja de contacto, look lock, ritmo de corte y entregables de direcciÃƒÂ³n.</sub>

</div>

## Cuatro etapas

<p align="center">
  <img src="../../docs/assets/readme/pipeline.jpg" alt="Pipeline de 4 etapas de VRS: Acquire, Forensics, Direct, QA" width="900" />
</p>

1. **Acquire:** Descarga una URL una vez con `yt-dlp` o usa un archivo local para generar `survey_sheet.jpg`.
2. **Forensics:** Ejecuta `rea-video decompose` (`--no-packaging` omite subtÃƒÂ­tulos y stickers) y lee `VIDEO.md`, `video/look.md` y `video/rhythm.md`.
3. **Direct:** Redacta el entregable elegido en lenguaje de direcciÃƒÂ³n con `references/shot-grammar.md`.
4. **QA:** Captura vistas previas con Playwright mediante `scripts/with_server.py`.

## Modos de entrega

| Modo | Salida | Uso ideal |
|---|---|---|
| `prompt` | AI Video Prompt Pack | Veo, Sora, Kling, Runway, Seedance, Hailuo, MiniMax |
| `shoot` | Plano de rodaje | CÃƒÂ¡mara, lente, esquema de iluminaciÃƒÂ³n, etalonaje, ritmo y utilerÃƒÂ­a |
| `code` | EspecificaciÃƒÂ³n Remotion / Three.js / HyperFrames | Crear escenas en cÃƒÂ³digo y verificar con Playwright |
| `clone` | FÃƒÂ³rmula de estilo | Nuevo video con contenido original manteniendo estructura, color y ritmo |

## Ejemplos visuales

### Anuncio Ã¢â€ â€™ Plano de rodaje y esquema de iluminaciÃƒÂ³n (`--mode shoot`)

<img src="../../docs/assets/readme/showcase-shoot.jpg" alt="VRS generando un plano de iluminaciÃƒÂ³n de 3 puntos y especificaciones de cÃƒÂ¡mara" width="850" />

### Motion ad Ã¢â€ â€™ EspecificaciÃƒÂ³n Remotion / Three.js + Playwright QA (`--mode code`)

<img src="../../docs/assets/readme/showcase-code-qa.jpg" alt="VRS generando cÃƒÂ³digo Remotion y validando fotogramas clave con Playwright QA" width="850" />

## Empezar

Requisitos: **Python 3.12**, **ffmpeg**, **ffprobe**.

```bash
bash scripts/setup.sh --with-rea --with-playwright
```

```powershell
.\scripts\setup.ps1 --with-rea --with-playwright
```

Autor: **Fukuiz** ([X @Fukuizzz](https://x.com/Fukuizzz)) Ã‚Â· Licencia **Apache-2.0** Ã‚Â· Ver [NOTICE](../../NOTICE).
