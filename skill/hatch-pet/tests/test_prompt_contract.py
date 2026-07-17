import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image


SKILL_DIR = Path(__file__).resolve().parents[1]
PREPARE = SKILL_DIR / "scripts" / "prepare_pet_run.py"


class PromptContractTest(unittest.TestCase):
    def prepare_run(self, temporary_directory: str) -> Path:
        root = Path(temporary_directory)
        references = []
        for index, color in enumerate(((190, 120, 80), (80, 140, 190)), start=1):
            path = root / f"reference-{index}.png"
            Image.new("RGB", (40, 40), color).save(path)
            references.append(path)
        prop_reference = root / "approved-macbook.png"
        Image.new("RGB", (40, 40), (180, 180, 180)).save(prop_reference)

        run_dir = root / "run"
        command = [
            sys.executable,
            str(PREPARE),
            "--pet-name",
            "Mika",
            "--pet-notes",
            "a quiet calico cat",
            "--identity-anchor",
            "black patch stays on Mika's left ear",
            "--identity-anchor",
            "orange tail rings keep their original order",
            "--state-required-detail",
            "running=approved Apple mark centered on the silver laptop lid",
            "--state-reference",
            (
                f"running={prop_reference}::approved MacBook Air shape and "
                "user-required lid mark"
            ),
            "--avoid",
            "purple or blue rim around the cat or laptop",
            "--output-dir",
            str(run_dir),
        ]
        for reference in references:
            command.extend(("--reference", str(reference)))
        subprocess.run(command, check=True, capture_output=True, text=True)
        return run_dir

    def test_identity_details_and_avoidances_flow_to_every_prompt_family(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            run_dir = self.prepare_run(temporary_directory)
            request = json.loads((run_dir / "pet_request.json").read_text())

            self.assertEqual(
                request["identity_anchors"],
                [
                    "black patch stays on Mika's left ear",
                    "orange tail rings keep their original order",
                ],
            )
            self.assertEqual(request["required_visible_details"], [])
            self.assertEqual(
                request["state_required_details"],
                {
                    "running": [
                        "approved Apple mark centered on the silver laptop lid"
                    ]
                },
            )
            self.assertEqual(len(request["avoid"]), 1)

            shared_prompt_paths = (
                run_dir / "prompts" / "base-pet.md",
                run_dir / "prompts" / "rows" / "running.md",
                run_dir / "prompts" / "rows" / "look-row-9.md",
                run_dir / "prompts" / "look-cardinals.md",
            )
            for prompt_path in shared_prompt_paths:
                prompt = prompt_path.read_text()
                self.assertIn("IDENTITY ANCHORS", prompt)
                self.assertIn("black patch stays on Mika's left ear", prompt)
                self.assertIn("USER AVOIDANCES", prompt)
                self.assertIn("purple or blue rim", prompt)

            running_prompt = shared_prompt_paths[1].read_text()
            self.assertIn("REQUIRED VISIBLE DETAILS", running_prompt)
            self.assertIn("Apple mark", running_prompt)
            for unrelated_prompt in (
                shared_prompt_paths[0],
                shared_prompt_paths[2],
                shared_prompt_paths[3],
            ):
                self.assertNotIn("Apple mark", unrelated_prompt.read_text())

    def test_rows_are_loops_and_repairs_are_diagnosis_scoped(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            run_dir = self.prepare_run(temporary_directory)
            row_prompt = (run_dir / "prompts" / "rows" / "running.md").read_text()
            repair_prompt = (
                run_dir / "prompts" / "row-repairs" / "running.md"
            ).read_text()

            self.assertIn("CHANGE ONLY THE STATE ACTION", row_prompt)
            self.assertIn("not unrelated poster poses", row_prompt)
            self.assertIn("final frame must hand off cleanly to the first", row_prompt)
            self.assertIn("192x208", row_prompt)
            self.assertIn("DIAGNOSED FAILURE", repair_prompt)
            self.assertIn("CHANGE ONLY", repair_prompt)
            self.assertIn("Do not redesign, restyle, add polish", repair_prompt)

    def test_manifest_labels_reference_roles_and_exposes_repair_prompts(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            run_dir = self.prepare_run(temporary_directory)
            manifest = json.loads((run_dir / "imagegen-jobs.json").read_text())
            jobs = {job["id"]: job for job in manifest["jobs"]}

            base_roles = [item["role"] for item in jobs["base"]["input_images"]]
            running_roles = [
                item["role"] for item in jobs["running"]["input_images"]
            ]
            look_roles = [
                item["role"] for item in jobs["look-row-9"]["input_images"]
            ]
            self.assertIn("pet identity evidence 1", base_roles[0])
            self.assertIn("do not copy photo framing or background", base_roles[0])
            self.assertIn("pet identity evidence 2", base_roles[1])
            self.assertFalse(any("MacBook Air" in role for role in base_roles))
            self.assertTrue(any("MacBook Air" in role for role in running_roles))
            self.assertFalse(any("MacBook Air" in role for role in look_roles))
            self.assertEqual(
                jobs["running"]["repair_prompt_file"],
                "prompts/row-repairs/running.md",
            )
            self.assertEqual(
                jobs["look-row-9"]["repair_prompt_file"],
                "prompts/row-repairs/look-row-9.md",
            )

    def test_state_required_detail_rejects_unknown_state(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            result = subprocess.run(
                [
                    sys.executable,
                    str(PREPARE),
                    "--pet-name",
                    "Mika",
                    "--state-required-detail",
                    "dancing=extra hat",
                    "--output-dir",
                    str(Path(temporary_directory) / "run"),
                ],
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("invalid --state-required-detail state", result.stderr)


if __name__ == "__main__":
    unittest.main()
