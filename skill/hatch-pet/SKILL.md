---
name: hatch-pet
description: Turn uploaded pet photos, animal references, character art, brand cues, or text descriptions into installable Codex-compatible v2 animated pets; also repair, validate, visually QA, and package existing pets. Use when a user asks to make their cat, dog, bird, rabbit, other animal, mascot, or avatar into a custom Codex pet, or needs an 8x11 spritesheet with all 9 standard animation rows, 16 look directions, deterministic QA, and spriteVersionNumber 2 packaging.
---

<!-- Derived from OpenAI's curated hatch-pet skill (Apache-2.0); modified in this project. -->

# Hatch Pet

## Purpose

Produce or repair a Codex v2 pet without weakening identity, animation semantics, transparency, or visual QA. A newly packaged pet is always an 8x11 atlas with `192x208` cells, final dimensions `1536x2288`, and `spriteVersionNumber: 2`. The 8x9 atlas is an intermediate review artifact only.

## Read the right references

Load references at the stage that needs them; every `must read` gate below is mandatory before that stage:

- New pet from real-animal photos: **must first read** `references/photo-input-contract.md`, then `references/codex-pet-contract.md`, `references/animation-rows.md`, and `references/full-workflow.md` for intake and preparation.
- New pet from art/text, or v1-to-v2 upgrade: **must first read** `references/codex-pet-contract.md`, `references/animation-rows.md`, and `references/full-workflow.md`.
- Before preparing any visual job: **must read** `references/prompt-contract.md`.
- Before delegating any visual job: **must read** `references/worker-prompts.md`.
- Before generating, repairing, or approving rows 9-10: **must read** `references/look-direction-workflow.md`.
- Before final review, packaging, or installation: **must read** `references/qa-rubric.md`.
- Standard-row repair on an installed pet: **must first read** `references/animation-rows.md` and `references/repair-workflow.md`; then apply the worker and final-review gates above only when those stages begin.
- Look-row repair: **must read** the standard-row repair set and `references/look-direction-workflow.md` before changing the look row.
- Bare brand/company/product request: **must read** `references/brand-discovery.md` before entering the applicable new-pet route.
- State or row explanation only: **must read** `references/animation-rows.md` and show actual row GIFs or labeled strips from the installed atlas.

Do not load every reference for a narrow repair or explanation.

## Input and upgrade rules

Treat character art, generated images, standard/v2 atlases, contact sheets, and built-in pet art as grounding inputs.

- Treat photos of one real pet as one identity set. Prefer 3-5 complementary photos, but accept one strong image and record uncertainty instead of inventing hidden traits.
- Before row generation, lock species, face geometry, eye and nose details, coat/feather markings, proportions, tail, ears, paws, and stable accessories in `qa/identity-brief.md`; pass the compact evidence-backed lock through `--pet-notes` to every row.
- Pass stable asymmetric/body-side traits through repeated `--identity-anchor`, permanent user-required final-size details through repeated `--required-visible-detail`, state-only details through repeated `--state-required-detail STATE=DETAIL`, and explicit visual rejections through repeated `--avoid`. Use a required brand mark only when the user explicitly requests it and supplies or approves the reference; never invent other marks.
- Ask a blocking question only when references show multiple plausible animals or materially conflicting identity traits. Translate optional personality traits into motion amplitude, motion density, posture, expression, and state behavior; otherwise infer a neutral personality.
- Keep original pet photos local to the run. Never copy them into the package, repository, QA contact sheet, or completion notification. Show the finished contact sheet and actual state GIFs before completion.
- Preserve user art as a visual reference; do not assume it already has final cell geometry.
- For a valid 8x9 atlas, validate rows 0-8, then generate rows 9-10 and package v2.
- For an 8x11 atlas, preserve approved rows. Repair a standard row as one complete row. Repair a look cell by regenerating its complete coherent eight-frame row.
- For a built-in pet, extract a neutral or idle frame as the canonical identity reference.
- Include every image that defines face, markings, proportions, material, palette, hair/ears/flame, props, or look mechanics.
- Pass pet-identity photos/art through `--reference`. Pass a prop, mark, pose, or construction reference that belongs to only one prompt family through `--state-reference STATE=/absolute/path::ROLE`; do not attach it globally and let it leak into unrelated rows.
- Use a dedicated neutral/front frame when available; `000` in row 9 is up, never neutral.

If the user omits a name or description, infer a concise one from the concept or references. If no reference exists, generate the base pet first and use the approved result as canonical identity.

## Generation boundary

Use `$imagegen` for every normal visual generation or edit. Before generation, read and follow:

```text
${CODEX_HOME:-$HOME/.codex}/skills/.system/imagegen/SKILL.md
```

Do not call an image API, image CLI, local drawing routine, or one-off generator. Let `$imagegen` choose its built-in-first path and ask the user if it requires a fallback confirmation.

Use this skill's scripts only for deterministic preparation, extraction, mirroring, registration, assembly, validation, contact sheets, previews, and cleanup. Do not use scripts to invent missing visual content.

## Runtime and storage

Before any bundled script, call `load_workspace_dependencies` when available and use the exact returned Python path for every command. If that dependency tool is unavailable, use an explicitly resolved local Python only after this probe succeeds:

```bash
PYTHON="${PYTHON:-$(command -v python3)}"
"$PYTHON" -c 'from PIL import Image; print(Image.__version__)'
```

Record the fallback. Do not install into or mutate the user's global Python. If no resolved Python imports Pillow, stop and report the missing dependency.

Use one lightweight worker per visual job. Workers return only `selected_source=...` and `qa_note=...`; they must not attach previews or base64. The parent copies the chosen output into `decoded/`, then removes the generated-images original when safe. Do not open every generated strip in the parent; inspect the final contact sheet and targeted repair previews.

The built-in image path embeds generated PNG bytes in its worker rollout. Keep each visual worker to one job and bound concurrency to three. For storage-sensitive full runs, ask whether to use an `$imagegen`-approved CLI fallback when available; it requires local credentials and explicit confirmation.

## Visual contract

Preserve the same face, silhouette, proportions, markings, material, palette, lighting language, and prop design across all rows. Non-pixel styles are valid when the pet remains readable at final size.

Every generated row must use:

- the canonical identity reference
- the matching layout guide as construction-only input
- a flat removable chroma background with no guide marks, labels, borders, text, scenery, shadows, or detached effects
- exact required frame count, separated poses, safe padding, stable scale, and stable baseline

Reject cropped bodies, overlapping slots, accidental transparent interior holes, key-color panels, disconnected noise, cast/contact shadows, glow, floor patches, speed lines, dust, wave marks, motion trails, floating punctuation, loose stars/smoke/tears, or chroma-adjacent subject colors.

Allowed state effects must be small, opaque, hard-edged, physically attached to the pet, and useful to the state meaning.

## State semantics

- `idle`: calm breathing/blink/ear micro-motion. Low-energy pets hold the same restful pose through most frames; do not scan or turn continuously.
- `running-right` / `running-left`: directional travel with alternating cadence and correct facing. Mirror only when identity and props remain valid.
- `waving`: show the gesture through the limb; no wave marks.
- `jumping`: show vertical movement through body position; no shadows, pads, dust, or landing marks.
- `failed`: show a readable sad/deflated/error reaction; only attached state-relevant effects.
- `waiting`: an expectant asking pose for approval, help, or input; distinct from idle and review.
- `running`: active work/processing, not literal foot-running. For a laptop or other prop, require visible anatomical contact plus coherent perspective, scale, lighting, and front/back occlusion. Keep the face readable and reject large pasted-on props.
- `review`: focused inspection through eyes, head, lean, or paws; do not add documents, magnifiers, code, UI, symbols, or other new props without an identity reference.
- rows 9-10: one continuous clockwise look family using pet-specific eye, head, body, appendage, and prop mechanics.

When a work bubble shows rows 1-2 instead of row 7, inspect renderer state priority before blaming the asset. If the manifest exposes no timing or priority control, make movement rows low-noise and semantically tolerable rather than relying on row 7 alone.

## Visible plan and convergence

Keep this user-visible checklist, starting at the first relevant step for repairs:

1. Getting `<Pet>` ready.
2. Imagining `<Pet>`'s main look.
3. Picturing `<Pet>`'s poses.
4. Hatching `<Pet>`.

Only mark a step complete when its real artifact or decision exists.

For each failure:

1. Classify it as semantics, identity, geometry, extraction, chroma, continuity, or final visual QA.
2. Name the evidence and root condition.
3. Prefer deterministic correction for deterministic failures.
4. Regenerate only when the source visual is wrong, and replace the smallest failing unit.
5. Confirm the repair reduces failures without breaking a prior pass.

If the same root failure recurs twice, change strategy rather than varying the same prompt. Never weaken a gate because of elapsed time.

## Core workflow

For a full pet:

1. Prepare the run and job manifest.
2. Generate base, idle, and running-right first; approve identity and gait.
3. Mirror or generate running-left, then generate the remaining standard rows.
4. Incrementally extract and inspect every standard row.
5. Build and visually review the 8x9 intermediate plus row GIFs.
6. Write look mechanics, approve four cardinals, generate/register row 9, then generate row 10.
7. Assemble v2, run one final edge cleanup, validate it, and create the authoritative direction/contact sheets.
8. Run labeled, blind, continuity, structural, and independent visual QA on those exact final pixels; only then package, install, and validate the installed files.

The required final assembly order is explicit. Assemble before cleanup, and clean the completed 8x11 atlas exactly once:

```bash
"$PYTHON" "$SKILL_DIR/scripts/assemble_extended_atlas.py" \
  --base-atlas "$RUN_DIR/final/spritesheet.webp" \
  --registered-row-9 "$RUN_DIR/qa/look-row-9-registered.png" \
  --row-9-registration "$RUN_DIR/qa/look-row-9-registration.json" \
  --look-row-10 "$RUN_DIR/decoded/look-row-10.png" \
  --neutral-cell "$RUN_DIR/frames/idle/00.png" \
  --chroma-key "$CHROMA_KEY" \
  --chroma-threshold 96 \
  --output "$RUN_DIR/final/spritesheet-extended.png" \
  --webp-output "$RUN_DIR/final/spritesheet-extended.webp" \
  --manifest-output "$RUN_DIR/final/spritesheet-extended.json"

"$PYTHON" "$SKILL_DIR/scripts/despill_chroma_edges.py" \
  "$RUN_DIR/final/spritesheet-extended.png" \
  --output "$RUN_DIR/final/spritesheet-extended.png" \
  --webp-output "$RUN_DIR/final/spritesheet-extended.webp" \
  --chroma-key "$CHROMA_KEY" \
  --json-out "$RUN_DIR/qa/chroma-despill-extended.json"
```

Treat the successful cleanup report and `validate_atlas.py --require-v2` as authoritative for hidden chroma contamination and structural transparency. They do not excuse a visible key panel, colored rim/halo on an app-like background at final pet size, structural defect, or transparency failure.

## Look-direction hard gates

- Generate and approve `000 up`, `090 screen-right`, `180 down`, and `270 screen-left` before the look rows.
- Define directions in viewer/screen coordinates.
- Generate each eight-frame look row as one coherent family; never patch a final cell.
- Use one shared scale, baseline, and grounded anchor; preserve adjacent continuity across row boundaries.
- Fail wrong or ambiguous cardinals, labeled wrong-quadrant poses, visible reversals, identity drift, clipping, anatomy/eye damage, whole-sprite rotation, scale pops, and broken prop attachment.
- Treat blind uncertainty on intermediate directions as a warning only when labeled normal-size loop review confirms the intended quadrant and continuity.
- Require explicit semantics for all 16 directions, three isolated blind verdicts, continuity review, and independent final visual QA.

## Existing-pet repairs

Back up the installed atlas, inspect the actual visible row, then replace only the complete failing row. For a stable strip that requires `stable-slots`, always pass the actual `--chroma-key`, especially when the isolated repair directory has no `pet_request.json`; otherwise extraction falls back to green and can preserve a non-green key panel.

Because cleanup is not idempotent, clean the repaired candidate once, then restore only that cleaned row onto the untouched original atlas. Prove all other rows are pixel-identical, validate the candidate, inspect a full contact sheet and row GIF, run independent visual QA, install, and validate the installed file again. Follow `references/repair-workflow.md` exactly.

## Delegation

Use lightweight workers unless the user prohibits delegation:

- one base worker
- one worker per generated row
- one four-cardinal worker
- three isolated blind direction workers
- one independent final visual QA worker

The parent owns job state, decoded copies, deterministic processing, repair decisions, packaging, cleanup, and installed-file verification. Use the exact bounded prompts in `references/worker-prompts.md`.

## Acceptance

Do not install or say complete until all applicable gates pass:

- exact v2 geometry and manifest contract
- exact frame counts; used cells non-empty and unused cells transparent
- no transparent RGB residue, visible key panels, clipping, seams, interior holes, or detached effects
- no visible chroma-colored rim/halo at final size; explicit identity anchors and user-required visible details are present and recognizable
- canonical identity and style across all 11 rows
- state meaning, cadence, scale, and baseline readable at `192x208`
- standard frame review has no errors
- standard and extended contact sheets plus motion previews inspected
- correct four cardinals, coherent 16-direction loop, explicit semantics, blind validation, and continuity review
- successful single final cleanup report and v2 atlas validation
- independent final visual QA pass
- a run-local package passes `verify_pet_package.py`, installation occurs only through `install_pet.py`, and the installed package passes `verify_pet_package.py --require-checksum`
- installed spritesheet hash/readback matches the approved candidate, and any replaced package has a timestamped backup outside the live pet directory

Use `references/qa-rubric.md` as the final reviewer checklist. If any required gate is missing or failed, report the pet as unfinished or unverified.
