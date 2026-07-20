import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageDraw

SKILL_DIR = Path(__file__).resolve().parents[1]
SCRIPT = SKILL_DIR / "scripts" / "extract_atlas_preview_frames.py"


class ExtractAtlasPreviewFramesTest(unittest.TestCase):
    def test_slices_only_active_standard_cells_without_pixel_changes(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            atlas_path = root / "atlas.png"
            output_dir = root / "frames"
            atlas = Image.new("RGBA", (1536, 2288), (0, 0, 0, 0))
            draw = ImageDraw.Draw(atlas)
            for row in range(11):
                for column in range(8):
                    left = column * 192
                    top = row * 208
                    draw.rectangle(
                        (left + 12, top + 12, left + 179, top + 195),
                        fill=(row * 19 % 256, column * 31 % 256, 100, 255),
                    )
            atlas.save(atlas_path)

            result = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPT),
                    str(atlas_path),
                    "--output-dir",
                    str(output_dir),
                ],
                check=True,
                capture_output=True,
                text=True,
            )
            payload = json.loads(result.stdout)
            self.assertTrue(payload["ok"])
            self.assertEqual(payload["frame_count"], 57)
            self.assertEqual(len(list((output_dir / "idle").glob("*.png"))), 6)
            self.assertEqual(
                len(list((output_dir / "running-left").glob("*.png"))), 8
            )

            with Image.open(output_dir / "review" / "05.png") as opened:
                sliced = opened.convert("RGBA")
            expected = atlas.crop((5 * 192, 8 * 208, 6 * 192, 9 * 208))
            self.assertEqual(sliced.tobytes(), expected.tobytes())

    def test_rejects_wrong_atlas_width(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            atlas_path = root / "atlas.png"
            Image.new("RGBA", (100, 2288), (0, 0, 0, 0)).save(atlas_path)
            result = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPT),
                    str(atlas_path),
                    "--output-dir",
                    str(root / "frames"),
                ],
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("expected atlas width", result.stderr)


if __name__ == "__main__":
    unittest.main()
