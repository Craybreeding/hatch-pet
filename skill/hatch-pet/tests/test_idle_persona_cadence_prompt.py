import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SKILL_DIR = Path(__file__).resolve().parents[1]
PREPARE = SKILL_DIR / "scripts" / "prepare_pet_run.py"


class IdlePersonaCadencePromptTest(unittest.TestCase):
    def test_idle_prompts_hold_lazy_personas_without_becoming_static(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            run_dir = Path(temporary_directory) / "run"
            subprocess.run(
                [
                    sys.executable,
                    str(PREPARE),
                    "--pet-name",
                    "Lazy Cat",
                    "--pet-notes",
                    "a sleepy low-energy cat that rests most of the time",
                    "--output-dir",
                    str(run_dir),
                ],
                check=True,
                capture_output=True,
                text=True,
            )

            for prompt_path in (
                run_dir / "prompts" / "rows" / "idle.md",
                run_dir / "prompts" / "row-retries" / "idle.md",
            ):
                prompt = prompt_path.read_text()
                self.assertIn("Motion density must match the stated persona", prompt)
                self.assertIn("repeated held poses are expected", prompt)
                self.assertIn("at least one readable micro-variation", prompt)
                self.assertIn("continuous head turn, gaze scan, or pose change", prompt)
                self.assertNotIn(
                    "do not repeat effectively identical copies across the loop", prompt
                )

    def test_pet_notes_terminal_punctuation_is_not_duplicated(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            run_dir = Path(temporary_directory) / "run"
            subprocess.run(
                [
                    sys.executable,
                    str(PREPARE),
                    "--pet-name",
                    "Mika",
                    "--pet-notes",
                    "a quiet calico cat.",
                    "--output-dir",
                    str(run_dir),
                ],
                check=True,
                capture_output=True,
                text=True,
            )

            base_prompt = (run_dir / "prompts" / "base-pet.md").read_text()
            idle_prompt = (run_dir / "prompts" / "rows" / "idle.md").read_text()
            self.assertNotIn("cat..", base_prompt)
            self.assertNotIn("cat..", idle_prompt)


if __name__ == "__main__":
    unittest.main()
