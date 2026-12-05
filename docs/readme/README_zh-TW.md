<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/assets/vrs-mark-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../../docs/assets/vrs-mark-light.png">
  <img src="../../docs/assets/vrs-mark-light.png" alt="VRS: Video Reverse Studio logo" width="340">
</picture>

# VRS: Video Reverse Studio

**一次解析任意影片，直接交付導演級成果。**

單一技能涵蓋實拍、廣告、產品評測、影視片段、AI 影片、2D/3D 動畫、<br />
動態圖形與螢幕錄影 —— 僅需下載一次，四階段完成專業拆解。

[![GitHub stars](https://img.shields.io/github/stars/Fukuiz/video-reverse-studio?style=flat-square&logo=github)](https://github.com/Fukuiz/video-reverse-studio/stargazers)
[![Apache-2.0 license](https://img.shields.io/badge/license-Apache--2.0-f4c430?style=flat-square)](../../LICENSE)
[![Python 3.12](https://img.shields.io/badge/python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Agents](https://img.shields.io/badge/agents-Antigravity%20%7C%20Codex%20%7C%20Claude%20Code%20%7C%20Cursor-1f2937?style=flat-square)](#為-ai-編程助手安裝)

<sub>[English](../../README.md) · [ไทย](README_th.md) · [简体中文](README_zh.md) · **繁體中文** · [日本語](README_ja.md) · [한국어](README_ko.md) · [Tiếng Việt](README_vi.md) · [Español](README_es.md) · [Français](README_fr.md) · [Deutsch](README_de.md) · [Português (Brasil)](README_pt-BR.md) · [Bahasa Indonesia](README_id.md)</sub>

<br />

<a href="#快速開始"><img alt="快速開始" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="https://github.com/Fukuiz/video-reverse-studio/issues"><img alt="Issues & Feedback" src="https://img.shields.io/badge/Issues%20%26%20Feedback-5865F2?style=for-the-badge&logo=github&logoColor=white" height="40"></a> <a href="https://x.com/intent/follow?screen_name=Fukuizzz"><img alt="Follow Fukuiz on X" src="https://img.shields.io/badge/Follow%20%40Fukuizzz%20on%20X-000000?style=for-the-badge&logo=x&logoColor=white" height="40"></a>

<br /><br />

<img src="../../docs/assets/readme/hero.jpg" alt="VRS 為編程助手解析影片並生成導演提示詞與分鏡" width="1000" />

<sub>VRS 正在為 AI 編程助手逆向解析參考影片 —— 一次產出分鏡接觸表、影調鎖定、剪輯節奏與導演交付件。</sub>

</div>

## VRS 能做什麼

在影片中看到喜歡的運鏡、剪輯節奏或光影質感？讓你的 AI 編程助手呼叫 **VRS (Video Reverse Studio)** 即可深入解析。它只需下載一次影片，將去重後的關鍵幀合成為單張接觸表，執行畫面取證，並轉化為可執行的導演級方案。

支援 **實拍、廣告、產品評測、影視片段、AI 影片、2D/3D 動畫、動態圖形與螢幕錄影**。

## 四個階段

<p align="center">
  <img src="../../docs/assets/readme/pipeline.jpg" alt="VRS 四階段流程：Acquire、Forensics、Direct、QA" width="900" />
</p>

1. **Acquire（採集）：** 使用 `yt-dlp` 一次下載網址或讀取本機檔案，去重關鍵幀後生成單張 `survey_sheet.jpg`（每格時間戳記於 `survey.json`）。
2. **Forensics（取證）：** 將影片交給 `rea-video decompose`（加上 `--no-packaging` 可略過字幕與貼紙），僅讀取 `VIDEO.md`、`video/look.md` 與 `video/rhythm.md` 並完成視覺複核。
3. **Direct（執導）：** 結合 `references/shot-grammar.md`，依所選模式輸出導演級方案。
4. **QA（品管）：** 使用 Playwright 擷取預覽畫面，開發伺服器透過 `scripts/with_server.py` 管理。

## 交付模式

| 模式 | 產出內容 | 適用情境 |
|---|---|---|
| `prompt` | AI 影片提示詞包 | 適用於 Veo、Sora、Kling、Runway、Seedance、Hailuo、MiniMax |
| `shoot` | 實拍分鏡與燈光藍圖 | 機位、鏡頭焦段、主/輔/輪廓光配置、調色、剪輯節奏、道具 |
| `code` | Remotion / Three.js / HyperFrames 規格 | 以程式碼建構動態/3D 場景並用 Playwright 驗證預覽 |
| `clone` | 風格配方 | 全新原創內容重現相同結構、影調、節奏與疊加圖形系統 |

> **原創原則：** `clone` 模式及來自非自有影片的提示詞，僅將技法、光影與節奏套用於**全新主體、對白、標誌與配樂**，絕不複製原片角色、商標或音訊。

## 案例展示

### 廣告片 → 實拍分鏡與燈光藍圖（`--mode shoot`）

<img src="../../docs/assets/readme/showcase-shoot.jpg" alt="VRS 將廣告片解析為三點布光圖、35mm 機位與調色盤" width="850" />

### 動態廣告 → Remotion / Three.js 規格 + Playwright QA（`--mode code`）

<img src="../../docs/assets/readme/showcase-code-qa.jpg" alt="VRS 將動態圖形轉為 Remotion 程式碼並完成 Playwright QA 關鍵幀驗證" width="850" />

## 快速開始

### 先決條件

- **Python 3.12**（與 `rea-video` 協同支援的版本）
- **ffmpeg** 與 **ffprobe**

**macOS / Linux：**

```bash
bash scripts/setup.sh
bash scripts/setup.sh --install          # 若缺少 yt-dlp 則安裝
bash scripts/setup.sh --with-rea         # 從 GitHub 安裝 rea-video
bash scripts/setup.sh --with-playwright  # 安裝 Playwright 與 Chromium
```

**Windows (PowerShell)：**

```powershell
.\scripts\setup.ps1
.\scripts\setup.ps1 --install          # 若缺少 yt-dlp 則安裝
.\scripts\setup.ps1 --with-rea         # 從 GitHub 安裝 rea-video
.\scripts\setup.ps1 --with-playwright  # 安裝 Playwright 與 Chromium
```

### 為 AI 編程助手安裝

將儲存庫複製到對應助手的技能目錄：

- **Antigravity：** `~/.gemini/config/skills/video-reverse-studio` *（或專案 `.agents/skills/video-reverse-studio`）*
- **Codex：** `~/.codex/skills/video-reverse-studio` *（或 `.agents/skills/video-reverse-studio`）*
- **Claude Code：** `~/.claude/skills/video-reverse-studio`
- **Cursor：** `~/.cursor/skills/video-reverse-studio` *（或專案 `.cursor/skills/video-reverse-studio`）*

```bash
git clone https://github.com/Fukuiz/video-reverse-studio.git ~/.gemini/config/skills/video-reverse-studio
```

## 使用範例

```bash
python3 scripts/vrs.py run "https://example.com/clip.mp4" -o out/job --mode prompt --no-packaging
python3 scripts/vrs.py qa --html out/job/preview.html --times 0,1.5,3 -o out/job/qa
```

開啟 `survey_sheet.jpg` 即可一覽全片，每格時間位於 `survey.json`。

## 授權與致謝

作者：**Fukuiz** ([X @Fukuizzz](https://x.com/Fukuizzz))

採用 **Apache-2.0** 授權，完整歸屬說明見 [NOTICE](../../NOTICE) 與 [`THIRD_PARTY_LICENSES/`](../../THIRD_PARTY_LICENSES)。鏡頭語法致謝 Adrian Punk (`@AdrianPunk115`)。
