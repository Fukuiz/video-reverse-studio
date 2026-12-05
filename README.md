<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/vrs-mark-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/vrs-mark-light.png">
  <img src="docs/assets/vrs-mark-light.png" alt="VRS: Video Reverse Studio logo" width="340">
</picture>

# VRS: Video Reverse Studio

**Reverse any video in one pass. Ship director-level deliverables.**

One skill for live action, ads, product reviews, film clips, AI video, 2D/3D animation,<br />
motion graphics, and screen recordings — downloaded once, analyzed in four stages.

[![GitHub stars](https://img.shields.io/github/stars/Fukuiz/video-reverse-studio?style=flat-square&logo=github)](https://github.com/Fukuiz/video-reverse-studio/stargazers)
[![Apache-2.0 license](https://img.shields.io/badge/license-Apache--2.0-f4c430?style=flat-square)](LICENSE)
[![Python 3.12](https://img.shields.io/badge/python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Agents](https://img.shields.io/badge/agents-Antigravity%20%7C%20Codex%20%7C%20Claude%20Code%20%7C%20Cursor-1f2937?style=flat-square)](#install-for-ai-coding-agents)

<sub>**English** · [ไทย](docs/readme/README_th.md) · [简体中文](docs/readme/README_zh.md) · [繁體中文](docs/readme/README_zh-TW.md) · [日本語](docs/readme/README_ja.md) · [한국어](docs/readme/README_ko.md) · [Tiếng Việt](docs/readme/README_vi.md) · [Español](docs/readme/README_es.md) · [Français](docs/readme/README_fr.md) · [Deutsch](docs/readme/README_de.md) · [Português (Brasil)](docs/readme/README_pt-BR.md) · [Bahasa Indonesia](docs/readme/README_id.md)</sub>

<br />

<a href="#get-started"><img alt="Get started" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="https://github.com/Fukuiz/video-reverse-studio/issues"><img alt="Issues & Feedback" src="https://img.shields.io/badge/Issues%20%26%20Feedback-5865F2?style=for-the-badge&logo=github&logoColor=white" height="40"></a> <a href="https://x.com/intent/follow?screen_name=Fukuizzz"><img alt="Follow Fukuiz on X" src="https://img.shields.io/badge/Follow%20%40Fukuizzz%20on%20X-000000?style=for-the-badge&logo=x&logoColor=white" height="40"></a>

<br /><br />

<img src="docs/assets/readme/hero.jpg" alt="Your coding agent asks VRS to reverse a clip into a director prompt pack. VRS extracts keyframes, look lock, and cut rhythm in one pass, and prepares Playwright QA." width="1000" />

<sub>VRS reversing a reference clip for an AI coding agent — contact sheet, look lock, cut rhythm, and director deliverables in one pass.</sub>

</div>

## What VRS does

See a shot, pacing, or visual style in a video that you want to study or recreate? Ask your AI coding agent to analyze it with **VRS (Video Reverse Studio)**. It downloads the clip once, extracts deduped keyframes into a single contact sheet, runs video forensics, and translates everything into actionable director deliverables.

It covers **live action, ads, product reviews, film clips, AI video, 2D/3D animation, motion graphics, and screen recordings**.

## Four stages

<p align="center">
  <img src="docs/assets/readme/pipeline.jpg" alt="VRS 4-Stage Pipeline: 01 Acquire (yt-dlp once, survey_sheet.jpg + survey.json), 02 Forensics (rea-video decompose, VIDEO.md, look.md, rhythm.md), 03 Direct (prompt, shoot, code, clone), 04 QA (Playwright preview QA)." width="900" />
</p>

1. **Acquire.** Download a URL once with `yt-dlp`, or take a local file. Deduped keyframes become one `survey_sheet.jpg` (cell timestamps are recorded in `survey.json`).
2. **Forensics.** Pass the local clip to `rea-video decompose` (add `--no-packaging` to skip subtitles and stickers). Read only `VIDEO.md`, `video/look.md`, and `video/rhythm.md`, then complete the visual review.
3. **Direct.** Write the chosen deliverable in director language using `references/shot-grammar.md`.
4. **QA.** Capture preview screenshots with Playwright. Dev servers are managed cleanly through `scripts/with_server.py`.

## Deliverable modes

| Mode | Output | Best for |
|---|---|---|
| `prompt` | AI Video Prompt Pack | Veo, Sora, Kling, Runway, Seedance, Hailuo, MiniMax |
| `shoot` | Shooting Blueprint | Live-action camera, lens, key/fill/rim lighting plot, grade, cut rhythm, props |
| `code` | Remotion / Three.js / HyperFrames Spec | Building motion/3D scenes in code and verifying previews with Playwright |
| `clone` | Style Formula | A brand-new video with original content matching the structure, grade, rhythm, and overlay system |

> **Originality rule:** `clone` mode—and prompts derived from clips you do not own—carry craft, lighting, and pacing onto **new subjects, dialogue, logos, and music**. Never copy protected characters, branding, or audio.

## Showcases

Each workflow starts from a single reference clip and one instruction to your coding agent.

### Commercial → Live-action shooting blueprint (`--mode shoot`)

<img src="docs/assets/readme/showcase-shoot.jpg" alt="Your coding agent asks VRS to reverse a commercial into a live-action shooting blueprint. VRS generates a top-down 3-point lighting plot (3200K key, cool fill, rim, 35mm dolly), lens spec, cut rhythm, and color palette." width="850" />

<sub>Turn any reference clip into set-ready camera blocking, a 3-point lighting plot, lens choice, cut rhythm, and grade lock.</sub>

### Motion ad → Remotion / Three.js spec + Playwright QA (`--mode code`)

<img src="docs/assets/readme/showcase-code-qa.jpg" alt="Your coding agent asks VRS to turn a motion ad into a Remotion spec and verify the preview. VRS generates motion code and runs Playwright QA across keyframes t=0.0s, 1.5s, and 3.0s with all frames passing." width="850" />

<sub>Translate motion graphics into clean Remotion, Three.js, or HyperFrames code and verify keyframes automatically with Playwright QA.</sub>

### 2D/3D Cartoon Short (9:16) → Style-clone formula (`--mode clone` + `--vertical`)

<img src="docs/assets/readme/showcase-clone.jpg" alt="Your coding agent asks VRS to reverse a 9:16 cartoon Short into a style-clone formula with no subtitles. VRS extracts character proportions, 4 lighting moods (day, indoor, golden, night), look lock palette, and verifies vertical 9:16 previews." width="850" />

<sub>Reverse any stylized 2D/3D animation or vertical Short into character grammar, lighting moods, DOF lock, and pacing — ready to build brand-new original stories with zero copied assets.</sub>

## Get started

### Prerequisites

- **Python 3.12** (supported runtime paired with `rea-video`)
- **ffmpeg** and **ffprobe**

**macOS / Linux:**

```bash
bash scripts/setup.sh
bash scripts/setup.sh --install          # install yt-dlp if missing
bash scripts/setup.sh --with-rea         # install rea-video from GitHub
bash scripts/setup.sh --with-playwright  # install Playwright and Chromium
```

**Windows (PowerShell):**

```powershell
.\scripts\setup.ps1
.\scripts\setup.ps1 --install          # install yt-dlp if missing
.\scripts\setup.ps1 --with-rea         # install rea-video from GitHub
.\scripts\setup.ps1 --with-playwright  # install Playwright and Chromium
```

The setup scripts automatically invoke `py -3.12` on Windows, require no `sudo`, and never ask for API keys.

### Install for AI coding agents

Clone this repository into your agent's skills directory:

- **Antigravity:** `~/.gemini/config/skills/video-reverse-studio` *(or workspace `.agents/skills/video-reverse-studio`)*
- **Codex:** `~/.codex/skills/video-reverse-studio` *(or `.agents/skills/video-reverse-studio`)*
- **Claude Code:** `~/.claude/skills/video-reverse-studio`
- **Cursor:** `~/.cursor/skills/video-reverse-studio` *(or workspace `.cursor/skills/video-reverse-studio`)*

Quick install:

```bash
# Antigravity (global)
git clone https://github.com/Fukuiz/video-reverse-studio.git ~/.gemini/config/skills/video-reverse-studio

# Codex
git clone https://github.com/Fukuiz/video-reverse-studio.git ~/.codex/skills/video-reverse-studio

# Claude Code
git clone https://github.com/Fukuiz/video-reverse-studio.git ~/.claude/skills/video-reverse-studio
```

## Examples

### Ask your coding agent directly

No need to memorize CLI flags — just paste a link or local clip path into **Antigravity, Codex, Claude Code, or Cursor**:

- *"Use VRS to reverse this clip into an AI video prompt pack (`--mode prompt`) for Veo and Kling."*
- *"Reverse this commercial into a live-action shooting blueprint (`--mode shoot`) with lighting plot and lens notes."*
- *"Reverse this 9:16 cartoon Short into a style-clone formula (`--mode clone`, no subtitles) and verify vertical previews with `--vertical`."*

### Or run the CLI directly

Run the full pipeline from a URL:

```bash
python3 scripts/vrs.py run "https://example.com/clip.mp4" -o out/job --mode prompt --no-packaging
```

Or run stage-by-stage on a local file without re-downloading:

```bash
python3 scripts/vrs.py acquire ./clip.mp4 -o out/job
python3 scripts/vrs.py forensics out/job --no-packaging
python3 scripts/vrs.py direct out/job --mode shoot
```

Inspect an HTML preview with Playwright QA (add `--vertical` for 9:16 Shorts/TikTok/Reels):

```bash
python3 scripts/vrs.py qa --html out/job/preview.html --times 0,1.5,3 -o out/job/qa
python3 scripts/vrs.py qa --html out/job/preview.html --times 0,1.5,3 --vertical -o out/job/qa
```

Open `survey_sheet.jpg` once to inspect the entire clip. Exact cell timestamps are stored in `survey.json`.

## Repository layout

```text
video-reverse-studio/
├── SKILL.md                    agent instructions (< 150 lines)
├── README.md                   overview, showcases, and quick start
├── scripts/
│   ├── vrs.py                  pipeline CLI (acquire, forensics, direct, qa, run)
│   ├── with_server.py          dev-server lifecycle wrapper for Playwright QA
│   ├── setup.sh                macOS / Linux setup
│   └── setup.ps1               Windows PowerShell setup
├── references/                 loaded on demand per stage
│   ├── shot-grammar.md         camera, lens, lighting, rhythm, screen direction
│   ├── look-checklist.md       visual review checklist for rea-video
│   ├── qa-patterns.md          Playwright preview QA patterns
│   └── output-modes.md         deliverable templates (prompt, shoot, code, clone)
├── docs/
│   ├── assets/                 logo, pipeline diagram, and showcases for README
│   └── readme/                 11 translated READMEs
├── THIRD_PARTY_LICENSES/       preserved upstream license texts
├── NOTICE                      file-by-file attributions and changes
└── LICENSE                     Apache-2.0
```

`SKILL.md` is the concise agent instruction file (under 150 lines). Detailed references in `references/` are loaded only at the stage where they are needed.

## Star history

<a href="https://www.star-history.com/?repos=Fukuiz%2Fvideo-reverse-studio&amp;type=date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Fukuiz%2Fvideo-reverse-studio&amp;type=date&amp;theme=dark&amp;legend=top-left" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Fukuiz%2Fvideo-reverse-studio&amp;type=date" />
    <img alt="VRS GitHub star history" src="https://api.star-history.com/chart?repos=Fukuiz%2Fvideo-reverse-studio&amp;type=date" />
  </picture>
</a>

## License & Credits

Author: **Fukuiz** ([X @Fukuizzz](https://x.com/Fukuizzz))

Licensed under **Apache-2.0** to cleanly combine MIT and Apache-2.0 upstream components. See [NOTICE](NOTICE) for file-by-file attribution.

| Upstream | License | License file in repo |
|---|---|---|
| rea-video, Copyright 2026 JuneYaooo | Apache-2.0 | [`THIRD_PARTY_LICENSES/rea-video-APACHE-2.0.txt`](THIRD_PARTY_LICENSES/rea-video-APACHE-2.0.txt) |
| watch, Copyright (c) 2026 Bradley Bonanno | MIT | [`THIRD_PARTY_LICENSES/claude-video-MIT.txt`](THIRD_PARTY_LICENSES/claude-video-MIT.txt) |
| cinematic-skills, Copyright (c) 2026 AustinZ21 | MIT | [`THIRD_PARTY_LICENSES/cinematic-skills-MIT.txt`](THIRD_PARTY_LICENSES/cinematic-skills-MIT.txt) |
| webapp-testing from anthropics/skills | Apache-2.0 | [`THIRD_PARTY_LICENSES/anthropics-webapp-testing-APACHE-2.0.txt`](THIRD_PARTY_LICENSES/anthropics-webapp-testing-APACHE-2.0.txt) |

Shot-grammar credit to Adrian Punk (`@AdrianPunk115`) is recorded in [NOTICE](NOTICE) and [`references/shot-grammar.md`](references/shot-grammar.md).

> Do not commit reference videos, YouTube frame grabs, `.env` files, or cookie jars — `.gitignore` is configured to block them.
