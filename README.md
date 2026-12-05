# video-reverse-studio

Skill เดียวสำหรับแกะวิดีโอทุกประเภท แล้วส่งมอบงานผู้กำกับได้ 4 แบบ โดยดาวน์โหลดคลิปครั้งเดียว

ใช้กับภาพถ่ายจริง โฆษณา รีวิวสินค้า คลิปภาพยนตร์ AI video แอนิเมชัน 2D/3D motion graphics และวิดีโออัดหน้าจอ

ผู้จัดทำ: Fukuiz

## ทำอะไรใน 4 ขั้น

1. **Acquire.** โหลดจาก URL ด้วย yt-dlp ครั้งเดียว หรือรับไฟล์ในเครื่อง แล้วรวมคีย์เฟรมที่ตัดภาพซ้ำแล้วเป็นรูปเดียว `survey_sheet.jpg`
2. **Forensics.** ส่งไฟล์นั้นเข้า `rea-video decompose` ใส่ `--no-packaging` ได้เมื่อไม่ต้องการแกะซับและสติกเกอร์ จากนั้นอ่านแค่ `VIDEO.md`, `video/look.md`, `video/rhythm.md` แล้วทำ visual review
3. **Direct.** แปลงเป็นภาษาผู้กำกับตามโหมดที่เลือก
4. **QA.** ใช้ Playwright แคปภาพพรีวิว เซิร์ฟเวอร์ dev ผ่าน `scripts/with_server.py`

## โหมดส่งมอบ

| โหมด | ได้ไฟล์ | ใช้เมื่อ |
|---|---|---|
| `prompt` | AI Video Prompt Pack | จะเอาไปใส่ Veo, Sora, Kling, Runway, Seedance, Hailuo, MiniMax |
| `shoot` | แผนถ่ายทำ | จะถ่ายจริง: มุม เลนส์ ผังไฟ เกรด จังหวะตัด พร็อพ |
| `code` | สเปก Remotion / Three.js / HyperFrames | จะเขียนโค้ดแอนิเมชัน แล้วให้ Playwright ตรวจพรีวิว |
| `clone` | สูตรสไตล์ | จะทำคลิปใหม่ด้วยเนื้อหาต้นฉบับทั้งเรื่อง โครง จังหวะ แสงสี เสียง และกราฟิกซ้อน |

โหมด `clone` และพรอมป์ตจากคลิปที่ไม่มีสิทธิ์ ถอดสูตรงานภาพไปใส่เรื่องใหม่ ไม่ก๊อปตัวละคร โลโก้ บท หรือเพลงต้นทาง

## ติดตั้ง

ต้องมี **Python 3.12** (รุ่นที่ skill นี้รองรับร่วมกับ rea-video), ffmpeg และ ffprobe

macOS / Linux:

```bash
bash scripts/setup.sh
bash scripts/setup.sh --install          # ติดตั้ง yt-dlp ถ้ายังไม่มี
bash scripts/setup.sh --with-rea         # ติดตั้ง rea-video จาก GitHub
bash scripts/setup.sh --with-playwright  # ติดตั้ง Playwright และ Chromium
```

Windows (PowerShell):

```powershell
.\scripts\setup.ps1
.\scripts\setup.ps1 --install          # ติดตั้ง yt-dlp ถ้ายังไม่มี
.\scripts\setup.ps1 --with-rea         # ติดตั้ง rea-video จาก GitHub
.\scripts\setup.ps1 --with-playwright  # ติดตั้ง Playwright และ Chromium
```

ตัวสคริปต์เรียกใช้ `py -3.12` ให้อัตโนมัติ ไม่ใช้ sudo และไม่ขอ API key

### ติดตั้งใช้งานกับ AI Coding Agents (รองรับ Antigravity, Codex, Claude Code, Cursor)

โคลนโฟลเดอร์ที่มี `SKILL.md` ไปวางตามตำแหน่งของเอเจนต์ที่ใช้ได้เลย:

- **Antigravity:** `~/.gemini/config/skills/video-reverse-studio` *(หรือระดับโปรเจกต์ `.agents/skills/video-reverse-studio`)*
- **Codex:** `~/.codex/skills/video-reverse-studio` *(หรือ `.agents/skills/video-reverse-studio`)*
- **Claude Code:** `~/.claude/skills/video-reverse-studio`
- **Cursor:** `~/.cursor/skills/video-reverse-studio` *(หรือระดับโปรเจกต์ `.cursor/skills/video-reverse-studio`)*

ตัวอย่างโคลนติดตั้งทันที:

```bash
# Antigravity (global)
git clone https://github.com/Fukuiz/video-reverse-studio.git ~/.gemini/config/skills/video-reverse-studio

# Codex
git clone https://github.com/Fukuiz/video-reverse-studio.git ~/.codex/skills/video-reverse-studio

# Claude Code
git clone https://github.com/Fukuiz/video-reverse-studio.git ~/.claude/skills/video-reverse-studio
```

## ตัวอย่าง

```bash
python3 scripts/vrs.py run "https://example.com/clip.mp4" -o out/job --mode prompt --no-packaging
```

ไฟล์ในเครื่อง ไม่ต้องโหลดซ้ำ:

```bash
python3 scripts/vrs.py acquire ./clip.mp4 -o out/job
python3 scripts/vrs.py forensics out/job --no-packaging
python3 scripts/vrs.py direct out/job --mode shoot
```

พรีวิว HTML:

```bash
python3 scripts/vrs.py qa --html out/job/preview.html --times 0,1.5,3 -o out/job/qa
```

เปิด `survey_sheet.jpg` ใบเดียว พอสำหรับเห็นทั้งคลิป เวลาของแต่ละช่องอยู่ใน `survey.json`

## โครงสร้าง

```
SKILL.md
README.md
LICENSE
NOTICE
THIRD_PARTY_LICENSES/
scripts/vrs.py
scripts/with_server.py
scripts/setup.sh
scripts/setup.ps1
references/shot-grammar.md
references/look-checklist.md
references/qa-patterns.md
references/output-modes.md
```

`SKILL.md` คือคู่มือที่เอเจนต์อ่าน ทั้งไฟล์ไม่เกิน 150 บรรทัด รายละเอียดอยู่ที่ `references/` และถูกเปิดเฉพาะขั้นที่ต้องใช้

## ลิขสิทธิ์และการดัดแปลง

งานนี้ใช้ Apache-2.0 เพื่อให้รวมต้นทาง MIT และ Apache-2.0 ได้ รายละเอียดรายไฟล์อยู่ใน `NOTICE`

| ต้นทาง | สัญญา | ไฟล์ลิขสิทธิ์ในรีโป |
|---|---|---|
| rea-video, Copyright 2026 JuneYaooo | Apache-2.0 | `THIRD_PARTY_LICENSES/rea-video-APACHE-2.0.txt` |
| watch, Copyright (c) 2026 Bradley Bonanno | MIT | `THIRD_PARTY_LICENSES/claude-video-MIT.txt` |
| cinematic-skills, Copyright (c) 2026 AustinZ21 | MIT | `THIRD_PARTY_LICENSES/cinematic-skills-MIT.txt` |
| webapp-testing จาก anthropics/skills | Apache-2.0 | `THIRD_PARTY_LICENSES/anthropics-webapp-testing-APACHE-2.0.txt` |

เครดิตโครงสร้างช็อตของ Adrian Punk (`@AdrianPunk115`) อยู่ใน `NOTICE` และ `references/shot-grammar.md`

ไฟล์ที่เขียนใหม่: `SKILL.md`, `README.md`, `scripts/vrs.py`, `scripts/setup.sh`, `scripts/setup.ps1`, และไฟล์ใน `references/`

ไฟล์ที่คัดมาโดยไม่แก้: `scripts/with_server.py` จาก webapp-testing และไฟล์ลิขสิทธิ์ทั้งสี่ใน `THIRD_PARTY_LICENSES/`

อย่า commit คลิปอ้างอิง รูปแคปจาก YouTube, `.env`, หรือคุกกี้ `.gitignore` ดักไว้แล้ว

---

# video-reverse-studio

One skill that reverses any video and returns one of four director deliverables. The clip is downloaded once.

It covers live action, ads, product reviews, film clips, AI video, 2D and 3D animation, motion graphics, and screen recordings.

Author: Fukuiz

## Four stages

1. **Acquire.** Download a URL once with yt-dlp, or take a local file. Deduped keyframes become one `survey_sheet.jpg`.
2. **Forensics.** Pass that file to `rea-video decompose`. `--no-packaging` skips subtitles and stickers. Read only `VIDEO.md`, `video/look.md`, and `video/rhythm.md`, then do the visual review.
3. **Direct.** Write the chosen mode in director language.
4. **QA.** Screenshot the preview with Playwright. A dev server goes through `scripts/with_server.py`.

## Modes

| Mode | File | Use |
|---|---|---|
| `prompt` | AI Video Prompt Pack | Veo, Sora, Kling, Runway, Seedance, Hailuo, MiniMax |
| `shoot` | Shooting blueprint | Real camera, lens, lighting plot, grade, cut rhythm, props |
| `code` | Remotion / Three.js / HyperFrames spec | Build the picture in code and check it with Playwright |
| `clone` | Style formula | A new video. Same structure, grade, rhythm, and overlay system. Original content. |

`clone`, and prompts for a clip you do not own, carry craft onto a new story. They do not copy characters, logos, dialogue, or music.

## Install

**Python 3.12**, ffmpeg, and ffprobe.

```bash
bash scripts/setup.sh
bash scripts/setup.sh --install
bash scripts/setup.sh --with-rea
bash scripts/setup.sh --with-playwright
```

```powershell
.\scripts\setup.ps1
.\scripts\setup.ps1 --install
.\scripts\setup.ps1 --with-rea
.\scripts\setup.ps1 --with-playwright
```

Compatible with **Antigravity**, **Codex**, **Claude Code**, and **Cursor** — clone into your agent's skills directory:

- **Antigravity:** `~/.gemini/config/skills/video-reverse-studio` (or workspace `.agents/skills/video-reverse-studio`)
- **Codex:** `~/.codex/skills/video-reverse-studio` (or `.agents/skills/video-reverse-studio`)
- **Claude Code:** `~/.claude/skills/video-reverse-studio`
- **Cursor:** `~/.cursor/skills/video-reverse-studio` (or `.cursor/skills/video-reverse-studio`)

## Example

```bash
python3 scripts/vrs.py run "./clip.mp4" -o out/job --mode prompt --no-packaging
python3 scripts/vrs.py qa --html out/job/preview.html --times 0,1.5 -o out/job/qa
```

Open `survey_sheet.jpg` once. Cell times are in `survey.json`.

## License

Apache-2.0. Upstream notices, the Adrian Punk credit, and the list of modified files are in `NOTICE`. Do not commit reference videos, YouTube frame grabs, `.env` files, or cookie jars.
