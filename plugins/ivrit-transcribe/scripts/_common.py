"""Shared helpers for the ivrit-transcribe plugin: config storage and RunPod HTTP calls.

Standard library only, so friends need nothing beyond Python 3.9+ and ffmpeg.
"""
import json
import os
import stat
import sys
import urllib.error
import urllib.request
from pathlib import Path

# Windows consoles default to a legacy code page; Hebrew output would crash without this.
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

# The worker image this plugin version expects. Bump together with plugin.json.
WORKER_IMAGE = "ghcr.io/pointstaril/ivrit-transcribe-worker:1.0.0"
ENDPOINT_NAME = "ivrit-transcribe"

REST_BASE = "https://api.runpod.io/v2"
JOBS_BASE = "https://api.runpod.ai/v2"

DEFAULT_MODEL = "ivrit-ai/whisper-large-v3-ct2"
FAST_MODEL = "ivrit-ai/whisper-large-v3-turbo-ct2"


def config_dir() -> Path:
    if sys.platform == "win32":
        base = Path(os.environ.get("APPDATA", Path.home() / "AppData" / "Roaming"))
    elif sys.platform == "darwin":
        base = Path.home() / "Library" / "Application Support"
    else:
        base = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config"))
    return base / "ivrit-transcribe"


def config_path() -> Path:
    return config_dir() / "config.json"


def load_config() -> dict:
    cfg = {}
    p = config_path()
    if p.exists():
        cfg = json.loads(p.read_text(encoding="utf-8"))
    # Environment variables win, so a key never has to be written to disk.
    if os.environ.get("RUNPOD_API_KEY"):
        cfg["api_key"] = os.environ["RUNPOD_API_KEY"]
    if os.environ.get("IVRIT_ENDPOINT_ID"):
        cfg["endpoint_id"] = os.environ["IVRIT_ENDPOINT_ID"]
    return cfg


def save_config(cfg: dict) -> Path:
    d = config_dir()
    d.mkdir(parents=True, exist_ok=True)
    p = config_path()
    p.write_text(json.dumps(cfg, indent=2), encoding="utf-8")
    try:
        os.chmod(p, stat.S_IRUSR | stat.S_IWUSR)  # owner-only; no-op on Windows
    except OSError:
        pass
    return p


class RunPodError(Exception):
    def __init__(self, status, body):
        self.status = status
        self.body = body
        super().__init__(f"RunPod API error {status}: {body[:500]}")


def request(method: str, url: str, api_key: str, payload=None, timeout=120):
    data = None
    headers = {"Authorization": f"Bearer {api_key}", "Accept": "application/json"}
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read().decode("utf-8")
            return json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        raise RunPodError(e.code, e.read().decode("utf-8", "replace")) from None


def mask(key: str) -> str:
    if not key:
        return "(none)"
    return key[:4] + "…" + key[-4:] if len(key) > 10 else "****"


def die(msg: str, code: int = 1):
    print(f"ERROR: {msg}", file=sys.stderr)
    sys.exit(code)
