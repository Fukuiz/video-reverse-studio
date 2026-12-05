<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/assets/vrs-mark-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../../docs/assets/vrs-mark-light.png">
  <img src="../../docs/assets/vrs-mark-light.png" alt="VRS: Video Reverse Studio logo" width="340">
</picture>

# VRS: Video Reverse Studio

**Bedah video apa pun dalam sekali jalan. Hasilkan deliverable sekelas sutradara.**

Satu skill untuk live action, iklan, ulasan produk, klip film, video AI, animasi 2D/3D,<br />
motion graphics, dan rekaman layar Ã¢â‚¬â€ cukup unduh sekali, dianalisis dalam empat tahap.

[![GitHub stars](https://img.shields.io/github/stars/Fukuiz/video-reverse-studio?style=flat-square&logo=github)](https://github.com/Fukuiz/video-reverse-studio/stargazers)
[![Apache-2.0 license](https://img.shields.io/badge/license-Apache--2.0-f4c430?style=flat-square)](../../LICENSE)
[![Python 3.12](https://img.shields.io/badge/python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)

<sub>[English](../../README.md) Ã‚Â· [Ã Â¹â€žÃ Â¸â€”Ã Â¸Â¢](README_th.md) Ã‚Â· [Ã§Â®â‚¬Ã¤Â½â€œÃ¤Â¸Â­Ã¦â€“â€¡](README_zh.md) Ã‚Â· [Ã§Â¹ÂÃ©Â«â€Ã¤Â¸Â­Ã¦â€“â€¡](README_zh-TW.md) Ã‚Â· [Ã¦â€”Â¥Ã¦Å“Â¬Ã¨ÂªÅ¾](README_ja.md) Ã‚Â· [Ã­â€¢Å“ÃªÂµÂ­Ã¬â€“Â´](README_ko.md) Ã‚Â· [TiÃ¡ÂºÂ¿ng ViÃ¡Â»â€¡t](README_vi.md) Ã‚Â· [EspaÃƒÂ±ol](README_es.md) Ã‚Â· [FranÃƒÂ§ais](README_fr.md) Ã‚Â· [Deutsch](README_de.md) Ã‚Â· [PortuguÃƒÂªs (Brasil)](README_pt-BR.md) Ã‚Â· **Bahasa Indonesia**</sub>

<br />

<a href="#mulai"><img alt="Mulai" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="https://github.com/Fukuiz/video-reverse-studio/issues"><img alt="Issues & Feedback" src="https://img.shields.io/badge/Issues%20%26%20Feedback-5865F2?style=for-the-badge&logo=github&logoColor=white" height="40"></a> <a href="https://x.com/intent/follow?screen_name=Fukuizzz"><img alt="Follow Fukuiz on X" src="https://img.shields.io/badge/Follow%20%40Fukuizzz%20on%20X-000000?style=for-the-badge&logo=x&logoColor=white" height="40"></a>

<br /><br />

<img src="../../docs/assets/readme/hero.jpg" alt="VRS menganalisis video referensi untuk coding agent" width="1000" />

<sub>VRS menganalisis klip referensi untuk AI coding agent Ã¢â‚¬â€ contact sheet, look lock, ritme potongan, dan deliverable sutradara dalam sekali jalan.</sub>

</div>

## Empat tahap

<p align="center">
  <img src="../../docs/assets/readme/pipeline.jpg" alt="Alur 4 tahap VRS: Acquire, Forensics, Direct, QA" width="900" />
</p>

1. **Acquire:** Unduh URL sekali dengan `yt-dlp` atau gunakan file lokal untuk menghasilkan `survey_sheet.jpg`.
2. **Forensics:** Jalankan `rea-video decompose` (`--no-packaging` melewati subtitle dan stiker) lalu baca `VIDEO.md`, `video/look.md`, dan `video/rhythm.md`.
3. **Direct:** Tulis deliverable pilihan dalam bahasa sutradara menggunakan `references/shot-grammar.md`.
4. **QA:** Ambil tangkapan layar pratinjau dengan Playwright melalui `scripts/with_server.py`.

## Mode deliverable

| Mode | Hasil | Kegunaan |
|---|---|---|
| `prompt` | AI Video Prompt Pack | Veo, Sora, Kling, Runway, Seedance, Hailuo, MiniMax |
| `shoot` | Cetak biru syuting | Kamera, lensa, tata cahaya, color grade, ritme potong, properti |
| `code` | Spesifikasi Remotion / Three.js / HyperFrames | Bangun adegan dalam kode dan verifikasi dengan Playwright |
| `clone` | Formula gaya | Video baru dengan konten orisinal yang menjaga struktur dan ritme |

## Contoh Visual

### Iklan Ã¢â€ â€™ Cetak biru syuting & tata cahaya (`--mode shoot`)

<img src="../../docs/assets/readme/showcase-shoot.jpg" alt="VRS menghasilkan diagram tata cahaya 3 titik dan spesifikasi kamera" width="850" />

### Motion ad Ã¢â€ â€™ Spesifikasi Remotion / Three.js + Playwright QA (`--mode code`)

<img src="../../docs/assets/readme/showcase-code-qa.jpg" alt="VRS menghasilkan kode Remotion dan memverifikasi pratinjau dengan Playwright QA" width="850" />

## Mulai

Prasyarat: **Python 3.12**, **ffmpeg**, **ffprobe**.

```bash
bash scripts/setup.sh --with-rea --with-playwright
```

```powershell
.\scripts\setup.ps1 --with-rea --with-playwright
```

Pembuat: **Fukuiz** ([X @Fukuizzz](https://x.com/Fukuizzz)) Ã‚Â· Lisensi **Apache-2.0** Ã‚Â· Lihat [NOTICE](../../NOTICE).
