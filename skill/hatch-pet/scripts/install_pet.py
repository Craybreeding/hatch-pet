#!/usr/bin/env python3
"""Install a verified Codex v2 pet package with a non-destructive backup."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile

from verify_pet_package import VerificationError, verify


def install(package_dir: Path, codex_home: Path, *, dry_run: bool = False) -> dict[str, object]:
    result = verify(package_dir)
    pets_root = (codex_home.expanduser() / "pets").resolve()
    destination = pets_root / str(result["id"])

    response: dict[str, object] = {
        **result,
        "destination": str(destination.resolve()),
        "dryRun": dry_run,
        "backup": None,
        "alreadyInstalled": False,
    }
    if destination.is_symlink():
        raise VerificationError(
            f"refusing to install through symlinked pet directory: {destination}"
        )
    if destination.exists() and not destination.is_dir():
        raise VerificationError(f"pet destination exists but is not a directory: {destination}")

    current_files = [
        destination / "pet.json",
        destination / "spritesheet.webp",
        destination / "SHA256SUMS",
    ]
    for target in current_files:
        if target.is_symlink():
            raise VerificationError(f"refusing to overwrite symlinked pet file: {target}")

    if package_dir.resolve() == destination.resolve():
        response["alreadyInstalled"] = True
        response["installedSha256"] = result["sha256"]
        return response
    if dry_run:
        return response

    pets_root.mkdir(parents=True, exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix=f".{result['id']}.incoming-", dir=pets_root))
    moved_existing = False
    stage_installed = False
    backup_dir: Path | None = None
    try:
        shutil.copy2(package_dir / "pet.json", stage / "pet.json")
        shutil.copy2(package_dir / "spritesheet.webp", stage / "spritesheet.webp")
        (stage / "SHA256SUMS").write_text(
            f"{result['sha256']}  spritesheet.webp\n",
            encoding="utf-8",
        )
        staged = verify(stage, require_checksum=True)

        if destination.is_dir():
            comparable = ["pet.json", "spritesheet.webp", "SHA256SUMS"]
            if all(
                (destination / name).is_file()
                and (destination / name).read_bytes() == (stage / name).read_bytes()
                for name in comparable
            ):
                response["alreadyInstalled"] = True
                response["installedSha256"] = staged["sha256"]
                return response

            backups_root = pets_root / ".hatch-pet-backups"
            pet_backups = backups_root / str(result["id"])
            if backups_root.is_symlink() or pet_backups.is_symlink():
                raise VerificationError(
                    f"refusing to write through symlinked backup path: {pet_backups}"
                )
            pet_backups.mkdir(parents=True, exist_ok=True)
            stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
            backup_dir = pet_backups / stamp
            destination.replace(backup_dir)
            moved_existing = True

        try:
            stage.replace(destination)
            stage_installed = True
        except OSError:
            if moved_existing and backup_dir is not None and not destination.exists():
                backup_dir.replace(destination)
                moved_existing = False
            raise

        installed = verify(destination, require_checksum=True)
        response["backup"] = str(backup_dir.resolve()) if backup_dir else None
        response["installedSha256"] = installed["sha256"]
        return response
    except Exception:
        if moved_existing and backup_dir is not None:
            if destination.exists():
                shutil.rmtree(destination)
            backup_dir.replace(destination)
        elif stage_installed and destination.exists():
            shutil.rmtree(destination)
        raise
    finally:
        if stage.exists():
            shutil.rmtree(stage)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package_dir", type=Path)
    parser.add_argument(
        "--codex-home",
        type=Path,
        default=Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")),
    )
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    try:
        result = install(args.package_dir, args.codex_home, dry_run=args.dry_run)
    except (OSError, json.JSONDecodeError, VerificationError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 1

    print(json.dumps(result, ensure_ascii=False, indent=2))
    if not args.dry_run:
        print("In Codex Desktop: Settings → Personalization → Pets → Refresh → Select → Wake Pet")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
