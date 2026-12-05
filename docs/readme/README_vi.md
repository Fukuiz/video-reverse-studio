<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/assets/vrs-mark-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../../docs/assets/vrs-mark-light.png">
  <img src="../../docs/assets/vrs-mark-light.png" alt="VRS: Video Reverse Studio logo" width="340">
</picture>

# VRS: Video Reverse Studio

**Phân tích mọi video chỉ trong một lượt. Xuất bàn giao chuẩn đạo diễn.**

Một skill duy nhất cho phim người đóng, quảng cáo, review sản phẩm, AI video, hoạt hình 2D/3D,<br />
motion graphics và quay màn hình — tải một lần, phân tích qua bốn bước.

[![GitHub stars](https://img.shields.io/github/stars/Fukuiz/video-reverse-studio?style=flat-square&logo=github)](https://github.com/Fukuiz/video-reverse-studio/stargazers)
[![Apache-2.0 license](https://img.shields.io/badge/license-Apache--2.0-f4c430?style=flat-square)](../../LICENSE)
[![Python 3.12](https://img.shields.io/badge/python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)

<sub>[English](../../README.md) · [ไทย](README_th.md) · [简体中文](README_zh.md) · [繁體中文](README_zh-TW.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · **Tiếng Việt** · [Español](README_es.md) · [Français](README_fr.md) · [Deutsch](README_de.md) · [Português (Brasil)](README_pt-BR.md) · [Bahasa Indonesia](README_id.md)</sub>

<br />

<a href="#bắt-đầu"><img alt="Bắt đầu" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="https://github.com/Fukuiz/video-reverse-studio/issues"><img alt="Issues & Feedback" src="https://img.shields.io/badge/Issues%20%26%20Feedback-5865F2?style=for-the-badge&logo=github&logoColor=white" height="40"></a> <a href="https://x.com/intent/follow?screen_name=Fukuizzz"><img alt="Follow Fukuiz on X" src="https://img.shields.io/badge/Follow%20%40Fukuizzz%20on%20X-000000?style=for-the-badge&logo=x&logoColor=white" height="40"></a>

<br /><br />

<img src="../../docs/assets/readme/hero.jpg" alt="VRS phân tích video tham chiếu cho coding agent" width="1000" />

<sub>VRS phân tích video tham chiếu cho AI coding agent — contact sheet, look lock, nhịp cắt và tài liệu đạo diễn trong một lượt.</sub>

</div>

## Bốn giai đoạn

<p align="center">
  <img src="../../docs/assets/readme/pipeline.jpg" alt="Quy trình 4 giai đoạn của VRS: Acquire, Forensics, Direct, QA" width="900" />
</p>

1. **Acquire:** Tải URL một lần bằng `yt-dlp` hoặc dùng file cục bộ, gộp keyframe thành một ảnh `survey_sheet.jpg`.
2. **Forensics:** Chạy `rea-video decompose` (`--no-packaging` để bỏ qua phụ đề/sticker), đọc `VIDEO.md`, `video/look.md`, `video/rhythm.md`.
3. **Direct:** Viết tài liệu đạo diễn theo chế độ đã chọn dựa trên `references/shot-grammar.md`.
4. **QA:** Chụp ảnh kiểm tra bản xem trước bằng Playwright qua `scripts/with_server.py`.

## Chế độ bàn giao

| Chế độ | Kết quả | Dùng cho |
|---|---|---|
| `prompt` | AI Video Prompt Pack | Veo, Sora, Kling, Runway, Seedance, Hailuo, MiniMax |
| `shoot` | Bản vẽ quay phim | Máy quay, ống kính, sơ đồ ánh sáng, màu sắc, nhịp cắt, đạo cụ |
| `code` | Đặc tả Remotion / Three.js / HyperFrames | Dựng cảnh bằng mã nguồn và kiểm thử bằng Playwright |
| `clone` | Công thức phong cách | Tạo video mới với nội dung gốc giữ nguyên cấu trúc và nhịp điệu |

## Minh họa thực tế

### Quảng cáo → Bản vẽ quay phim & sơ đồ ánh sáng (`--mode shoot`)

<img src="../../docs/assets/readme/showcase-shoot.jpg" alt="VRS tạo sơ đồ ánh sáng 3 điểm và bản vẽ quay phim" width="850" />

### Motion ad → Đặc tả Remotion / Three.js + Playwright QA (`--mode code`)

<img src="../../docs/assets/readme/showcase-code-qa.jpg" alt="VRS chuyển motion ad thành mã Remotion và kiểm thử bằng Playwright QA" width="850" />

## Bắt đầu

Yêu cầu: **Python 3.12**, **ffmpeg**, **ffprobe**.

```bash
bash scripts/setup.sh --with-rea --with-playwright
```

```powershell
.\scripts\setup.ps1 --with-rea --with-playwright
```

Tác giả: **Fukuiz** ([X @Fukuizzz](https://x.com/Fukuizzz)) · Giấy phép **Apache-2.0** · Chi tiết tại [NOTICE](../../NOTICE).
