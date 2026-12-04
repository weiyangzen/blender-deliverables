#!/usr/bin/env python3
"""Verify SHA-256 integrity of a downloaded release archive volume."""
import hashlib
import pathlib
import sys


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(4 * 1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    if len(sys.argv) != 3:
        print("Usage: python3 verify_release.py <file> <expected_sha256>", file=sys.stderr)
        return 2
    path = pathlib.Path(sys.argv[1])
    want = sys.argv[2].lower().removeprefix("sha256:")
    got = sha256_file(path)
    if got != want:
        print(f"MISMATCH: expected {want}, got {got}", file=sys.stderr)
        return 1
    print(f"OK: {path.name} sha256:{got}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
