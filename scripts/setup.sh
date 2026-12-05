#!/usr/bin/env bash
# Copyright 2026 Fukuiz
# SPDX-License-Identifier: Apache-2.0
# Check the video-reverse-studio runtime. Install only what the flags name.
set -euo pipefail

PY="${PYTHON:-python3}"
INSTALL=0
WITH_REA=0
WITH_PW=0

for arg in "$@"; do
  case "$arg" in
    --install) INSTALL=1 ;;
    --with-rea) WITH_REA=1 ;;
    --with-playwright) WITH_PW=1 ;;
    -h|--help)
      cat <<'EOF'
Usage: scripts/setup.sh [--install] [--with-rea] [--with-playwright]

Checks Python 3.12+, ffmpeg, ffprobe, and yt-dlp.
--install            pip install yt-dlp when it is missing
--with-rea           pip install rea-video from GitHub (Python 3.12 recommended)
--with-playwright    pip install playwright and download Chromium

No flag installs anything. The script does not use sudo.
EOF
      exit 0
      ;;
    *)
      echo "Unknown argument: $arg" >&2
      exit 2
      ;;
  esac
done

if ! command -v "$PY" >/dev/null 2>&1; then
  echo "Python 3.12 is required and '$PY' was not found." >&2
  exit 2
fi

"$PY" - <<'PY'
import sys
version = sys.version_info
print(f"python {version.major}.{version.minor}.{version.micro}")
if version < (3, 12):
    raise SystemExit("Python 3.12 or newer is required. rea-video's supported line for this skill is 3.12.")
if version >= (3, 13):
    print("note: rea-video's OCR extra uses a different package on Python 3.13+.")
PY

missing=0
for bin in ffmpeg ffprobe; do
  if command -v "$bin" >/dev/null 2>&1; then
    echo "found $bin"
  else
    echo "missing $bin" >&2
    missing=1
  fi
done
if [[ "$missing" -ne 0 ]]; then
  echo "Install ffmpeg, which provides ffmpeg and ffprobe, then run setup again." >&2
  exit 2
fi

have_ytdlp=0
if command -v yt-dlp >/dev/null 2>&1; then
  echo "found yt-dlp"
  have_ytdlp=1
elif "$PY" -m yt_dlp --version >/dev/null 2>&1; then
  echo "found yt-dlp via $PY -m yt_dlp"
  have_ytdlp=1
fi
if [[ "$have_ytdlp" -eq 0 ]]; then
  if [[ "$INSTALL" -eq 1 ]]; then
    "$PY" -m pip install --user yt-dlp
    "$PY" -m yt_dlp --version >/dev/null
    echo "installed yt-dlp for $PY -m yt_dlp"
  else
    echo "yt-dlp is missing. Re-run with --install, or: $PY -m pip install --user yt-dlp" >&2
    exit 3
  fi
fi

if [[ "$WITH_REA" -eq 1 ]]; then
  "$PY" -m pip install "rea-video @ git+https://github.com/JuneYaooo/rea-video.git"
fi
if [[ "$WITH_PW" -eq 1 ]]; then
  "$PY" -m pip install playwright
  "$PY" -m playwright install chromium
fi

if command -v rea-video >/dev/null 2>&1; then
  echo "found rea-video"
elif "$PY" -m rea_video --help >/dev/null 2>&1; then
  echo "found rea-video via $PY -m rea_video"
else
  echo "rea-video not installed (optional). Add --with-rea to install it."
fi
echo "setup ok"
