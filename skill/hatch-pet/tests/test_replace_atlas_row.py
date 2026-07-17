import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageDraw

SKILL_DIR = Path(__file__).resolve().parents[1]
MODULE_PATH = SKILL_DIR / "scripts" / "replace_atlas_row.py"
sys.path.insert(0, str(MODULE_PATH.parent))
SPEC = importlib.util.spec_from_file_location("replace_atlas_row", MODULE_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError(f"Unable to load {MODULE_PATH}")
REPLACER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(REPLACER)


class ReplaceAtlasRowTest(unittest.TestCase):
    def make_source(self, path: Path, rows: int = 11) -> Image.Image:
        atlas = Image.new("RGBA", (1536, rows * 208), (0, 0, 0, 0))
        draw = ImageDraw.Draw(atlas)
        for row in range(rows):
            for column in range(8):
                left = column * 192
                top = row * 208
                draw.rectangle(
                    (left + 10, top + 10, left + 181, top + 197),
                    fill=(row * 17 % 256, column * 29 % 256, 90, 255),
                )
        atlas.save(path)
        return atlas

    def make_idle_frames(self, root: Path, count: int = 6) -> None:
        idle = root / "idle"
        idle.mkdir(parents=True)
        for index in range(count):
            frame = Image.new("RGBA", (192, 208), (0, 0, 0, 0))
            ImageDraw.Draw(frame).rectangle(
                (30, 20, 161, 197), fill=(240, 20 + index, 30, 255)
            )
            frame.save(idle / f"{index:02d}.png")

    def test_replaces_only_active_idle_cells_in_v2_atlas(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            source_path = root / "source.png"
            output_path = root / "output.png"
            source = self.make_source(source_path)
            self.make_idle_frames(root / "frames")

            subprocess.run(
                [
                    sys.executable,
                    str(MODULE_PATH),
                    "--source-atlas",
                    str(source_path),
                    "--frames-root",
                    str(root / "frames"),
                    "--state",
                    "idle",
                    "--output",
                    str(output_path),
                ],
                check=True,
                capture_output=True,
                text=True,
            )

            with Image.open(output_path) as opened:
                output = opened.convert("RGBA")
            self.assertEqual(output.size, (1536, 2288))
            for column in range(6):
                left = column * 192
                self.assertNotEqual(
                    source.crop((left, 0, left + 192, 208)).tobytes(),
                    output.crop((left, 0, left + 192, 208)).tobytes(),
                )
            # Idle's unused cells and every other row, including both look rows,
            # are preserved exactly.
            self.assertEqual(
                source.crop((6 * 192, 0, 1536, 208)).tobytes(),
                output.crop((6 * 192, 0, 1536, 208)).tobytes(),
            )
            self.assertEqual(
                source.crop((0, 208, 1536, 2288)).tobytes(),
                output.crop((0, 208, 1536, 2288)).tobytes(),
            )

    def test_rejects_missing_frames(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            source_path = root / "source.png"
            self.make_source(source_path)
            self.make_idle_frames(root / "frames", count=5)
            with self.assertRaisesRegex(SystemExit, "needs 6 frames"):
                REPLACER.replace_row(
                    REPLACER.load_source_atlas(source_path),
                    root / "frames",
                    "idle",
                )

    def test_can_restore_untouched_cells_after_full_atlas_cleanup(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            source_path = root / "source.png"
            replacement_path = root / "cleaned.png"
            source = self.make_source(source_path)
            cleaned = source.copy()
            ImageDraw.Draw(cleaned).rectangle(
                (0, 0, 6 * 192 - 1, 207), fill=(1, 2, 3, 255)
            )
            ImageDraw.Draw(cleaned).rectangle(
                (0, 208, 1535, 2277), fill=(200, 100, 50, 255)
            )
            cleaned.save(replacement_path)

            output = REPLACER.replace_row_from_atlas(
                REPLACER.load_source_atlas(source_path),
                REPLACER.load_source_atlas(replacement_path),
                "idle",
            )
            self.assertEqual(
                output.crop((0, 0, 6 * 192, 208)).tobytes(),
                cleaned.crop((0, 0, 6 * 192, 208)).tobytes(),
            )
            self.assertEqual(
                output.crop((6 * 192, 0, 1536, 208)).tobytes(),
                source.crop((6 * 192, 0, 1536, 208)).tobytes(),
            )
            self.assertEqual(
                output.crop((0, 208, 1536, 2288)).tobytes(),
                source.crop((0, 208, 1536, 2288)).tobytes(),
            )

    def test_rejects_wrong_source_dimensions(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            source_path = Path(temporary_directory) / "source.png"
            Image.new("RGBA", (100, 100), (0, 0, 0, 0)).save(source_path)
            with self.assertRaisesRegex(SystemExit, "source atlas must be"):
                REPLACER.load_source_atlas(source_path)

    def test_rejects_mismatched_replacement_atlas_dimensions(self) -> None:
        source = Image.new("RGBA", (1536, 2288), (0, 0, 0, 0))
        replacement = Image.new("RGBA", (1536, 1872), (0, 0, 0, 0))
        with self.assertRaisesRegex(SystemExit, "dimensions must match"):
            REPLACER.replace_row_from_atlas(source, replacement, "idle")


if __name__ == "__main__":
    unittest.main()
