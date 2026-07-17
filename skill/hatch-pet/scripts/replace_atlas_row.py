#!/usr/bin/env python3
"""Replace one complete standard row in an existing Codex pet atlas."""

from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image

from compose_atlas import (
    ATLAS_WIDTH,
    CELL_HEIGHT,
    CELL_WIDTH,
    ROW_SPECS,
    clear_transparent_rgb,
    find_row_frames,
    paste_centered,
)

STANDARD_HEIGHT = 9 * CELL_HEIGHT
EXTENDED_HEIGHT = 11 * CELL_HEIGHT
ROW_BY_STATE = {state: (row, frame_count) for state, row, frame_count in ROW_SPECS}


def load_source_atlas(path: Path) -> Image.Image:
    with Image.open(path) as opened:
        atlas = opened.convert("RGBA")
    if atlas.size not in {
        (ATLAS_WIDTH, STANDARD_HEIGHT),
        (ATLAS_WIDTH, EXTENDED_HEIGHT),
    }:
        raise SystemExit(
            "source atlas must be "
            f"{ATLAS_WIDTH}x{STANDARD_HEIGHT} or {ATLAS_WIDTH}x{EXTENDED_HEIGHT}; "
            f"got {atlas.width}x{atlas.height}"
        )
    return atlas


def replace_row(atlas: Image.Image, frames_root: Path, state: str) -> Image.Image:
    row, frame_count = ROW_BY_STATE[state]
    files = find_row_frames(frames_root, state, row)
    if len(files) < frame_count:
        raise SystemExit(
            f"{state} row needs {frame_count} frames, found {len(files)} under {frames_root}"
        )

    output = atlas.copy()
    row_top = row * CELL_HEIGHT
    # Clear only the active cells for this state. Unused cells and every other
    # standard or look-direction cell remain byte-for-byte identical as RGBA.
    for column in range(frame_count):
        left = column * CELL_WIDTH
        output.paste(
            (0, 0, 0, 0),
            (left, row_top, left + CELL_WIDTH, row_top + CELL_HEIGHT),
        )
        with Image.open(files[column]) as frame:
            paste_centered(output, frame, row, column)
    return output


def replace_row_from_atlas(
    atlas: Image.Image,
    replacement_atlas: Image.Image,
    state: str,
) -> Image.Image:
    if replacement_atlas.size != atlas.size:
        raise SystemExit(
            "replacement atlas dimensions must match source atlas; "
            f"got {replacement_atlas.width}x{replacement_atlas.height} and "
            f"{atlas.width}x{atlas.height}"
        )
    row, frame_count = ROW_BY_STATE[state]
    output = atlas.copy()
    top = row * CELL_HEIGHT
    for column in range(frame_count):
        left = column * CELL_WIDTH
        cell = replacement_atlas.crop(
            (left, top, left + CELL_WIDTH, top + CELL_HEIGHT)
        )
        output.paste(cell, (left, top))
    return output


def save_outputs(atlas: Image.Image, output: Path, webp_output: Path | None) -> None:
    atlas = clear_transparent_rgb(atlas)
    output.parent.mkdir(parents=True, exist_ok=True)
    atlas.save(output)
    if webp_output is not None:
        webp_output.parent.mkdir(parents=True, exist_ok=True)
        atlas.save(
            webp_output,
            format="WEBP",
            lossless=True,
            quality=100,
            method=6,
            exact=True,
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-atlas", required=True)
    replacement = parser.add_mutually_exclusive_group(required=True)
    replacement.add_argument("--frames-root")
    replacement.add_argument(
        "--replacement-atlas",
        help="Copy the state's active cells exactly from another same-size atlas.",
    )
    parser.add_argument("--state", required=True, choices=sorted(ROW_BY_STATE))
    parser.add_argument("--output", required=True)
    parser.add_argument("--webp-output")
    args = parser.parse_args()

    atlas = load_source_atlas(Path(args.source_atlas).expanduser().resolve())
    if args.frames_root:
        replaced = replace_row(
            atlas,
            Path(args.frames_root).expanduser().resolve(),
            args.state,
        )
    else:
        replacement_atlas = load_source_atlas(
            Path(args.replacement_atlas).expanduser().resolve()
        )
        replaced = replace_row_from_atlas(atlas, replacement_atlas, args.state)
    output = Path(args.output).expanduser().resolve()
    webp_output = (
        Path(args.webp_output).expanduser().resolve() if args.webp_output else None
    )
    save_outputs(replaced, output, webp_output)
    print(f"wrote {output}")
    if webp_output is not None:
        print(f"wrote {webp_output}")


if __name__ == "__main__":
    main()
