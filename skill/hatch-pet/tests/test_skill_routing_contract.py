from pathlib import Path


SKILL_DIR = Path(__file__).resolve().parents[1]


def test_real_pet_photo_route_is_explicit_and_progressive() -> None:
    skill = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    photo_contract = SKILL_DIR / "references" / "photo-input-contract.md"

    assert "uploaded pet photos" in skill
    assert "New pet from real-animal photos" in skill
    assert "references/photo-input-contract.md" in skill
    assert "Before delegating any visual job" in skill
    assert "Before generating, repairing, or approving rows 9-10" in skill
    assert photo_contract.is_file()


def test_full_workflow_uses_only_the_safe_install_route() -> None:
    workflow = (SKILL_DIR / "references" / "full-workflow.md").read_text(
        encoding="utf-8"
    )
    package_verify = (
        'verify_pet_package.py" "$PACKAGE_DIR"'
    )
    safe_install = 'install_pet.py" "$PACKAGE_DIR"'
    installed_readback = 'verify_pet_package.py" "$PET_DIR" --require-checksum'

    assert package_verify in workflow
    assert safe_install in workflow
    assert installed_readback in workflow
    assert workflow.index(package_verify) < workflow.index(safe_install)
    assert workflow.index(safe_install) < workflow.index(installed_readback)
    assert 'mkdir -p "$PET_DIR"' not in workflow
    assert 'cp "$RUN_DIR/final/spritesheet-extended.webp" "$PET_DIR' not in workflow
    assert '> "$PET_DIR/pet.json"' not in workflow


def test_direction_evidence_is_created_only_after_final_cleanup_and_validation() -> None:
    workflow = (SKILL_DIR / "references" / "full-workflow.md").read_text(
        encoding="utf-8"
    )
    look_workflow = (
        SKILL_DIR / "references" / "look-direction-workflow.md"
    ).read_text(encoding="utf-8")

    assemble = workflow.index("scripts/assemble_extended_atlas.py")
    despill = workflow.index("scripts/despill_chroma_edges.py")
    validate = workflow.index("scripts/validate_atlas.py")
    focused_sheet = workflow.index("scripts/make_direction_qa_sheet.py")
    blind_sheet = workflow.index("scripts/make_direction_blind_qa_sheet.py")
    package_verify = workflow.index('verify_pet_package.py" "$PACKAGE_DIR"')

    assert assemble < despill < validate < focused_sheet < blind_sheet < package_verify
    assert "scripts/make_direction_qa_sheet.py" not in look_workflow
    assert "scripts/make_direction_blind_qa_sheet.py" not in look_workflow
    assert "immutable focused/blind sheets" in look_workflow
    assert "Any later pixel change invalidates all downstream direction evidence" in look_workflow
