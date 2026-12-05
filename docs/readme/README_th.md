<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/assets/vrs-mark-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../../docs/assets/vrs-mark-light.png">
  <img src="../../docs/assets/vrs-mark-light.png" alt="VRS: Video Reverse Studio logo" width="340">
</picture>

# VRS: Video Reverse Studio

**แกะวิดีโอทุกประเภทในรอบเดียว ส่งมอบงานระดับผู้กำกับ**

Skill เดียวสำหรับภาพถ่ายจริง โฆษณา รีวิวสินค้า คลิปภาพยนตร์ AI Video แอนิเมชัน 2D/3D<br />
Motion Graphics และวิดีโออัดหน้าจอ — ดาวน์โหลดครั้งเดียว วิเคราะห์ครบ 4 ขั้นตอน

[![GitHub stars](https://img.shields.io/github/stars/Fukuiz/video-reverse-studio?style=flat-square&logo=github)](https://github.com/Fukuiz/video-reverse-studio/stargazers)
[![Apache-2.0 license](https://img.shields.io/badge/license-Apache--2.0-f4c430?style=flat-square)](../../LICENSE)
[![Python 3.12](https://img.shields.io/badge/python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Agents](https://img.shields.io/badge/agents-Antigravity%20%7C%20Codex%20%7C%20Claude%20Code%20%7C%20Cursor-1f2937?style=flat-square)](#ติดตั้งสำหรับ-ai-coding-agents)

<sub>[English](../../README.md) · **ไทย** · [简体中文](README_zh.md) · [繁體中文](README_zh-TW.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · [Tiếng Việt](README_vi.md) · [Español](README_es.md) · [Français](README_fr.md) · [Deutsch](README_de.md) · [Português (Brasil)](README_pt-BR.md) · [Bahasa Indonesia](README_id.md)</sub>

<br />

<a href="#เริ่มต้นใช้งาน"><img alt="เริ่มต้นใช้งาน" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="https://github.com/Fukuiz/video-reverse-studio/issues"><img alt="Issues & Feedback" src="https://img.shields.io/badge/Issues%20%26%20Feedback-5865F2?style=for-the-badge&logo=github&logoColor=white" height="40"></a> <a href="https://x.com/intent/follow?screen_name=Fukuizzz"><img alt="Follow Fukuiz on X" src="https://img.shields.io/badge/Follow%20%40Fukuizzz%20on%20X-000000?style=for-the-badge&logo=x&logoColor=white" height="40"></a>

<br /><br />

<img src="../../docs/assets/readme/hero.jpg" alt="เอเจนต์เรียกใช้ VRS เพื่อแกะคลิปอ้างอิงเป็น AI Prompt Pack และแผนถ่ายทำ" width="1000" />

<sub>VRS กำลังแกะคลิปอ้างอิงให้ AI Coding Agent — ได้ทั้ง Contact Sheet, Look Lock, จังหวะตัด และงานผู้กำกับในรอบเดียว</sub>

</div>

## VRS ทำอะไรได้บ้าง

เห็นมุมกล้อง จังหวะตัด หรือมู้ดแสงสีในวิดีโอแล้วอยากนำมาศึกษาหรือสร้างงานใหม่? ให้ AI Coding Agent ของคุณใช้ **VRS (Video Reverse Studio)** วิเคราะห์ได้เลย ตัว Skill จะดาวน์โหลดคลิปเพียงครั้งเดียว สกัดคีย์เฟรมที่ไม่ซ้ำกันเป็น Contact Sheet แผ่นเดียว ทำ Forensics แล้วแปลงเป็นภาษาผู้กำกับพร้อมใช้งานทันที

รองรับทั้ง **ภาพถ่ายจริง โฆษณา รีวิวสินค้า คลิปภาพยนตร์ AI Video แอนิเมชัน 2D/3D Motion Graphics และวิดีโออัดหน้าจอ**

## 4 ขั้นตอนการทำงาน

<p align="center">
  <img src="../../docs/assets/readme/pipeline.jpg" alt="แผนภาพ Pipeline 4 ขั้นตอนของ VRS: Acquire, Forensics, Direct, QA" width="900" />
</p>

1. **Acquire.** ดาวน์โหลดจาก URL ด้วย `yt-dlp` เพียงครั้งเดียว หรือรับไฟล์ในเครื่อง แล้วรวมคีย์เฟรมที่ตัดภาพซ้ำเป็น `survey_sheet.jpg` แผ่นเดียว (เวลาของแต่ละช่องอยู่ใน `survey.json`)
2. **Forensics.** ส่งไฟล์เข้า `rea-video decompose` (ใส่ `--no-packaging` เพื่อข้ามซับไตเติลและสติกเกอร์) อ่านเฉพาะ `VIDEO.md`, `video/look.md` และ `video/rhythm.md` แล้วทำ Visual Review
3. **Direct.** แปลงผลลัพธ์เป็นภาษาผู้กำกับตามโหมดที่เลือก โดยอ้างอิง `references/shot-grammar.md`
4. **QA.** ใช้ Playwright แคปภาพพรีวิวเพื่อตรวจงาน โดยจัดการ Dev Server อย่างปลอดภัยผ่าน `scripts/with_server.py`

## โหมดส่งมอบ

| โหมด | ผลลัพธ์ | เหมาะกับงานแบบไหน |
|---|---|---|
| `prompt` | AI Video Prompt Pack | นำไปสร้างคลิปต่อใน Veo, Sora, Kling, Runway, Seedance, Hailuo, MiniMax |
| `shoot` | แผนถ่ายทำจริง | ระบุกล้อง เลนส์ ผังไฟ Key/Fill/Rim เกรดสี จังหวะตัด และพร็อพ |
| `code` | สเปก Remotion / Three.js / HyperFrames | เขียนโค้ดแอนิเมชัน/3D แล้วให้ Playwright ตรวจพรีวิว |
| `clone` | สูตรสไตล์ (Style Formula) | สร้างคลิปใหม่ด้วยเนื้อหาต้นฉบับทั้งหมด แต่คงโครงสร้าง จังหวะ แสงสี และระบบ Overlay |

> **หลักความถูกต้อง:** โหมด `clone` และพรอมป์ตที่แกะจากคลิปที่ไม่มีสิทธิ์ จะถอดเฉพาะเทคนิคงานภาพ แสง และจังหวะไปใช้กับ **เนื้อหา ตัวละคร บท โลโก้ และเพลงใหม่ทั้งหมด** ไม่คัดลอกต้นฉบับ

## ตัวอย่างผลงาน (Showcases)

ทุกเวิร์กโฟลว์เริ่มจากคลิปอ้างอิงเดียวและคำสั่งเดียวไปยัง AI Coding Agent ของคุณ

### โฆษณา → แผนถ่ายทำและผังไฟจริง (`--mode shoot`)

<img src="../../docs/assets/readme/showcase-shoot.jpg" alt="VRS แกะโฆษณาเป็นแผนถ่ายทำจริงพร้อมผังไฟ 3 จุด เลนส์ 35mm และโทนสี" width="850" />

<sub>แปลงคลิปอ้างอิงเป็นผังจัดวางกล้อง ผังไฟ 3 จุด (Key/Fill/Rim) ระยะเลนส์ จังหวะตัด และโทนสีพร้อมถ่ายจริง</sub>

### Motion Ad → โค้ด Remotion / Three.js + Playwright QA (`--mode code`)

<img src="../../docs/assets/readme/showcase-code-qa.jpg" alt="VRS แกะงาน Motion Graphics เป็นโค้ด Remotion และตรวจสอบเฟรมด้วย Playwright QA" width="850" />

<sub>แปลงงาน Motion Graphics เป็นสเปกโค้ด Remotion / Three.js / HyperFrames พร้อมให้ Playwright แคปตรวจเฟรมพรีวิวอัตโนมัติ</sub>

### การ์ตูน 2D/3D แนวตั้ง (9:16) → สูตรสไตล์สำหรับทำเรื่องใหม่ (`--mode clone` + `--vertical`)

<img src="../../docs/assets/readme/showcase-clone.jpg" alt="VRS แกะคลิปการ์ตูน 9:16 เป็นสูตรสไตล์ 4 โหมดแสง (Day, Indoor, Golden, Night) พร้อมสัดส่วนตัวละครและตรวจพรีวิวแนวตั้ง" width="850" />

<sub>ถอดสูตรสไตล์การ์ตูน 2D/3D และคลิปแนวตั้ง 9:16 ทั้งสัดส่วนตัวละคร แสง 4 โหมด พาเลตต์สี DOF และจังหวะเล่าเรื่อง เพื่อนำไปสร้างเรื่องราวใหม่ 100% โดยไม่คัดลอกต้นฉบับ</sub>

## เริ่มต้นใช้งาน

### สิ่งที่ต้องมี

- **Python 3.12** (รุ่นที่รองรับร่วมกับ `rea-video`)
- **ffmpeg** และ **ffprobe**

**macOS / Linux:**

```bash
bash scripts/setup.sh
bash scripts/setup.sh --install          # ติดตั้ง yt-dlp ถ้ายังไม่มี
bash scripts/setup.sh --with-rea         # ติดตั้ง rea-video จาก GitHub
bash scripts/setup.sh --with-playwright  # ติดตั้ง Playwright และ Chromium
```

**Windows (PowerShell):**

```powershell
.\scripts\setup.ps1
.\scripts\setup.ps1 --install          # ติดตั้ง yt-dlp ถ้ายังไม่มี
.\scripts\setup.ps1 --with-rea         # ติดตั้ง rea-video จาก GitHub
.\scripts\setup.ps1 --with-playwright  # ติดตั้ง Playwright และ Chromium
```

สคริปต์จะเรียก `py -3.12` ให้อัตโนมัติบน Windows ไม่ใช้ `sudo` และไม่ขอ API Key

### ติดตั้งสำหรับ AI Coding Agents

โคลนรีโปนี้ไปวางในโฟลเดอร์ Skills ของเอเจนต์ที่คุณใช้งาน:

- **Antigravity:** `~/.gemini/config/skills/video-reverse-studio` *(หรือระดับโปรเจกต์ `.agents/skills/video-reverse-studio`)*
- **Codex:** `~/.codex/skills/video-reverse-studio` *(หรือ `.agents/skills/video-reverse-studio`)*
- **Claude Code:** `~/.claude/skills/video-reverse-studio`
- **Cursor:** `~/.cursor/skills/video-reverse-studio` *(หรือระดับโปรเจกต์ `.cursor/skills/video-reverse-studio`)*

ตัวอย่างคำสั่งติดตั้งทันที:

```bash
# Antigravity (global)
git clone https://github.com/Fukuiz/video-reverse-studio.git ~/.gemini/config/skills/video-reverse-studio

# Codex
git clone https://github.com/Fukuiz/video-reverse-studio.git ~/.codex/skills/video-reverse-studio

# Claude Code
git clone https://github.com/Fukuiz/video-reverse-studio.git ~/.claude/skills/video-reverse-studio
```

## ตัวอย่างการใช้งาน

### สั่งงาน AI Coding Agent ด้วยภาษาคนได้เลย

ไม่ต้องจำคำสั่ง CLI — แค่โยนลิงก์หรือไฟล์คลิปให้ **Antigravity, Codex, Claude Code หรือ Cursor** แล้วพิมพ์สั่งตรงๆ เช่น:

- *"ใช้ VRS แกะคลิปนี้เป็น AI Video Prompt Pack (`--mode prompt`) สำหรับเอาไป Gen ใน Veo / Kling"*
- *"แกะโฆษณานี้เป็นแผนถ่ายทำจริง (`--mode shoot`) ขอผังไฟ ระยะเลนส์ และจังหวะตัดต่อ"*
- *"แกะคลิปการ์ตูน Short แนวตั้ง 9:16 นี้ด้วย VRS เป็นสูตรสไตล์ (`--mode clone`) ไม่เอาซับ แล้วตรวจพรีวิวแนวตั้งด้วย `--vertical`"*

### หรือรันผ่าน CLI โดยตรง

รันครบทุกขั้นตอนจาก URL:

```bash
python3 scripts/vrs.py run "https://example.com/clip.mp4" -o out/job --mode prompt --no-packaging
```

หรือรันทีละขั้นกับไฟล์ในเครื่องโดยไม่ต้องโหลดซ้ำ:

```bash
python3 scripts/vrs.py acquire ./clip.mp4 -o out/job
python3 scripts/vrs.py forensics out/job --no-packaging
python3 scripts/vrs.py direct out/job --mode shoot
```

ตรวจพรีวิว HTML ด้วย Playwright QA (เติม `--vertical` สำหรับงานแนวตั้ง 9:16 Shorts/TikTok/Reels):

```bash
python3 scripts/vrs.py qa --html out/job/preview.html --times 0,1.5,3 -o out/job/qa
python3 scripts/vrs.py qa --html out/job/preview.html --times 0,1.5,3 --vertical -o out/job/qa
```

เปิด `survey_sheet.jpg` เพียงใบเดียวเพื่อดูภาพรวมทั้งคลิป เวลาของแต่ละช่องอยู่ใน `survey.json`

## โครงสร้างโปรเจกต์

```text
video-reverse-studio/
├── SKILL.md                    คู่มือหลักสำหรับเอเจนต์ (< 150 บรรทัด)
├── README.md                   ภาพรวม ตัวอย่างผลงาน และวิธีเริ่มต้น
├── scripts/
│   ├── vrs.py                  CLI หลักของไปป์ไลน์ (acquire, forensics, direct, qa, run)
│   ├── with_server.py          ตัวจัดการ dev server สำหรับ Playwright QA
│   ├── setup.sh                สคริปต์ติดตั้งบน macOS / Linux
│   └── setup.ps1               สคริปต์ติดตั้งบน Windows PowerShell
├── references/                 เปิดอ่านเฉพาะขั้นตอนที่จำเป็น
│   ├── shot-grammar.md         ภาษาผู้กำกับ: กล้อง เลนส์ แสง จังหวะ ทิศทางภาพ
│   ├── look-checklist.md       เช็กลิสต์ทำ Visual Review ร่วมกับ rea-video
│   ├── qa-patterns.md          แนวทางตรวจพรีวิวด้วย Playwright QA
│   └── output-modes.md         เทมเพลตผลลัพธ์ (prompt, shoot, code, clone)
├── docs/
│   ├── assets/                 โลโก้ แผนภาพ และภาพ Showcase ของ README
│   └── readme/                 ไฟล์ README แปลครบ 11 ภาษา
├── THIRD_PARTY_LICENSES/       ไฟล์ลิขสิทธิ์ต้นทางที่เก็บรักษาไว้ครบถ้วน
├── NOTICE                      รายละเอียดเครดิตและการดัดแปลงรายไฟล์
└── LICENSE                     Apache-2.0
```

`SKILL.md` คือคู่มือหลักสำหรับเอเจนต์ (ไม่เกิน 150 บรรทัด) ส่วนไฟล์ใน `references/` จะถูกเปิดอ่านเฉพาะขั้นตอนที่จำเป็น

## Star history

<a href="https://www.star-history.com/?repos=Fukuiz%2Fvideo-reverse-studio&amp;type=date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Fukuiz%2Fvideo-reverse-studio&amp;type=date&amp;theme=dark&amp;legend=top-left" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Fukuiz%2Fvideo-reverse-studio&amp;type=date" />
    <img alt="VRS GitHub star history" src="https://api.star-history.com/chart?repos=Fukuiz%2Fvideo-reverse-studio&amp;type=date" />
  </picture>
</a>

## ลิขสิทธิ์และเครดิต

ผู้จัดทำ: **Fukuiz** ([X @Fukuizzz](https://x.com/Fukuizzz))

ใช้สัญญา **Apache-2.0** เพื่อรวมองค์ประกอบต้นทางทั้ง MIT และ Apache-2.0 ได้อย่างถูกต้อง รายละเอียดรายไฟล์อยู่ใน [NOTICE](../../NOTICE)

| ต้นทาง | สัญญา | ไฟล์ลิขสิทธิ์ในรีโป |
|---|---|---|
| rea-video, Copyright 2026 JuneYaooo | Apache-2.0 | [`THIRD_PARTY_LICENSES/rea-video-APACHE-2.0.txt`](../../THIRD_PARTY_LICENSES/rea-video-APACHE-2.0.txt) |
| watch, Copyright (c) 2026 Bradley Bonanno | MIT | [`THIRD_PARTY_LICENSES/claude-video-MIT.txt`](../../THIRD_PARTY_LICENSES/claude-video-MIT.txt) |
| cinematic-skills, Copyright (c) 2026 AustinZ21 | MIT | [`THIRD_PARTY_LICENSES/cinematic-skills-MIT.txt`](../../THIRD_PARTY_LICENSES/cinematic-skills-MIT.txt) |
| webapp-testing จาก anthropics/skills | Apache-2.0 | [`THIRD_PARTY_LICENSES/anthropics-webapp-testing-APACHE-2.0.txt`](../../THIRD_PARTY_LICENSES/anthropics-webapp-testing-APACHE-2.0.txt) |

เครดิตโครงสร้างช็อตของ Adrian Punk (`@AdrianPunk115`) อยู่ใน [NOTICE](../../NOTICE) และ [`references/shot-grammar.md`](../../references/shot-grammar.md)

> อย่า commit คลิปอ้างอิง รูปแคปจาก YouTube, `.env` หรือไฟล์คุกกี้ — `.gitignore` ตั้งค่าป้องกันไว้แล้ว
