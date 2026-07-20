#!/usr/bin/env python3
"""Slice standard-state preview frames from a finalized Codex pet atlas."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from PIL import Image

CELL_WIDTH = 192
CELL_HEIGHT = 208
STANDARD_ROWS = {
    "idle": 6,
    "running-right": 8,
    "running-left": 8,
    "waving": 4,
    "jumping": 5,
    "failed": 8,
    "waiting": 6,
    "running": 6,
    "review": 6,
}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("atlas")
    parser.add_argument("--output-dir", required=True)
    args = parser.parse_args()

    atlas_path = Path(args.atlas).expanduser().resolve()
    output_dir = Path(args.output_dir).expanduser().resolve()
    with Image.open(atlas_path) as opened:
        atlas = opened.convert("RGBA")
    expected_width = CELL_WIDTH * 8
    minimum_height = CELL_HEIGHT * len(STANDARD_ROWS)
    if atlas.width != expected_width or atlas.height < minimum_height:
        raise SystemExit(
            f"expected atlas width {expected_width} and at least {minimum_height}px height, "
            f"got {atlas.width}x{atlas.height}"
        )

    frames = []
    for row_index, (state, frame_count) in enumerate(STANDARD_ROWS.items()):
        state_dir = output_dir / state
        state_dir.mkdir(parents=True, exist_ok=True)
        for old in state_dir.glob("*.png"):
            old.unlink()
        for column in range(frame_count):
            left = column * CELL_WIDTH
            top = row_index * CELL_HEIGHT
            frame = atlas.crop((left, top, left + CELL_WIDTH, top + CELL_HEIGHT))
            output = state_dir / f"{column:02d}.png"
            frame.save(output)
            frames.append({"state": state, "column": column, "path": str(output)})

    print(
        json.dumps(
            {
                "ok": True,
                "atlas": str(atlas_path),
                "output_dir": str(output_dir),
                "frame_count": len(frames),
                "frames": frames,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
