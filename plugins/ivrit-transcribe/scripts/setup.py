#!/usr/bin/env python3
"""Create (or update) the user's own ivrit-transcribe endpoint on RunPod and save its ID.

Usage:
  python setup.py              # prompts for the API key (hidden input) if none is configured
  python setup.py --check      # show what is configured and whether the endpoint is healthy
  python setup.py --api-key-stdin < key.txt

The key needs permission to create serverless endpoints (an "All" / Read-Write key).
After setup you may replace it with a Restricted key scoped to the new endpoint:
  python setup.py --replace-key
"""
import argparse
import getpass
import sys

from _common import (
    ENDPOINT_NAME, JOBS_BASE, REST_BASE, WORKER_IMAGE, RunPodError,
    config_path, die, load_config, mask, request, save_config,
)

GPU_POOLS = ["AMPERE_16", "AMPERE_24", "ADA_24", "AMPERE_48", "ADA_32_PRO", "ADA_48_PRO"]

ENDPOINT_BODY = {
    "name": ENDPOINT_NAME,
    "type": "QUEUE",
    "image": WORKER_IMAGE,
    "disk": 30,
    "gpu": {"pools": GPU_POOLS, "count": 1, "minCudaVersion": "12.8"},
    # min 0: nothing runs (and nothing is billed) while idle. max 1: caps spend.
    "workers": {"min": 0, "max": 1, "idleTimeout": 60},
    "scaling": {"type": "QUEUE_DELAY", "queueDelay": 4},
    "timeout": 1800000,
    "flashboot": "FLASHBOOT",
}


def read_key(args) -> str:
    if args.api_key_stdin:
        key = sys.stdin.readline().strip()
    elif sys.stdin.isatty():
        key = getpass.getpass("RunPod API key (input hidden): ").strip()
    else:
        die("No API key. Run this script in a terminal so it can prompt for the key, "
            "set the RUNPOD_API_KEY environment variable, or use --api-key-stdin.")
    if not key:
        die("Empty API key.")
    return key


def _items(listing):
    """v2 list responses are wrapped in an envelope; find the list inside."""
    if isinstance(listing, list):
        return listing
    for v in listing.values():
        if isinstance(v, list):
            return v
    return []


def find_endpoint(key):
    try:
        listing = request("GET", f"{REST_BASE}/serverless", key)
    except RunPodError as e:
        if e.status in (401, 403):
            die("RunPod rejected the key (401/403). Check that it is correct and enabled.")
        raise
    for ep in _items(listing):
        if ep.get("name") == ENDPOINT_NAME:
            return ep
    return None


def health(cfg):
    return request("GET", f"{JOBS_BASE}/{cfg['endpoint_id']}/health", cfg["api_key"], timeout=30)


def cmd_check(cfg):
    print(f"Config file: {config_path()}")
    print(f"API key:     {mask(cfg.get('api_key', ''))}")
    print(f"Endpoint ID: {cfg.get('endpoint_id', '(not set)')}")
    if cfg.get("api_key") and cfg.get("endpoint_id"):
        try:
            print(f"Health:      {health(cfg)}")
        except RunPodError as e:
            die(f"Health check failed: {e}")
    else:
        die("Not configured yet. Run setup.py without arguments.", 2)


def cmd_setup(args):
    cfg = load_config()
    key = cfg.get("api_key") if not args.new_key else None
    if not key:
        key = read_key(args)

    ep = find_endpoint(key)
    try:
        if ep is None:
            print(f"Creating endpoint '{ENDPOINT_NAME}' with image {WORKER_IMAGE} ...")
            ep = request("POST", f"{REST_BASE}/serverless", key, ENDPOINT_BODY)
        else:
            patch = {}
            if ep.get("image") != WORKER_IMAGE:
                patch["image"] = WORKER_IMAGE
            # RunPod sets max workers to 0 on endpoints idle for 7 days; jobs then never start.
            if (ep.get("workers") or {}).get("max", 1) == 0:
                patch["workers"] = {"max": 1}
            if patch:
                print(f"Updating endpoint {ep['id']}: {', '.join(patch)} ...")
                ep = request("PATCH", f"{REST_BASE}/serverless/{ep['id']}", key, patch)
            else:
                print(f"Endpoint {ep['id']} already exists and is up to date.")
    except RunPodError as e:
        if e.status == 403:
            die("This key cannot create endpoints. For setup use a key with 'All' (Read/Write) "
                "permission; afterwards you can switch to a Restricted key with --replace-key.")
        die(str(e))

    cfg.update({"api_key": key, "endpoint_id": ep["id"]})
    p = save_config(cfg)
    print(f"Saved to {p} (key {mask(key)}).")
    print(f"Endpoint ID: {ep['id']}")
    print("Workers: min 0, max 1. You pay only while a recording is being transcribed.")


def cmd_replace_key(args):
    cfg = load_config()
    if not cfg.get("endpoint_id"):
        die("Run setup first.")
    cfg["api_key"] = read_key(args)
    try:
        health(cfg)
    except RunPodError as e:
        die(f"The new key cannot reach endpoint {cfg['endpoint_id']}: {e}")
    save_config(cfg)
    print(f"Key replaced ({mask(cfg['api_key'])}) and verified against the endpoint.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="show configuration and endpoint health")
    ap.add_argument("--replace-key", action="store_true", help="swap in a different (e.g. Restricted) key")
    ap.add_argument("--new-key", action="store_true", help="ignore the saved key and ask again")
    ap.add_argument("--api-key-stdin", action="store_true", help="read the key from standard input")
    args = ap.parse_args()

    if args.check:
        cmd_check(load_config())
    elif args.replace_key:
        cmd_replace_key(args)
    else:
        cmd_setup(args)


if __name__ == "__main__":
    main()
