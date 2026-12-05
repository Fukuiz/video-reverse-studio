#!/usr/bin/env python3
# Copyright 2026 Fukuiz
# SPDX-License-Identifier: Apache-2.0
"""video-reverse-studio pipeline. Run a subcommand with --help. Do not read this file."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

VIDEO_EXT = {".mp4", ".mov", ".mkv", ".webm", ".m4v", ".avi"}
MODES = ("prompt", "shoot", "code", "clone")

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(line_buffering=True)
    sys.stderr.reconfigure(line_buffering=True)


class VrsError(RuntimeError):
    def __init__(self, message: str, code: int = 2) -> None:
        super().__init__(message)
        self.code = code


def skill_root() -> Path:
    return Path(__file__).resolve().parents[1]


def require_bin(name: str) -> str:
    found = shutil.which(name)
    if not found:
        raise VrsError(f"missing {name} on PATH")
    return found


def run(cmd: list[str], *, input_bytes: bytes | None = None) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(cmd, input=input_bytes, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)


def parse_rate(value: str | None) -> float:
    if not value or value == "0/0":
        return 0.0
    if "/" in value:
        num, den = value.split("/", 1)
        den_f = float(den)
        return 0.0 if den_f == 0 else float(num) / den_f
    return float(value)


def probe(path: Path) -> dict:
    ffprobe = require_bin("ffprobe")
    proc = run(
        [ffprobe, "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(path)]
    )
    if proc.returncode != 0:
        raise VrsError(proc.stderr.decode("utf-8", "replace").strip() or f"ffprobe failed on {path}")
    data = json.loads(proc.stdout.decode("utf-8"))
    video = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"), None)
    if video is None:
        raise VrsError(f"no video stream in {path}")
    fps = parse_rate(video.get("avg_frame_rate")) or parse_rate(video.get("r_frame_rate")) or 24.0
    duration = float(video.get("duration") or data.get("format", {}).get("duration") or 0.0)
    if duration <= 0:
        nb = int(video.get("nb_frames") or 0)
        duration = nb / fps if nb and fps else 0.0
    return {
        "width": int(video["width"]),
        "height": int(video["height"]),
        "fps": fps,
        "duration": duration,
    }


def is_url(value: str) -> bool:
    return value.startswith(("http://", "https://"))


def job_dir(path: str) -> Path:
    job = Path(path).expanduser().resolve()
    job.mkdir(parents=True, exist_ok=True)
    return job


def read_json(path: Path) -> dict:
    if not path.is_file():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload: dict) -> None:
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def source_path(job: Path) -> Path | None:
    meta = read_json(job / "source.json")
    recorded = meta.get("path")
    if recorded and Path(recorded).is_file():
        return Path(recorded)
    for candidate in sorted(job.glob("source.*")):
        if candidate.suffix.lower() in VIDEO_EXT and candidate.stat().st_size > 0:
            return candidate
    return None


def ytdlp_command() -> list[str]:
    found = shutil.which("yt-dlp")
    if found:
        return [found]
    probe = run([sys.executable, "-m", "yt_dlp", "--version"])
    if probe.returncode == 0:
        return [sys.executable, "-m", "yt_dlp"]
    raise VrsError("yt-dlp is not installed. Run scripts/setup.sh --install", 3)


def download_once(url: str, job: Path) -> Path:
    existing = source_path(job)
    meta = read_json(job / "source.json")
    if existing and meta.get("url") == url:
        print(f"reuse {existing}", flush=True)
        return existing
    if existing and meta.get("url") and meta.get("url") != url:
        raise VrsError(f"{job} already holds a different URL. Use a new output directory.")
    ytdlp = ytdlp_command()
    dest = str(job / "source.%(ext)s")
    proc = run(
        [
            *ytdlp,
            "--no-playlist",
            "--restrict-filenames",
            "-f",
            "bv*[height<=720]+ba/b[height<=720]/b",
            "--merge-output-format",
            "mp4",
            "-o",
            dest,
            url,
        ]
    )
    if proc.returncode != 0:
        err = proc.stderr.decode("utf-8", "replace").strip().splitlines()
        tail = "\n".join(err[-12:])
        raise VrsError(tail or "yt-dlp failed")
    found = source_path(job)
    if found is None:
        raise VrsError("yt-dlp finished without a video file")
    write_json(job / "source.json", {"kind": "url", "url": url, "path": str(found)})
    print(f"downloaded {found}")
    return found


def take_local(path: Path, job: Path) -> Path:
    if not path.is_file():
        raise VrsError(f"not a file: {path}")
    write_json(job / "source.json", {"kind": "local", "path": str(path.resolve())})
    print(f"local {path.resolve()}")
    return path.resolve()


def mean_abs(a: bytes, b: bytes) -> float:
    total = sum(abs(left - right) for left, right in zip(a, b))
    return total / max(1, len(a))


def scan_frames(video: Path, max_scan: int) -> tuple[list[bytes], list[float]]:
    meta = probe(video)
    duration = meta["duration"] or 1.0
    fps = min(4.0, max(1.0, max_scan / duration))
    ffmpeg = require_bin("ffmpeg")
    width, height = 16, 16
    proc = run(
        [
            ffmpeg,
            "-hide_banner",
            "-loglevel",
            "error",
            "-i",
            str(video),
            "-an",
            "-vf",
            f"fps={fps:.4f},scale={width}:{height}:flags=area",
            "-f",
            "rawvideo",
            "-pix_fmt",
            "rgb24",
            "pipe:1",
        ]
    )
    if proc.returncode != 0:
        raise VrsError(proc.stderr.decode("utf-8", "replace").strip() or "ffmpeg scan failed")
    frame_bytes = width * height * 3
    count = len(proc.stdout) // frame_bytes
    if count == 0:
        raise VrsError("ffmpeg returned no survey frames")
    frames = [proc.stdout[i * frame_bytes : (i + 1) * frame_bytes] for i in range(count)]
    step = 1.0 / fps
    times = [min(duration, i * step) for i in range(count)]
    return frames, times


def select_cells(frames: list[bytes], times: list[float], max_cells: int, dedup: float) -> tuple[list[int], int]:
    kept = [0]
    dropped = 0
    for index in range(1, len(frames)):
        if mean_abs(frames[index], frames[kept[-1]]) >= dedup:
            kept.append(index)
        else:
            dropped += 1
    if kept[-1] != len(frames) - 1:
        kept.append(len(frames) - 1)
    if len(kept) <= max_cells:
        return kept, dropped
    middle = kept[1:-1]
    need = max(0, max_cells - 2)
    if need == 0 or not middle:
        return [kept[0], kept[-1]], dropped + len(middle)
    step = len(middle) / need
    picked = []
    for slot in range(need):
        choice = middle[min(len(middle) - 1, int(slot * step))]
        if choice not in picked:
            picked.append(choice)
    extra = len(middle) - len(picked)
    return [kept[0], *picked, kept[-1]], dropped + extra


def grab_cell(video: Path, time: float, dest: Path, cell: int) -> None:
    ffmpeg = require_bin("ffmpeg")
    proc = run(
        [
            ffmpeg,
            "-hide_banner",
            "-loglevel",
            "error",
            "-y",
            "-ss",
            f"{max(0.0, time):.3f}",
            "-i",
            str(video),
            "-frames:v",
            "1",
            "-vf",
            f"scale={cell}:-2",
            str(dest),
        ]
    )
    if proc.returncode != 0:
        raise VrsError(proc.stderr.decode("utf-8", "replace").strip() or f"could not grab {time}")


def image_size(path: Path) -> tuple[int, int]:
    ffprobe = require_bin("ffprobe")
    proc = run(
        [
            ffprobe,
            "-v",
            "error",
            "-select_streams",
            "v:0",
            "-show_entries",
            "stream=width,height",
            "-of",
            "csv=p=0",
            str(path),
        ]
    )
    if proc.returncode != 0:
        raise VrsError("could not read a survey cell")
    width, height = proc.stdout.decode().strip().split(",")
    return int(width), int(height)


def tile(images: list[Path], dest: Path) -> None:
    if len(images) == 1:
        shutil.copyfile(images[0], dest)
        return
    ffmpeg = require_bin("ffmpeg")
    cell_w, cell_h = image_size(images[0])
    cols = min(6, len(images))
    gap = 4
    layout = []
    for index in range(len(images)):
        x = (index % cols) * (cell_w + gap)
        y = (index // cols) * (cell_h + gap)
        layout.append(f"{x}_{y}")
    cmd = [ffmpeg, "-hide_banner", "-loglevel", "error", "-y"]
    for image in images:
        cmd += ["-loop", "1", "-framerate", "1", "-t", "1", "-i", str(image)]
    cmd += [
        "-filter_complex",
        f"xstack=inputs={len(images)}:layout={'|'.join(layout)}:fill=black",
        "-frames:v",
        "1",
        "-update",
        "1",
        str(dest),
    ]
    proc = run(cmd)
    if proc.returncode != 0 or not dest.is_file():
        err = proc.stderr.decode("utf-8", "replace").strip()
        raise VrsError(err or "could not build survey_sheet.jpg")


def build_sheet(video: Path, job: Path, max_cells: int, dedup: float) -> dict:
    frames, times = scan_frames(video, max_scan=800)
    indexes, dropped = select_cells(frames, times, max_cells, dedup)
    cells = []
    with tempfile.TemporaryDirectory(prefix="vrs-cells-") as tmp:
        root = Path(tmp)
        images = []
        for order, index in enumerate(indexes, start=1):
            image = root / f"c{order:02d}.jpg"
            grab_cell(video, times[index], image, 240)
            images.append(image)
            cells.append({"index": order, "time": round(times[index], 3)})
        sheet = job / "survey_sheet.jpg"
        tile(images, sheet)
    payload = {
        "sheet": "survey_sheet.jpg",
        "order": "left to right, then top to bottom",
        "cells": cells,
        "dropped_near_duplicates": dropped,
        "duration": round(probe(video)["duration"], 3),
    }
    write_json(job / "survey.json", payload)
    print(f"sheet {job / 'survey_sheet.jpg'} ({len(cells)} cells)")
    return payload


def cmd_acquire(args: argparse.Namespace) -> int:
    job = job_dir(args.out)
    if is_url(args.input):
        video = download_once(args.input, job)
    else:
        video = take_local(Path(args.input).expanduser().resolve(), job)
    build_sheet(video, job, args.max_cells, args.dedup)
    print("Open survey_sheet.jpg only. Cell times are in survey.json.")
    return 0


def cmd_forensics(args: argparse.Namespace) -> int:
    job = Path(args.job).expanduser().resolve()
    video = source_path(job)
    if video is None:
        raise VrsError(f"no source in {job}. Run acquire first.")
    rea = shutil.which("rea-video")
    if args.dry_run:
        binary = rea or "rea-video"
        cmd = [binary, "decompose", str(video), "-o", str(job / "rea")]
        if args.no_packaging:
            cmd.append("--no-packaging")
        if args.lang:
            cmd += ["--lang", args.lang]
        if args.vlm:
            cmd.append("--vlm")
        print(" ".join(cmd))
        return 0
    if rea is None:
        note = job / "rea"
        note.mkdir(parents=True, exist_ok=True)
        (note / "MISSING.md").write_text(
            "rea-video is not on PATH. Install it with scripts/setup.sh --with-rea\n"
            "Until then, direct from survey_sheet.jpg and references/look-checklist.md.\n",
            encoding="utf-8",
        )
        print("rea-video is not installed. Forensics skipped.", file=sys.stderr)
        return 3
    out = job / "rea"
    cmd = [rea, "decompose", str(video), "-o", str(out)]
    if args.no_packaging:
        cmd.append("--no-packaging")
    if args.lang:
        cmd += ["--lang", args.lang]
    if args.vlm:
        cmd.append("--vlm")
    print(" ".join(cmd))
    proc = subprocess.run(cmd, check=False)
    if proc.returncode != 0:
        raise VrsError(f"rea-video decompose exited {proc.returncode}")
    print("Read only these files:")
    for rel in ("VIDEO.md", "video/look.md", "video/rhythm.md"):
        path = out / rel
        print(f"  {path}" if path.is_file() else f"  missing {path}")
    print(f"Then: rea-video review {out}")
    print(f"Then: rea-video apply-review {out} --by <name>")
    print("Do not open breakdown.json.")
    return 0


def mode_slice(mode: str) -> str:
    text = (skill_root() / "references" / "output-modes.md").read_text(encoding="utf-8")
    marker = f"## mode: {mode}"
    start = text.find(marker)
    if start < 0:
        raise VrsError(f"missing template for {mode}")
    rest = text[start + len(marker) :]
    nxt = rest.find("\n## mode: ")
    body = rest if nxt < 0 else rest[:nxt]
    return body.strip() + "\n"


def cmd_direct(args: argparse.Namespace) -> int:
    if args.mode not in MODES:
        raise VrsError(f"mode must be one of: {', '.join(MODES)}")
    job = Path(args.job).expanduser().resolve()
    if not (job / "survey_sheet.jpg").is_file():
        raise VrsError("survey_sheet.jpg is missing. Run acquire first.")
    director = job / "director"
    director.mkdir(parents=True, exist_ok=True)
    source = read_json(job / "source.json")
    header = [
        f"# {args.mode}",
        "",
        f"Source: `{source.get('path', '')}`",
        "Open `survey_sheet.jpg` (one image). Cell order matches `survey.json`.",
        "If present, read only `rea/VIDEO.md`, `rea/video/look.md`, `rea/video/rhythm.md`.",
        "Write a look lock in every shot: light, palette, motion. Keep it when a first frame is attached.",
        "",
    ]
    dest = director / f"{args.mode}.md"
    dest.write_text("\n".join(header) + "\n" + mode_slice(args.mode), encoding="utf-8")
    print(dest)
    return 0


def cmd_qa(args: argparse.Namespace) -> int:
    if not args.url and not args.html:
        raise VrsError("pass --url or --html")
    out = Path(args.out).expanduser().resolve()
    out.mkdir(parents=True, exist_ok=True)
    try:
        from playwright.sync_api import sync_playwright
    except ImportError as exc:
        raise VrsError(
            "playwright is not installed. Run scripts/setup.sh --with-playwright",
            3,
        ) from exc
    server = None
    url = args.url
    if args.html:
        import functools
        import http.server
        import socket
        import threading

        html = Path(args.html).expanduser().resolve()
        if not html.is_file():
            raise VrsError(f"not a file: {html}")
        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(html.parent))
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            port = int(sock.getsockname()[1])
        httpd = http.server.ThreadingHTTPServer(("127.0.0.1", port), handler)
        thread = threading.Thread(target=httpd.serve_forever, daemon=True)
        thread.start()
        server = httpd
        url = f"http://127.0.0.1:{port}/{html.name}"
    times = [float(part) for part in args.times.split(",") if part.strip()] or [0.0]
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(headless=True)
            page = browser.new_page(viewport={"width": args.width, "height": args.height})
            page.goto(url)
            page.wait_for_load_state("networkidle")
            for time in times:
                page.evaluate("(t) => window.__vrsSeek && window.__vrsSeek(t)", time)
                page.wait_for_timeout(40)
                dest = out / f"t_{time:.2f}.png"
                page.screenshot(path=str(dest))
                print(dest)
            browser.close()
    finally:
        if server is not None:
            server.shutdown()
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="vrs",
        description="Reverse a video in four stages: acquire, forensics, direct, qa. One download.",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    acquire = sub.add_parser("acquire", help="download once, or take a local file, and write one contact sheet")
    acquire.add_argument("input", help="http(s) URL or local video path")
    acquire.add_argument("-o", "--out", required=True, help="job directory")
    acquire.add_argument("--max-cells", type=int, default=24, help="cap cells on the sheet (default 24)")
    acquire.add_argument("--dedup", type=float, default=10.0, help="drop a cell this close to the previous one")
    acquire.set_defaults(func=cmd_acquire)

    forensic = sub.add_parser("forensics", help="run rea-video decompose on the acquired file")
    forensic.add_argument("job", help="job directory from acquire")
    forensic.add_argument("--no-packaging", action="store_true", help="pass through to rea-video; skip subtitles and stickers")
    forensic.add_argument("--lang", choices=("zh", "en"), help="pass through to rea-video")
    forensic.add_argument("--vlm", action="store_true", help="pass --vlm to rea-video; uses the configured model key")
    forensic.add_argument("--dry-run", action="store_true", help="print the rea-video command and do not run it")
    forensic.set_defaults(func=cmd_forensics)

    direct = sub.add_parser("direct", help="write the director file for one output mode")
    direct.add_argument("job")
    direct.add_argument("--mode", required=True, choices=MODES)
    direct.set_defaults(func=cmd_direct)

    qa = sub.add_parser("qa", help="screenshot a preview page with Playwright")
    qa.add_argument("--url", help="page that is already being served")
    qa.add_argument("--html", help="static HTML file; this command serves it")
    qa.add_argument("-o", "--out", required=True)
    qa.add_argument("--times", default="0", help="comma-separated seconds passed to window.__vrsSeek")
    qa.add_argument("--width", type=int, default=1280)
    qa.add_argument("--height", type=int, default=720)
    qa.set_defaults(func=cmd_qa)

    whole = sub.add_parser("run", help="acquire, forensics, then direct")
    whole.add_argument("input")
    whole.add_argument("-o", "--out", required=True)
    whole.add_argument("--mode", required=True, choices=MODES)
    whole.add_argument("--max-cells", type=int, default=24)
    whole.add_argument("--dedup", type=float, default=10.0)
    whole.add_argument("--no-packaging", action="store_true")
    whole.add_argument("--lang", choices=("zh", "en"))
    whole.add_argument("--vlm", action="store_true")
    whole.add_argument("--strict", action="store_true", help="stop when rea-video is missing")
    whole.set_defaults(func=dispatch_run)
    return parser


def dispatch_run(args: argparse.Namespace) -> int:
    cmd_acquire(argparse.Namespace(input=args.input, out=args.out, max_cells=args.max_cells, dedup=args.dedup))
    code = cmd_forensics(
        argparse.Namespace(
            job=args.out,
            no_packaging=args.no_packaging,
            lang=args.lang,
            vlm=args.vlm,
            dry_run=False,
        )
    )
    if code == 3 and args.strict:
        return 3
    if code not in (0, 3):
        return code
    return cmd_direct(argparse.Namespace(job=args.out, mode=args.mode))


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except VrsError as exc:
        print(f"vrs: {exc}", file=sys.stderr)
        return exc.code


if __name__ == "__main__":
    raise SystemExit(main())
