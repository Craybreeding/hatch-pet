from __future__ import annotations

import hashlib
from io import BytesIO
import json
from functools import lru_cache
from pathlib import Path
import sys

import pytest
from PIL import Image


SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))

import install_pet  # noqa: E402
from install_pet import install  # noqa: E402
from verify_pet_package import VerificationError, verify  # noqa: E402


@lru_cache(maxsize=4)
def fake_webp(marker: int = 0) -> bytes:
    image = Image.new("RGBA", (1536, 2288), (0, 0, 0, 0))
    image.putpixel((0, 0), (marker, 0, 0, 255))
    output = BytesIO()
    image.save(output, format="WEBP", lossless=True)
    return output.getvalue()


def make_package(
    root: Path,
    *,
    pet_id: str = "baozi",
    name: str = "package",
    marker: int = 0,
) -> Path:
    package = root / name
    package.mkdir()
    manifest = {
        "id": pet_id,
        "displayName": "Baozi",
        "description": "A calm test pet",
        "spriteVersionNumber": 2,
        "spritesheetPath": "spritesheet.webp",
    }
    (package / "pet.json").write_text(json.dumps(manifest))
    spritesheet = fake_webp(marker)
    (package / "spritesheet.webp").write_bytes(spritesheet)
    digest = hashlib.sha256(spritesheet).hexdigest()
    (package / "SHA256SUMS").write_text(f"{digest}  spritesheet.webp\n")
    return package


def test_verify_accepts_any_valid_pet_id(tmp_path: Path) -> None:
    package = make_package(tmp_path)
    result = verify(package, require_checksum=True)
    assert result["ok"] is True
    assert result["id"] == "baozi"
    assert (result["width"], result["height"]) == (1536, 2288)


def test_verify_rejects_path_like_id(tmp_path: Path) -> None:
    package = make_package(tmp_path, pet_id="../escape")
    with pytest.raises(VerificationError, match="lowercase"):
        verify(package)


def test_verify_rejects_header_only_webp(tmp_path: Path) -> None:
    package = make_package(tmp_path)
    header_only = (
        b"RIFF\x16\x00\x00\x00WEBPVP8X\x0a\x00\x00\x00"
        b"\x10\x00\x00\x00\xff\x05\x00\xef\x08\x00"
    )
    (package / "spritesheet.webp").write_bytes(header_only)
    digest = hashlib.sha256(header_only).hexdigest()
    (package / "SHA256SUMS").write_text(f"{digest}  spritesheet.webp\n")

    with pytest.raises(VerificationError, match="cannot be decoded"):
        verify(package, require_checksum=True)


def test_install_uses_pet_id_and_preserves_source(tmp_path: Path) -> None:
    package = make_package(tmp_path)
    source_hash = hashlib.sha256((package / "spritesheet.webp").read_bytes()).hexdigest()
    result = install(package, tmp_path / "codex-home")
    destination = tmp_path / "codex-home" / "pets" / "baozi"
    assert result["destination"] == str(destination.resolve())
    assert (
        hashlib.sha256((destination / "spritesheet.webp").read_bytes()).hexdigest()
        == source_hash
    )
    assert (
        hashlib.sha256((package / "spritesheet.webp").read_bytes()).hexdigest()
        == source_hash
    )


def test_install_backs_up_a_changed_existing_package(tmp_path: Path) -> None:
    first = make_package(tmp_path, name="first", marker=1)
    second = make_package(tmp_path, name="second", marker=2)
    codex_home = tmp_path / "codex-home"
    install(first, codex_home)
    first_hash = hashlib.sha256((first / "spritesheet.webp").read_bytes()).hexdigest()

    result = install(second, codex_home)

    assert result["backup"] is not None
    backup = Path(str(result["backup"]))
    assert (
        hashlib.sha256((backup / "spritesheet.webp").read_bytes()).hexdigest()
        == first_hash
    )
    assert (backup / "pet.json").is_file()


def test_install_replaces_stale_checksum_when_source_has_none(tmp_path: Path) -> None:
    first = make_package(tmp_path, name="first", marker=1)
    second = make_package(tmp_path, name="second", marker=2)
    (second / "SHA256SUMS").unlink()
    codex_home = tmp_path / "codex-home"
    install(first, codex_home)

    result = install(second, codex_home)

    destination = codex_home / "pets" / "baozi"
    assert result["backup"] is not None
    verified = verify(destination, require_checksum=True)
    assert verified["sha256"] == result["installedSha256"]


def test_install_rolls_back_when_post_swap_verification_fails(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    first = make_package(tmp_path, name="first", marker=1)
    second = make_package(tmp_path, name="second", marker=2)
    codex_home = tmp_path / "codex-home"
    install(first, codex_home)
    destination = codex_home / "pets" / "baozi"
    original_hash = hashlib.sha256(
        (destination / "spritesheet.webp").read_bytes()
    ).hexdigest()
    real_verify = install_pet.verify
    calls = 0

    def fail_on_post_swap(*args: object, **kwargs: object) -> dict[str, object]:
        nonlocal calls
        calls += 1
        if calls == 3:
            raise VerificationError("forced post-swap failure")
        return real_verify(*args, **kwargs)

    monkeypatch.setattr(install_pet, "verify", fail_on_post_swap)

    with pytest.raises(VerificationError, match="forced post-swap failure"):
        install(second, codex_home)

    restored_hash = hashlib.sha256(
        (destination / "spritesheet.webp").read_bytes()
    ).hexdigest()
    assert restored_hash == original_hash
    assert verify(destination, require_checksum=True)["sha256"] == original_hash


def test_install_rejects_symlinked_pet_directory(tmp_path: Path) -> None:
    package = make_package(tmp_path)
    codex_home = tmp_path / "codex-home"
    outside = tmp_path / "outside"
    outside.mkdir()
    pets = codex_home / "pets"
    pets.mkdir(parents=True)
    (pets / "baozi").symlink_to(outside, target_is_directory=True)

    with pytest.raises(VerificationError, match="symlinked pet directory"):
        install(package, codex_home)


def test_dry_run_rejects_symlinked_pet_directory(tmp_path: Path) -> None:
    package = make_package(tmp_path)
    codex_home = tmp_path / "codex-home"
    outside = tmp_path / "outside"
    outside.mkdir()
    pets = codex_home / "pets"
    pets.mkdir(parents=True)
    (pets / "baozi").symlink_to(outside, target_is_directory=True)

    with pytest.raises(VerificationError, match="symlinked pet directory"):
        install(package, codex_home, dry_run=True)


def test_install_rejects_symlinked_pet_file(tmp_path: Path) -> None:
    package = make_package(tmp_path)
    codex_home = tmp_path / "codex-home"
    destination = codex_home / "pets" / "baozi"
    destination.mkdir(parents=True)
    outside = tmp_path / "outside.webp"
    outside.write_bytes(b"do not overwrite")
    (destination / "spritesheet.webp").symlink_to(outside)

    with pytest.raises(VerificationError, match="symlinked pet file"):
        install(package, codex_home)
    assert outside.read_bytes() == b"do not overwrite"


def test_install_is_idempotent_when_source_is_already_installed(tmp_path: Path) -> None:
    package = make_package(tmp_path)
    codex_home = tmp_path / "codex-home"
    install(package, codex_home)
    installed = codex_home / "pets" / "baozi"

    result = install(installed, codex_home)

    assert result["alreadyInstalled"] is True
    assert result["backup"] is None
