from pathlib import Path


SKILL_DIR = Path(__file__).resolve().parents[1]


def test_visible_halo_is_not_waived_by_deterministic_cleanup() -> None:
    skill = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    workflow = (SKILL_DIR / "references" / "full-workflow.md").read_text(
        encoding="utf-8"
    )
    worker_prompts = (SKILL_DIR / "references" / "worker-prompts.md").read_text(
        encoding="utf-8"
    )

    assert "colored rim/halo on an app-like background" in skill
    assert "app-like light background and a contrasting neutral background" in workflow
    assert "requires source repair or a fresh single-pass candidate" in workflow
    assert "even when deterministic cleanup passes" in worker_prompts


def test_explicit_required_brand_mark_has_a_narrow_exception() -> None:
    rubric = (SKILL_DIR / "references" / "qa-rubric.md").read_text(
        encoding="utf-8"
    )
    worker_prompts = (SKILL_DIR / "references" / "worker-prompts.md").read_text(
        encoding="utf-8"
    )

    assert "user explicitly requires a referenced brand mark" in rubric
    assert "recognizable and consistently placed" in rubric
    assert "user explicitly requires one identifiable branded prop" in worker_prompts
    assert "reject every unrequested mark" in worker_prompts
