#!/usr/bin/env python3
"""Verify a packaged Codex v2 pet, including a full WebP decode."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

EXPECTED_SIZE = (1536, 2288)
EXPECTED_VERSION = 2
PET_ID_RE = re.compile(r"^[a-z0-9](?:[a-z0-9-]{0,62}[a-z0-9])?$")


class VerificationError(ValueError):
    pass


def webp_dimensions(path: Path) -> tuple[int, int]:
    try:
        from PIL import Image, UnidentifiedImageError
    except ImportError as exc:
        raise VerificationError(
            "Pillow is required to decode and verify spritesheet.webp"
        ) from exc

    try:
        with Image.open(path) as image:
            if image.format != "WEBP":
                raise VerificationError(
                    f"spritesheet.webp must decode as WEBP, got {image.format or 'unknown'}"
                )
            dimensions = image.size
            image.load()
    except VerificationError:
        raise
    except (OSError, UnidentifiedImageError) as exc:
        raise VerificationError(f"spritesheet.webp cannot be decoded: {exc}") from exc
    return dimensions


def expected_checksum(package_dir: Path) -> str | None:
    checksum_path = package_dir / "SHA256SUMS"
    if not checksum_path.is_file():
        return None
    entries = [
        line.split()
        for line in checksum_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    if len(entries) != 1 or len(entries[0]) != 2 or entries[0][1] != "spritesheet.webp":
        raise VerificationError("SHA256SUMS must contain exactly one spritesheet.webp entry")
    if not re.fullmatch(r"[0-9a-fA-F]{64}", entries[0][0]):
        raise VerificationError("SHA256SUMS contains an invalid SHA-256 digest")
    return entries[0][0].lower()


def verify(package_dir: Path, *, require_checksum: bool = False) -> dict[str, object]:
    manifest_path = package_dir / "pet.json"
    if not manifest_path.is_file():
        raise VerificationError("pet.json is missing")

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if not isinstance(manifest, dict):
        raise VerificationError("pet.json must contain a JSON object")
    pet_id = manifest.get("id")
    if not isinstance(pet_id, str) or not PET_ID_RE.fullmatch(pet_id):
        raise VerificationError("pet id must use lowercase letters, digits, and internal hyphens")
    if not isinstance(manifest.get("displayName"), str) or not manifest["displayName"].strip():
        raise VerificationError("displayName must be a non-empty string")
    if not isinstance(manifest.get("description"), str) or not manifest["description"].strip():
        raise VerificationError("description must be a non-empty string")
    if manifest.get("spriteVersionNumber") != EXPECTED_VERSION:
        raise VerificationError("spriteVersionNumber must be 2")
    if manifest.get("spritesheetPath") != "spritesheet.webp":
        raise VerificationError("spritesheetPath must be spritesheet.webp")

    spritesheet_path = package_dir / "spritesheet.webp"
    if not spritesheet_path.is_file():
        raise VerificationError("spritesheet.webp is missing")

    dimensions = webp_dimensions(spritesheet_path)
    if dimensions != EXPECTED_SIZE:
        raise VerificationError(
            f"atlas dimensions must be {EXPECTED_SIZE[0]}x{EXPECTED_SIZE[1]}, got {dimensions[0]}x{dimensions[1]}"
        )

    digest = hashlib.sha256(spritesheet_path.read_bytes()).hexdigest()
    expected = expected_checksum(package_dir)
    if require_checksum and expected is None:
        raise VerificationError("SHA256SUMS is required but missing")
    if expected is not None and digest != expected:
        raise VerificationError(f"spritesheet checksum mismatch: expected {expected}, got {digest}")

    return {
        "ok": True,
        "id": pet_id,
        "displayName": manifest["displayName"],
        "spriteVersionNumber": manifest["spriteVersionNumber"],
        "width": dimensions[0],
        "height": dimensions[1],
        "sha256": digest,
        "checksumFile": expected is not None,
        "package": str(package_dir.resolve()),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package_dir", type=Path)
    parser.add_argument("--require-checksum", action="store_true")
    args = parser.parse_args()

    try:
        result = verify(args.package_dir, require_checksum=args.require_checksum)
    except (OSError, json.JSONDecodeError, VerificationError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 1

    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
