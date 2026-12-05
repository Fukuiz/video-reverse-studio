<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/assets/vrs-mark-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../../docs/assets/vrs-mark-light.png">
  <img src="../../docs/assets/vrs-mark-light.png" alt="VRS: Video Reverse Studio logo" width="340">
</picture>

# VRS: Video Reverse Studio

**一次解析任意视频，直接交付导演级成果。**

一个技能覆盖实拍、广告、产品评测、影视片段、AI 视频、2D/3D 动画、<br />
动态图形与录屏演示 —— 只需下载一次，四步完成专业拆解。

[![GitHub stars](https://img.shields.io/github/stars/Fukuiz/video-reverse-studio?style=flat-square&logo=github)](https://github.com/Fukuiz/video-reverse-studio/stargazers)
[![Apache-2.0 license](https://img.shields.io/badge/license-Apache--2.0-f4c430?style=flat-square)](../../LICENSE)
[![Python 3.12](https://img.shields.io/badge/python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Agents](https://img.shields.io/badge/agents-Antigravity%20%7C%20Codex%20%7C%20Claude%20Code%20%7C%20Cursor-1f2937?style=flat-square)](#为-ai-编程助手安装)

<sub>[English](../../README.md) · [ไทย](README_th.md) · **简体中文** · [繁體中文](README_zh-TW.md) · [日本語](README_ja.md) · [한국어](README_ko.md) · [Tiếng Việt](README_vi.md) · [Español](README_es.md) · [Français](README_fr.md) · [Deutsch](README_de.md) · [Português (Brasil)](README_pt-BR.md) · [Bahasa Indonesia](README_id.md)</sub>

<br />

<a href="#快速开始"><img alt="快速开始" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="https://github.com/Fukuiz/video-reverse-studio/issues"><img alt="Issues & Feedback" src="https://img.shields.io/badge/Issues%20%26%20Feedback-5865F2?style=for-the-badge&logo=github&logoColor=white" height="40"></a> <a href="https://x.com/intent/follow?screen_name=Fukuizzz"><img alt="Follow Fukuiz on X" src="https://img.shields.io/badge/Follow%20%40Fukuizzz%20on%20X-000000?style=for-the-badge&logo=x&logoColor=white" height="40"></a>

<br /><br />

<img src="../../docs/assets/readme/hero.jpg" alt="VRS 为编程助手解析视频生成导演提示词与分镜" width="1000" />

<sub>VRS 正在为 AI 编程助手逆向解析参考视频 —— 一次性输出分镜接触表、影调锁定、剪辑节奏与导演交付件。</sub>

</div>

## VRS 能做什么

在视频中看到喜欢的镜头调度、剪辑节奏或光影质感？让你的 AI 编程助手调用 **VRS (Video Reverse Studio)** 即可深入分析。它只需下载一次视频，将去重后的关键帧合成为单张接触表，执行画面取证，并转化为可落地的导演级方案。

支持 **实拍、广告、产品评测、影视片段、AI 视频、2D/3D 动画、动态图形与录屏演示**。

## 四个阶段

<p align="center">
  <img src="../../docs/assets/readme/pipeline.jpg" alt="VRS 四阶段流程：Acquire、Forensics、Direct、QA" width="900" />
</p>

1. **Acquire（采集）：** 使用 `yt-dlp` 一次性下载链接或读取本地文件，去重关键帧后生成单张 `survey_sheet.jpg`（每格时间戳记录在 `survey.json`）。
2. **Forensics（取证）：** 将视频交给 `rea-video decompose`（添加 `--no-packaging` 可跳过字幕和贴纸），仅读取 `VIDEO.md`、`video/look.md` 与 `video/rhythm.md` 并完成视觉复核。
3. **Direct（执导）：** 结合 `references/shot-grammar.md`，按所选模式输出导演级方案。
4. **QA（质检）：** 使用 Playwright 截取预览画面，开发服务器通过 `scripts/with_server.py` 统一管理。

## 交付模式

| 模式 | 产出文件 | 适用场景 |
|---|---|---|
| `prompt` | AI 视频提示词包 | 用于 Veo、Sora、Kling、Runway、Seedance、Hailuo、MiniMax |
| `shoot` | 实拍分镜与布光方案 | 机位、焦段、主/辅/轮廓光布光图、调色、剪辑节奏、道具 |
| `code` | Remotion / Three.js / HyperFrames 规范 | 用代码构建动态/3D 场景并通过 Playwright 验收预览 |
| `clone` | 风格配方 | 全新原创内容复刻同款结构、影调、节奏与叠加图形体系 |

> **原创原则：** `clone` 模式及基于非自有素材提取的提示词，仅迁移工艺、光影与节奏至**全新主体、文案、标志与配乐**，绝不复制原片角色、商标或音频。

## 案例展示

每个工作流都始于一个参考视频与一句给 AI 编程助手的指令。

### 广告片 → 实拍分镜与布光蓝图（`--mode shoot`）

<img src="../../docs/assets/readme/showcase-shoot.jpg" alt="VRS 将广告片解析为三点布光图、35mm 镜头机位与调色板" width="850" />

<sub>将任意参考视频转化为可直接进组的机位调度、三点布光图、焦段参数、剪辑节奏与影调锁定。</sub>

### 动态广告 → Remotion / Three.js 规范 + Playwright QA（`--mode code`）

<img src="../../docs/assets/readme/showcase-code-qa.jpg" alt="VRS 将动态图形转化为 Remotion 代码并完成 Playwright QA 关键帧校验" width="850" />

<sub>将动态图形转为清晰的 Remotion、Three.js 或 HyperFrames 代码，并用 Playwright 自动验证关键帧预览。</sub>

## 快速开始

### 环境要求

- **Python 3.12**（与 `rea-video` 协同支持的运行版本）
- **ffmpeg** 与 **ffprobe**

**macOS / Linux：**

```bash
bash scripts/setup.sh
bash scripts/setup.sh --install          # 如缺少 yt-dlp 则安装
bash scripts/setup.sh --with-rea         # 从 GitHub 安装 rea-video
bash scripts/setup.sh --with-playwright  # 安装 Playwright 与 Chromium
```

**Windows (PowerShell)：**

```powershell
.\scripts\setup.ps1
.\scripts\setup.ps1 --install          # 如缺少 yt-dlp 则安装
.\scripts\setup.ps1 --with-rea         # 从 GitHub 安装 rea-video
.\scripts\setup.ps1 --with-playwright  # 安装 Playwright 与 Chromium
```

脚本在 Windows 下会自动调用 `py -3.12`，无需 `sudo`，也不索取任何 API Key。

### 为 AI 编程助手安装

将仓库克隆到对应助手的技能目录即可：

- **Antigravity：** `~/.gemini/config/skills/video-reverse-studio` *（或工作区 `.agents/skills/video-reverse-studio`）*
- **Codex：** `~/.codex/skills/video-reverse-studio` *（或 `.agents/skills/video-reverse-studio`）*
- **Claude Code：** `~/.claude/skills/video-reverse-studio`
- **Cursor：** `~/.cursor/skills/video-reverse-studio` *（或工作区 `.cursor/skills/video-reverse-studio`）*

```bash
# Antigravity (global)
git clone https://github.com/Fukuiz/video-reverse-studio.git ~/.gemini/config/skills/video-reverse-studio

# Codex
git clone https://github.com/Fukuiz/video-reverse-studio.git ~/.codex/skills/video-reverse-studio

# Claude Code
git clone https://github.com/Fukuiz/video-reverse-studio.git ~/.claude/skills/video-reverse-studio
```

## 使用示例

从 URL 一键运行完整流程：

```bash
python3 scripts/vrs.py run "https://example.com/clip.mp4" -o out/job --mode prompt --no-packaging
```

或针对本地文件分步执行（无需重复下载）：

```bash
python3 scripts/vrs.py acquire ./clip.mp4 -o out/job
python3 scripts/vrs.py forensics out/job --no-packaging
python3 scripts/vrs.py direct out/job --mode shoot
```

使用 Playwright QA 检查 HTML 预览：

```bash
python3 scripts/vrs.py qa --html out/job/preview.html --times 0,1.5,3 -o out/job/qa
```

只需打开 `survey_sheet.jpg` 一张图即可纵览全片，每格精确时间见 `survey.json`。

## 仓库结构

```text
video-reverse-studio/
├── SKILL.md                    智能体指令文档（< 150 行）
├── README.md                   项目概览、案例展示与快速开始
├── scripts/
│   ├── vrs.py                  流水线 CLI（acquire / forensics / direct / qa / run）
│   ├── with_server.py          Playwright QA 开发服务器管理脚本
│   ├── setup.sh                macOS / Linux 环境安装
│   └── setup.ps1               Windows PowerShell 环境安装
├── references/                 按阶段按需加载
│   ├── shot-grammar.md         机位、焦段、布光、节奏与视线方向规范
│   ├── look-checklist.md       配合 rea-video 的视觉复核清单
│   ├── qa-patterns.md          Playwright 预览质检模式
│   └── output-modes.md         四种交付模式模板（prompt / shoot / code / clone）
├── docs/
│   ├── assets/                 README Logo、流程图与案例展示图
│   └── readme/                 11 种语言翻译版 README
├── THIRD_PARTY_LICENSES/       保留的上游开源协议文本
├── NOTICE                      逐文件归属与修改说明
└── LICENSE                     Apache-2.0
```

## Star history

<a href="https://www.star-history.com/?repos=Fukuiz%2Fvideo-reverse-studio&amp;type=date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Fukuiz%2Fvideo-reverse-studio&amp;type=date&amp;theme=dark&amp;legend=top-left" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Fukuiz%2Fvideo-reverse-studio&amp;type=date" />
    <img alt="VRS GitHub star history" src="https://api.star-history.com/chart?repos=Fukuiz%2Fvideo-reverse-studio&amp;type=date" />
  </picture>
</a>

## 开源协议与致谢

作者：**Fukuiz** ([X @Fukuizzz](https://x.com/Fukuizzz))

本项目采用 **Apache-2.0** 协议，以合规整合 MIT 与 Apache-2.0 上游组件。完整归属说明请见 [NOTICE](../../NOTICE)。

| 上游项目 | 协议 | 仓库内协议文件 |
|---|---|---|
| rea-video, Copyright 2026 JuneYaooo | Apache-2.0 | [`THIRD_PARTY_LICENSES/rea-video-APACHE-2.0.txt`](../../THIRD_PARTY_LICENSES/rea-video-APACHE-2.0.txt) |
| watch, Copyright (c) 2026 Bradley Bonanno | MIT | [`THIRD_PARTY_LICENSES/claude-video-MIT.txt`](../../THIRD_PARTY_LICENSES/claude-video-MIT.txt) |
| cinematic-skills, Copyright (c) 2026 AustinZ21 | MIT | [`THIRD_PARTY_LICENSES/cinematic-skills-MIT.txt`](../../THIRD_PARTY_LICENSES/cinematic-skills-MIT.txt) |
| webapp-testing (anthropics/skills) | Apache-2.0 | [`THIRD_PARTY_LICENSES/anthropics-webapp-testing-APACHE-2.0.txt`](../../THIRD_PARTY_LICENSES/anthropics-webapp-testing-APACHE-2.0.txt) |

镜头语法结构致谢 Adrian Punk (`@AdrianPunk115`)，详见 [NOTICE](../../NOTICE) 与 [`references/shot-grammar.md`](../../references/shot-grammar.md)。

> 请勿提交参考视频、YouTube 截图、`.env` 或 Cookie 文件，`.gitignore` 已默认拦截。
