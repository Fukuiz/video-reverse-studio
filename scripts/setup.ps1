# Copyright 2026 Fukuiz
# SPDX-License-Identifier: Apache-2.0
# Windows setup for video-reverse-studio. Mirrors scripts/setup.sh.
#Requires -Version 5.1
$ErrorActionPreference = "Stop"

$Install = $false
$WithRea = $false
$WithPlaywright = $false

foreach ($arg in $args) {
    switch ($arg) {
        "--install" { $Install = $true }
        "--with-rea" { $WithRea = $true }
        "--with-playwright" { $WithPlaywright = $true }
        "--help" {
            Write-Output "Usage: .\scripts\setup.ps1 [--install] [--with-rea] [--with-playwright]"
            Write-Output "Checks Python 3.12+, ffmpeg, ffprobe, and yt-dlp."
            Write-Output "--install            pip install yt-dlp when it is missing"
            Write-Output "--with-rea           pip install rea-video from GitHub"
            Write-Output "--with-playwright    pip install playwright and download Chromium"
            exit 0
        }
        "-h" {
            Write-Output "Usage: .\scripts\setup.ps1 [--install] [--with-rea] [--with-playwright]"
            exit 0
        }
        default { throw "Unknown argument: $arg" }
    }
}

function Resolve-Python {
    if (Get-Command py -ErrorAction SilentlyContinue) {
        return @("py", "-3.12")
    }
    if (Get-Command python -ErrorAction SilentlyContinue) {
        return @("python")
    }
    throw "Python 3.12 is required. Install it from https://www.python.org/downloads/ and enable the py launcher."
}

function Invoke-Python {
    param([string[]]$ArgumentList)
    $cmd = Resolve-Python
    if ($cmd.Length -gt 1) {
        & $cmd[0] $cmd[1] @ArgumentList
    } else {
        & $cmd[0] @ArgumentList
    }
}

function Test-PythonCommand {
    param([string[]]$ArgumentList)
    $prev = $ErrorActionPreference
    $ErrorActionPreference = "Continue"
    try {
        Invoke-Python -ArgumentList $ArgumentList 2>&1 | Out-Null
        return ($LASTEXITCODE -eq 0)
    } catch {
        return $false
    } finally {
        $ErrorActionPreference = $prev
    }
}

$versionText = Invoke-Python -ArgumentList @(
    "-c",
    "import sys; print(f'{sys.version_info[0]}.{sys.version_info[1]}.{sys.version_info[2]}')"
)
Write-Output "python $versionText"
Invoke-Python -ArgumentList @(
    "-c",
    "import sys; raise SystemExit(0 if sys.version_info >= (3, 12) else 1)"
)
if ($LASTEXITCODE -ne 0) {
    throw "Python 3.12 or newer is required. rea-video's supported line for this skill is 3.12."
}

foreach ($bin in @("ffmpeg", "ffprobe")) {
    if (Get-Command $bin -ErrorAction SilentlyContinue) {
        Write-Output "found $bin"
    } else {
        throw "missing $bin. Install ffmpeg and reopen the shell."
    }
}

$ytdlp = Get-Command yt-dlp -ErrorAction SilentlyContinue
if ($ytdlp) {
    Write-Output "found yt-dlp"
} else {
    if (Test-PythonCommand -ArgumentList @("-m", "yt_dlp", "--version")) {
        Write-Output "found yt-dlp via python -m yt_dlp"
    } elseif ($Install) {
        Invoke-Python -ArgumentList @("-m", "pip", "install", "--user", "yt-dlp")
        if (-not (Test-PythonCommand -ArgumentList @("-m", "yt_dlp", "--version"))) {
            throw "yt-dlp installed but python -m yt_dlp failed."
        }
        Write-Output "installed yt-dlp for python -m yt_dlp"
    } else {
        throw "yt-dlp is missing. Re-run with --install."
    }
}

if ($WithRea) {
    Invoke-Python -ArgumentList @("-m", "pip", "install", "rea-video @ git+https://github.com/JuneYaooo/rea-video.git")
}
if ($WithPlaywright) {
    Invoke-Python -ArgumentList @("-m", "pip", "install", "playwright")
    Invoke-Python -ArgumentList @("-m", "playwright", "install", "chromium")
}

if (Get-Command rea-video -ErrorAction SilentlyContinue) {
    Write-Output "found rea-video"
} elseif (Test-PythonCommand -ArgumentList @("-m", "rea_video", "--help")) {
    Write-Output "found rea-video via python -m rea_video"
} else {
    Write-Output "rea-video not installed (optional). Add --with-rea to install it."
}
Write-Output "setup ok"
