<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/assets/vrs-mark-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../../docs/assets/vrs-mark-light.png">
  <img src="../../docs/assets/vrs-mark-light.png" alt="VRS: Video Reverse Studio logo" width="340">
</picture>

# VRS: Video Reverse Studio

**あらゆる動画を1パスで解析し、ディレクター品質の成果物を出力。**

実写・広告・商品レビュー・映画クリップ・AI動画・2D/3Dアニメーション・<br />
モーショングラフィックス・画面録画に対応 —— ダウンロードは1回、4段階で解析します。

[![GitHub stars](https://img.shields.io/github/stars/Fukuiz/video-reverse-studio?style=flat-square&logo=github)](https://github.com/Fukuiz/video-reverse-studio/stargazers)
[![Apache-2.0 license](https://img.shields.io/badge/license-Apache--2.0-f4c430?style=flat-square)](../../LICENSE)
[![Python 3.12](https://img.shields.io/badge/python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Agents](https://img.shields.io/badge/agents-Antigravity%20%7C%20Codex%20%7C%20Claude%20Code%20%7C%20Cursor-1f2937?style=flat-square)](#aiコーディングエージェントへのインストール)

<sub>[English](../../README.md) · [ไทย](README_th.md) · [简体中文](README_zh.md) · [繁體中文](README_zh-TW.md) · **日本語** · [한국어](README_ko.md) · [Tiếng Việt](README_vi.md) · [Español](README_es.md) · [Français](README_fr.md) · [Deutsch](README_de.md) · [Português (Brasil)](README_pt-BR.md) · [Bahasa Indonesia](README_id.md)</sub>

<br />

<a href="#はじめに"><img alt="はじめに" src="https://img.shields.io/badge/Get%20started-4493F8?style=for-the-badge" height="40"></a> <a href="https://github.com/Fukuiz/video-reverse-studio/issues"><img alt="Issues & Feedback" src="https://img.shields.io/badge/Issues%20%26%20Feedback-5865F2?style=for-the-badge&logo=github&logoColor=white" height="40"></a> <a href="https://x.com/intent/follow?screen_name=Fukuizzz"><img alt="Follow Fukuiz on X" src="https://img.shields.io/badge/Follow%20%40Fukuizzz%20on%20X-000000?style=for-the-badge&logo=x&logoColor=white" height="40"></a>

<br /><br />

<img src="../../docs/assets/readme/hero.jpg" alt="コーディングエージェント向けにリファレンス動画を解析するVRSのショーケース" width="1000" />

<sub>AIコーディングエージェントのためにリファレンス動画を解析する VRS —— コンタクトシート、ルックロック、カットリズムを1パスで抽出します。</sub>

</div>

## VRS でできること

参考にしたい映像のカメラワーク、テンポ、ライティングを見つけたら、AIコーディングエージェントに **VRS (Video Reverse Studio)** での解析を依頼してください。クリップを1度だけダウンロードし、重複排除されたキーフレームを1枚のコンタクトシートにまとめ、映像フォレンジックを実行して、ディレクター仕様の成果物へ変換します。

## 4つのステージ

<p align="center">
  <img src="../../docs/assets/readme/pipeline.jpg" alt="VRS 4ステージパイプライン: Acquire, Forensics, Direct, QA" width="900" />
</p>

1. **Acquire:** `yt-dlp` でURLを1回ダウンロード（またはローカルファイルを指定）し、キーフレームを1枚の `survey_sheet.jpg` にまとめます（各セルの時刻は `survey.json`）。
2. **Forensics:** `rea-video decompose` を実行し（`--no-packaging` で字幕・ステッカーを除外可能）、`VIDEO.md`、`video/look.md`、`video/rhythm.md` のみを読み取ってビジュアルレビューを行います。
3. **Direct:** `references/shot-grammar.md` に沿って、選択したモードのディレクター指示書を作成します。
4. **QA:** Playwright でプレビューをスクリーンショット検証します。開発サーバーは `scripts/with_server.py` 経由で管理します。

## 出力モード

| モード | 成果物 | 用途 |
|---|---|---|
| `prompt` | AI動画プロンプトパック | Veo、Sora、Kling、Runway、Seedance、Hailuo、MiniMax 向け |
| `shoot` | 実写撮影ブループリント | カメラ、レンズ、キー/フィル/リムライト配置、グレーディング、カットリズム、小道具 |
| `code` | Remotion / Three.js / HyperFrames 仕様 | コードで映像を構築し Playwright でプレビュー検証 |
| `clone` | スタイルフォーミュラ | 構成・ルック・リズム・オーバーレイ設計を踏襲した完全オリジナル動画の制作 |

> **オリジナリティ原則:** `clone` モードおよび所有権のないクリップ由来のプロンプトは、演出技法・光・テンポのみを**新しい被写体・セリフ・ロゴ・音楽**へ適用します。

## ショーケース

### CM → 実写撮影ブループリント＆ライティング図（`--mode shoot`）

<img src="../../docs/assets/readme/showcase-shoot.jpg" alt="VRS による3点照明図・35mmカメラ配置・カラーパレットの生成例" width="850" />

### モーション広告 → Remotion / Three.js 仕様 + Playwright QA（`--mode code`）

<img src="../../docs/assets/readme/showcase-code-qa.jpg" alt="VRS による Remotion コード生成と Playwright QA 検証例" width="850" />

## はじめに

### 動作要件

- **Python 3.12**（`rea-video` との対応ランタイム）
- **ffmpeg** および **ffprobe**

**macOS / Linux:**

```bash
bash scripts/setup.sh
bash scripts/setup.sh --install
bash scripts/setup.sh --with-rea
bash scripts/setup.sh --with-playwright
```

**Windows (PowerShell):**

```powershell
.\scripts\setup.ps1
.\scripts\setup.ps1 --install
.\scripts\setup.ps1 --with-rea
.\scripts\setup.ps1 --with-playwright
```

### AIコーディングエージェントへのインストール

- **Antigravity:** `~/.gemini/config/skills/video-reverse-studio` *（または `.agents/skills/video-reverse-studio`）*
- **Codex:** `~/.codex/skills/video-reverse-studio` *（または `.agents/skills/video-reverse-studio`）*
- **Claude Code:** `~/.claude/skills/video-reverse-studio`
- **Cursor:** `~/.cursor/skills/video-reverse-studio` *（または `.cursor/skills/video-reverse-studio`）*

```bash
git clone https://github.com/Fukuiz/video-reverse-studio.git ~/.gemini/config/skills/video-reverse-studio
```

## 実行例

```bash
python3 scripts/vrs.py run "https://example.com/clip.mp4" -o out/job --mode prompt --no-packaging
python3 scripts/vrs.py qa --html out/job/preview.html --times 0,1.5,3 -o out/job/qa
```

## ライセンスとクレジット

作成者: **Fukuiz** ([X @Fukuizzz](https://x.com/Fukuizzz))

ライセンスは **Apache-2.0** です。詳細は [NOTICE](../../NOTICE) および [`THIRD_PARTY_LICENSES/`](../../THIRD_PARTY_LICENSES) を参照してください。ショット文法クレジット: Adrian Punk (`@AdrianPunk115`)。
