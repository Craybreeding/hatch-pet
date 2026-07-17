# Prompt benchmark

Hatch Pet's prompt contract was compared against current image-generation guidance and established Codex pet workflows. The implementation adapts the useful patterns rather than copying another project's prompt text.

## Sources reviewed

- [OpenAI image-generation prompting guide](https://openai.com/academy/image-generation/): concise purpose/subject/action/style prompts, explicit input roles, and targeted edits that change only the diagnosed element.
- [OpenAI's curated Hatch Pet skill](https://github.com/openai/skills/blob/main/skills/.curated/hatch-pet/SKILL.md): state-specific sprite prompts with longer policy and deterministic QA kept outside every generation prompt.
- [codex-pet-generator](https://github.com/wyddy7/codex-pet-generator): tiny-UI semantic readability, loop closure, canon anchors, and an ordered acceptance ladder.
- [hatch-pet-plus](https://github.com/leduy-it/hatch-pet-plus): artifact-backed QA, measured chroma/scale failure lessons, and repair escalation when repeated prompt changes stop converging.
- [awesome-codex-pet](https://github.com/legeling/awesome-codex-pet) and [codex-pets-react](https://github.com/backnotprop/codex-pets-react): community atlas/runtime conventions and examples of pet-state consumption.

## Adopted contract

- Label each visual input by role instead of presenting an undifferentiated image pile, and scope prop/mark references to the state that uses them.
- Separate identity/style/layout locks from the single state action that may change.
- Preserve explicit asymmetric anchors and permanent/state-scoped user-required visible details at final pet size without leaking a state prop into unrelated rows.
- Treat every row as a sequential loop whose last frame hands off to its first.
- Keep first-attempt prompts bounded; put policy and validation in references and scripts.
- Generate evidence-scoped repair prompts that change only the diagnosed failure.
- Review state meaning before polish, then loop, identity, scale, anatomy/prop contact, required details, and packing/chroma safety.

The executable contract lives in `skill/hatch-pet/references/prompt-contract.md`, `prepare_pet_run.py`, and regression tests under `skill/hatch-pet/tests`.
