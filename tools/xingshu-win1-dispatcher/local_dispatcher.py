#!/usr/bin/env python3
"""Small local dispatcher for two mutually exclusive child slices.

The lease is an exclusive, atomic create-only file. It is deliberately local:
there is no network access, subprocess execution, or credential persistence.
"""

from __future__ import annotations

import argparse
import json
import os
import secrets
import socket
import sys
import time
from pathlib import Path

SLICES = ("child-a", "child-b")
DEFAULT_LEASE = ".xingshu-win1-dispatcher.lease.json"
REDACTED = "<redacted>"


def parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        description="Acquire one exclusive local lease for child-a or child-b."
    )
    ap.add_argument("slice", choices=SLICES, help="mutually exclusive child slice")
    ap.add_argument(
        "--lease-file", default=DEFAULT_LEASE, help="local lease path (default: %(default)s)"
    )
    ap.add_argument("--dry-run", action="store_true", help="validate and print the redacted plan")
    ap.add_argument("--release", action="store_true", help="release this process's lease")
    return ap


def redacted_record(slice_name: str, token: str, pid: int, host: str) -> dict[str, object]:
    return {"slice": slice_name, "token": REDACTED, "pid": pid, "host": host, "created_at": time.time()}


def read_lease(path: Path) -> dict[str, object] | None:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None
    except (OSError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"cannot read lease file {path}: {exc}") from exc


def acquire(path: Path, slice_name: str) -> int:
    token = secrets.token_urlsafe(24)
    record = {"slice": slice_name, "token": token, "pid": os.getpid(), "host": socket.gethostname(), "created_at": time.time()}
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError:
        current = read_lease(path) or {}
        owner = current.get("slice", "unknown")
        print(f"LEASE BUSY: {path} is held by {owner}; no slice acquired", file=sys.stderr)
        return 2
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            json.dump(record, stream)
            stream.write("\n")
    except Exception:
        path.unlink(missing_ok=True)
        raise
    print(json.dumps({"status": "acquired", "lease": str(path), "record": redacted_record(slice_name, token, record["pid"], record["host"])}, sort_keys=True))
    return 0


def release(path: Path, slice_name: str) -> int:
    current = read_lease(path)
    if current is None:
        print(f"LEASE EMPTY: {path}")
        return 0
    if current.get("slice") != slice_name or current.get("pid") != os.getpid() or current.get("host") != socket.gethostname():
        print("LEASE DENIED: only the owning process and slice may release the lease", file=sys.stderr)
        return 2
    path.unlink()
    print(json.dumps({"status": "released", "lease": str(path)}))
    return 0


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    path = Path(args.lease_file)
    if args.dry_run:
        action = "release" if args.release else "acquire"
        print(json.dumps({"status": "dry-run", "action": action, "slice": args.slice, "lease": str(path), "credentials": REDACTED}, sort_keys=True))
        return 0
    try:
        return release(path, args.slice) if args.release else acquire(path, args.slice)
    except RuntimeError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
