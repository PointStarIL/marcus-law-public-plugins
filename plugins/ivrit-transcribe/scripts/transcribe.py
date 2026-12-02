#!/usr/bin/env python3
"""Transcribe a Hebrew recording on the user's own RunPod endpoint (ivrit.ai models).

Usage:
  python transcribe.py RECORDING [--speakers 2] [--fast] [--no-diarize] [--out-dir DIR]

Writes, next to the recording (or into --out-dir):
  <name>.transcript.txt   timestamped paragraphs with speaker labels
  <name>.transcript.srt   subtitles
  <name>.transcript.json  raw segments as returned by the model

Requires ffmpeg on PATH. Long recordings are split into chunks that fit RunPod's 10 MB
request limit; timestamps are joined back together, but speaker labels are assigned
per chunk, so check speaker names across chunk boundaries.
"""
import argparse
import base64
import json
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from _common import (
    DEFAULT_MODEL, FAST_MODEL, JOBS_BASE, RunPodError, die, load_config, request,
)

# RunPod's /run limit is 10 MB for the whole JSON body; base64 adds a third.
MAX_BLOB_BYTES = 7 * 1024 * 1024
CHUNK_SECONDS = 60 * 60          # one hour per request
BITRATE_KBPS = 14                # Opus mono 16 kHz: speech stays clear, an hour is ~6.3 MB
POLL_SECONDS = 5
MAX_WAIT_SECONDS = 3 * 60 * 60


def need_ffmpeg():
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        die("ffmpeg is not installed. Windows: winget install Gyan.FFmpeg | "
            "macOS: brew install ffmpeg | Linux: apt install ffmpeg. Then open a new terminal.")


def duration_seconds(path: Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
        capture_output=True, text=True, check=True,
    ).stdout.strip()
    return float(out)


def encode_chunk(src: Path, start: float, length: float, dst: Path):
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-ss", str(start), "-t", str(length), "-i", str(src),
         "-vn", "-ac", "1", "-ar", "16000", "-c:a", "libopus", "-b:a", f"{BITRATE_KBPS}k", str(dst)],
        check=True,
    )
    if dst.stat().st_size > MAX_BLOB_BYTES:
        die(f"Encoded chunk is {dst.stat().st_size} bytes, above the request limit.")


def submit(cfg, blob_path: Path, model: str, diarize: bool, speakers):
    args = {
        "blob": base64.b64encode(blob_path.read_bytes()).decode("ascii"),
        "language": "he",
        "diarize": diarize,
    }
    if diarize and speakers:
        args["diarization_args"] = {"min_speakers": speakers, "max_speakers": speakers}
    payload = {"input": {
        "model": model,
        # stable-whisper is the engine that supports diarization on this worker.
        "engine": "stable-whisper" if diarize else "faster-whisper",
        "streaming": False,
        "transcribe_args": args,
    }}
    job = request("POST", f"{JOBS_BASE}/{cfg['endpoint_id']}/run", cfg["api_key"], payload, timeout=300)
    return job["id"]


def wait(cfg, job_id: str):
    started = time.time()
    last = None
    while True:
        st = request("GET", f"{JOBS_BASE}/{cfg['endpoint_id']}/status/{job_id}", cfg["api_key"], timeout=60)
        status = st.get("status")
        if status != last:
            print(f"  job {job_id}: {status}", file=sys.stderr)
            last = status
        if status == "COMPLETED":
            return st.get("output")
        if status in ("FAILED", "CANCELLED", "TIMED_OUT"):
            die(f"Job {status}: {json.dumps(st.get('error') or st.get('output'), ensure_ascii=False)[:1000]}")
        if time.time() - started > MAX_WAIT_SECONDS:
            die(f"Gave up waiting for job {job_id}. It may still finish; check the RunPod console.")
        time.sleep(POLL_SECONDS)


def collect_segments(output):
    """Walk the worker output and pull out every segment, whatever the nesting."""
    segs = []

    def walk(node):
        if isinstance(node, dict):
            if node.get("error"):
                die(f"Worker error: {node['error']}")
            if node.get("type") == "segments":
                segs.extend(node.get("data", []))
                return
            for v in node.values():
                walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)

    walk(output)
    return segs


def ts(sec: float, srt=False) -> str:
    ms = int(round(sec * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}" if srt else f"{h:02}:{m:02}:{s:02}"


def speaker_of(seg) -> str:
    sp = seg.get("speakers") or []
    return sp[0] if sp else ""


def speaker_names(segs):
    """Map raw labels (SPEAKER_00 ...) to 'דובר 1', 'דובר 2' in order of appearance."""
    names = {}
    for s in segs:
        lab = speaker_of(s)
        if lab and lab not in names:
            names[lab] = f"דובר {len(names) + 1}"
    return names


def to_text(segs) -> str:
    names = speaker_names(segs)
    paras, cur = [], None
    for s in segs:
        who = names.get(speaker_of(s), "")
        text = s.get("text", "").strip()
        if not text:
            continue
        if cur and cur["who"] == who:
            cur["text"] += " " + text
        else:
            cur = {"start": s["start"], "who": who, "text": text}
            paras.append(cur)
    lines = []
    for p in paras:
        label = f" {p['who']}:" if p["who"] else ""
        lines.append(f"[{ts(p['start'])}]{label} {p['text']}")
    return "\n\n".join(lines) + "\n"


def to_srt(segs) -> str:
    names = speaker_names(segs)
    out = []
    for i, s in enumerate(segs, 1):
        who = names.get(speaker_of(s))
        text = s.get("text", "").strip()
        out.append(f"{i}\n{ts(s['start'], True)} --> {ts(s['end'], True)}\n"
                   + (f"{who}: " if who else "") + text + "\n")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("recording")
    ap.add_argument("--speakers", type=int, help="exact number of speakers, if known")
    ap.add_argument("--fast", action="store_true", help=f"use the faster turbo model ({FAST_MODEL})")
    ap.add_argument("--no-diarize", action="store_true", help="skip speaker separation")
    ap.add_argument("--out-dir", help="where to write the outputs (default: next to the recording)")
    args = ap.parse_args()

    cfg = load_config()
    if not cfg.get("api_key") or not cfg.get("endpoint_id"):
        die("Not configured. Run setup.py first.", 2)
    need_ffmpeg()

    src = Path(args.recording).expanduser().resolve()
    if not src.is_file():
        die(f"File not found: {src}")
    out_dir = Path(args.out_dir).expanduser().resolve() if args.out_dir else src.parent
    out_dir.mkdir(parents=True, exist_ok=True)

    model = FAST_MODEL if args.fast else DEFAULT_MODEL
    diarize = not args.no_diarize
    total = duration_seconds(src)
    print(f"Recording: {src.name}, {ts(total)} long. Model: {model}. Diarize: {diarize}.", file=sys.stderr)

    all_segs = []
    with tempfile.TemporaryDirectory() as tmp:
        start, idx = 0.0, 0
        while start < total:
            idx += 1
            length = min(CHUNK_SECONDS, total - start)
            chunk = Path(tmp) / f"chunk{idx}.ogg"
            encode_chunk(src, start, length, chunk)
            print(f"Chunk {idx}: {ts(start)} - {ts(start + length)}, {chunk.stat().st_size // 1024} KB", file=sys.stderr)
            try:
                job_id = submit(cfg, chunk, model, diarize, args.speakers)
                segs = collect_segments(wait(cfg, job_id))
            except RunPodError as e:
                die(str(e))
            for s in segs:
                s["start"] = s.get("start", 0) + start
                s["end"] = s.get("end", 0) + start
                if idx > 1 and s.get("speakers"):
                    # Labels restart in every chunk; keep them distinct rather than wrongly merged.
                    s["speakers"] = [f"{sp}#chunk{idx}" for sp in s["speakers"]]
            all_segs.extend(segs)
            start += length

    if not all_segs:
        die("The model returned no text. Is the recording silent or in another language?")

    base = out_dir / (src.stem + ".transcript")
    Path(f"{base}.txt").write_text(to_text(all_segs), encoding="utf-8")
    Path(f"{base}.srt").write_text(to_srt(all_segs), encoding="utf-8")
    Path(f"{base}.json").write_text(json.dumps(all_segs, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({"txt": f"{base}.txt", "srt": f"{base}.srt", "json": f"{base}.json",
                      "segments": len(all_segs), "speakers": len(speaker_names(all_segs))}, ensure_ascii=False))


if __name__ == "__main__":
    main()
