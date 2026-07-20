# Full V2 Pet Workflow

Use this reference for a new pet or an upgrade that must build the complete 8x11 v2 atlas. Read `prompt-contract.md`, `look-direction-workflow.md`, `worker-prompts.md`, and `qa-rubric.md` with it.

## Contents

- Prepare the run
- Execute the visual job graph
- Validate standard rows
- Assemble and package v2
- Retained artifacts and cleanup

## Prepare the run

Load workspace dependencies first and use the returned Python executable for every bundled script.

```bash
SKILL_DIR=/absolute/path/to/hatch-pet
RUN_DIR=/absolute/path/to/run

"$PYTHON" "$SKILL_DIR/scripts/prepare_pet_run.py" \
  --pet-name "<Name>" \
  --description "<one sentence>" \
  --reference /absolute/path/to/reference.png \
  --state-reference "running=/absolute/path/to/approved-prop.png::approved work prop shape and mark" \
  --output-dir "$RUN_DIR" \
  --pet-notes "<stable identity notes>" \
  --identity-anchor "<visible asymmetric or signature trait and body side>" \
  --required-visible-detail "<permanent explicit user requirement, when applicable>" \
  --state-required-detail "running=<work-state-only requirement, when applicable>" \
  --avoid "<explicit visual rejection, when applicable>" \
  --style-preset auto \
  --style-notes "<optional notes>"
```

Omit optional flags that do not apply. For a bare brand request, complete `brand-discovery.md` first and pass its compact handoff fields through `--brand-discovery-file`, `--brand-name`, repeated `--brand-source`, `--brand-brief`, and `--pet-notes`.

Use `--force` only for an intentional rerun after inspecting the existing run folder and deciding which prior artifacts may be replaced. Omit it for a fresh run.

Use repeated identity/detail/avoid/reference flags as needed. Only put evidence-backed stable traits in identity anchors. Use `--required-visible-detail` only for a permanent feature and `--state-required-detail STATE=DETAIL` for a prop or mark that belongs to one state. Pair the latter with `--state-reference STATE=/absolute/path::ROLE` when visual grounding is needed. For a brand mark, the user must explicitly require it and supply or approve its reference.

Inspect the job graph directly:

```bash
jq '.jobs[] | {id,kind,status,depends_on,prompt_file,retry_prompt_file,repair_prompt_file,input_images,output_path,derivation_policy}' "$RUN_DIR/imagegen-jobs.json"
```

## Execute the visual job graph

Use one lightweight `$imagegen` worker per ready visual job. Keep no more than three generation workers active.

1. Generate `base`; copy the selected result to its decoded output and to `references/canonical-base.png`.
2. Generate `idle` and `running-right`.
3. Mirror `running-left` only after visually confirming that mirroring preserves identity, markings, lighting, handed props, and timing. Otherwise generate it normally.
4. Generate the remaining standard rows independently.
5. After standard-row QA, generate and approve `look-cardinals`.
6. Generate row 9, register and QA it immediately, then generate row 10 using the approved cardinals plus completed row 9.

Every row job must attach all `input_images` listed in the manifest, including the canonical base and the matching layout guide. Only `base` may be prompt-only. If `$imagegen` returns a transport-level Bad Request, retry that same row once with `retry_prompt_file`; do not switch generation paths.

`retry_prompt_file` is only for a transport retry. When visual or deterministic QA finds a source-image defect, use `repair_prompt_file`: replace its `DIAGNOSED FAILURE` placeholder with one concrete evidence-backed failure, attach the failed row as the edit target, and change only that condition. Preserve every passing property. If the same root failure recurs twice, change strategy instead of adding more generic negative wording.

After selection, copy the exact output before marking the job complete:

```bash
JOB_ID=<job-id>
SOURCE=/absolute/path/to/generated-output.png
OUTPUT_REL=$(jq -r --arg id "$JOB_ID" '.jobs[] | select(.id == $id) | .output_path' "$RUN_DIR/imagegen-jobs.json")
mkdir -p "$(dirname "$RUN_DIR/$OUTPUT_REL")"
cp "$SOURCE" "$RUN_DIR/$OUTPUT_REL"
```

For `base`:

```bash
mkdir -p "$RUN_DIR/references"
cp "$RUN_DIR/$OUTPUT_REL" "$RUN_DIR/references/canonical-base.png"
```

Record completion only after the copy and incremental QA pass:

```bash
UPDATED_AT=$(date -u +%Y-%m-%dT%H:%M:%SZ)
TMP_MANIFEST=$(mktemp)
jq --arg id "$JOB_ID" --arg source "$SOURCE" --arg at "$UPDATED_AT" \
  '(.jobs[] | select(.id == $id)) += {status:"complete",source_path:$source,completed_at:$at}' \
  "$RUN_DIR/imagegen-jobs.json" > "$TMP_MANIFEST"
mv "$TMP_MANIFEST" "$RUN_DIR/imagegen-jobs.json"
```

After the decoded copy exists, remove the selected original only when it is under the generated-images root.

## Validate standard rows

Immediately extract and inspect each generated standard row:

```bash
ROW_QA_DIR="$RUN_DIR/qa/rows/$JOB_ID"
CHROMA_KEY=$(jq -r '.chroma_key.hex' "$RUN_DIR/pet_request.json")

"$PYTHON" "$SKILL_DIR/scripts/extract_strip_frames.py" \
  --decoded-dir "$RUN_DIR/decoded" \
  --output-dir "$ROW_QA_DIR/frames" \
  --states "$JOB_ID" \
  --method auto \
  --chroma-key "$CHROMA_KEY"

"$PYTHON" "$SKILL_DIR/scripts/inspect_frames.py" \
  --frames-root "$ROW_QA_DIR/frames" \
  --json-out "$ROW_QA_DIR/review.json" \
  --states "$JOB_ID" \
  --require-components
```

Treat errors as an immediate repair. Review warnings before accepting. If the source strip has stable scale and placement but component extraction alone fails, use stable slots deliberately:

```bash
"$PYTHON" "$SKILL_DIR/scripts/extract_strip_frames.py" \
  --decoded-dir "$RUN_DIR/decoded" \
  --output-dir "$ROW_QA_DIR/frames" \
  --states "$JOB_ID" \
  --method stable-slots \
  --chroma-key "$CHROMA_KEY"

"$PYTHON" "$SKILL_DIR/scripts/inspect_frames.py" \
  --frames-root "$ROW_QA_DIR/frames" \
  --json-out "$ROW_QA_DIR/review.json" \
  --states "$JOB_ID" \
  --require-components \
  --allow-stable-slots
```

Always pass the actual chroma key. In an isolated run without `pet_request.json`, omission falls back to green and can leave a full non-green key panel inside each frame. Despill does not remove full background panels.

After all standard rows pass, build the 8x9 intermediate and its QA media:

```bash
"$PYTHON" "$SKILL_DIR/scripts/extract_strip_frames.py" \
  --decoded-dir "$RUN_DIR/decoded" \
  --output-dir "$RUN_DIR/frames" \
  --states all \
  --method auto \
  --chroma-key "$CHROMA_KEY"

"$PYTHON" "$SKILL_DIR/scripts/inspect_frames.py" \
  --frames-root "$RUN_DIR/frames" \
  --json-out "$RUN_DIR/qa/review.json" \
  --require-components

"$PYTHON" "$SKILL_DIR/scripts/compose_atlas.py" \
  --frames-root "$RUN_DIR/frames" \
  --output "$RUN_DIR/final/spritesheet.png" \
  --webp-output "$RUN_DIR/final/spritesheet.webp"

"$PYTHON" "$SKILL_DIR/scripts/make_contact_sheet.py" \
  "$RUN_DIR/final/spritesheet.webp" \
  --output "$RUN_DIR/qa/contact-sheet.png"

"$PYTHON" "$SKILL_DIR/scripts/render_animation_previews.py" \
  --frames-root "$RUN_DIR/frames" \
  --output-dir "$RUN_DIR/qa/previews"
```

The 8x9 atlas is review-only. Never package it.

## Assemble and package v2

First complete the look-mechanics, cardinal, row-9 registration, and coherent row-10 generation stages required by the selected route in `SKILL.md`. Then run the exact final processing and QA sequence below once. It creates the only authoritative focused and blind sheets from the cleaned, validated pixels.

Read the run's chroma key and assemble the final v2 atlas with the approved registered row 9 and coherent row 10:

```bash
CHROMA_KEY=$(jq -r '.chroma_key.hex' "$RUN_DIR/pet_request.json")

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
```

Run the single deterministic edge cleanup on the completed 8x11 atlas. Never despill the intermediate atlas and never run a second cleanup pass:

```bash
"$PYTHON" "$SKILL_DIR/scripts/despill_chroma_edges.py" \
  "$RUN_DIR/final/spritesheet-extended.png" \
  --output "$RUN_DIR/final/spritesheet-extended.png" \
  --webp-output "$RUN_DIR/final/spritesheet-extended.webp" \
  --chroma-key "$CHROMA_KEY" \
  --json-out "$RUN_DIR/qa/chroma-despill-extended.json"
```

The cleanup report is authoritative for hidden contamination only when `ok: true` and the required v2 validation also passes. Do not add a blind second cleanup pass. Still render the exact cleaned pixels at final pet size on an app-like light background and a contrasting neutral background; any visible chroma-colored rim or glow is a visual failure and requires source repair or a fresh single-pass candidate. If the default assembly threshold leaves a visible rim, rebuild a fresh candidate from the approved row sources with a higher evidence-backed `--chroma-threshold`, record that threshold in the run QA, then apply one cleanup pass to that fresh candidate and rerun every downstream check. Never use a second cleanup pass to hide a failed first candidate.

```bash
"$PYTHON" "$SKILL_DIR/scripts/validate_atlas.py" \
  "$RUN_DIR/final/spritesheet-extended.webp" \
  --json-out "$RUN_DIR/final/validation-extended.json" \
  --chroma-key "$CHROMA_KEY" \
  --require-v2

"$PYTHON" "$SKILL_DIR/scripts/make_contact_sheet.py" \
  "$RUN_DIR/final/spritesheet-extended.webp" \
  --output "$RUN_DIR/qa/contact-sheet-extended.png"

rm -rf "$RUN_DIR/qa/final-preview-frames" "$RUN_DIR/qa/previews"
"$PYTHON" "$SKILL_DIR/scripts/extract_atlas_preview_frames.py" \
  "$RUN_DIR/final/spritesheet-extended.webp" \
  --output-dir "$RUN_DIR/qa/final-preview-frames"

"$PYTHON" "$SKILL_DIR/scripts/render_animation_previews.py" \
  --frames-root "$RUN_DIR/qa/final-preview-frames" \
  --output-dir "$RUN_DIR/qa/previews"

"$PYTHON" "$SKILL_DIR/scripts/make_direction_qa_sheet.py" \
  "$RUN_DIR/final/spritesheet-extended.webp" \
  --output "$RUN_DIR/qa/look-directions.png"

"$PYTHON" "$SKILL_DIR/scripts/make_direction_blind_qa_sheet.py" \
  "$RUN_DIR/final/spritesheet-extended.webp" \
  --output "$RUN_DIR/qa/direction-blind-pairs.png" \
  --answer-key "$RUN_DIR/qa/direction-blind-answer-key.json"
```

Do not regenerate the final atlas, focused sheet, blind sheet, or answer key after direction review starts. Any later pixel change invalidates every direction verdict and requires restarting this sheet-generation step plus all downstream direction QA.

## Blind, semantic, continuity, and final QA

Give three fresh isolated workers only `qa/direction-blind-pairs.png`. They classify the named axis as `screen-left`, `screen-right`, `up`, `down`, or `ambiguous` without degree labels, prompts, prior verdicts, the atlas, labeled sheet, or answer key. Combine by strict per-cell majority, then validate against the one immutable hidden key:

```bash
"$PYTHON" "$SKILL_DIR/scripts/combine_direction_blind_verdicts.py" \
  --verdicts "$RUN_DIR/qa/direction-blind-verdicts-1.json" \
  --verdicts "$RUN_DIR/qa/direction-blind-verdicts-2.json" \
  --verdicts "$RUN_DIR/qa/direction-blind-verdicts-3.json" \
  --json-out "$RUN_DIR/qa/direction-blind-verdicts.json"

"$PYTHON" "$SKILL_DIR/scripts/validate_direction_blind_verdicts.py" \
  --answer-key "$RUN_DIR/qa/direction-blind-answer-key.json" \
  --verdicts "$RUN_DIR/qa/direction-blind-verdicts.json" \
  --json-out "$RUN_DIR/qa/direction-blind-validation.json"
```

Cardinal blind mismatches or ambiguity block packaging. Intermediate mismatches remain warnings until labeled normal-size review.

Measure continuity only on the same cleaned, validated WebP that will be packaged:

```bash
"$PYTHON" "$SKILL_DIR/scripts/measure_direction_continuity.py" \
  "$RUN_DIR/final/spritesheet-extended.webp" \
  --json-out "$RUN_DIR/qa/look-continuity.json"
```

Record every expected direction in `qa/direction-semantics.json` with `verdict`, `expected`, `observed`, and `reason`, including horizontal and vertical evidence for diagonals. Packaging requires no `fail` verdicts. Apply the major/minor acceptance policy from `references/look-direction-workflow.md`; never override a major failure, and record each accepted minor override in `qa/blind-review-resolution.json`.

Run one independent final visual QA worker on the standard and extended contact sheets, preview GIFs, direction sheet, semantic verdicts, blind validation, continuity, frame review, despill report, and v2 validation. The parent may not self-approve a repaired look direction. This worker must inspect the final post-despill pixels, never a pre-cleanup atlas.

The preview GIFs used by final QA and packaging must come from `qa/final-preview-frames`, sliced from the finalized post-despill WebP. Previews rendered earlier from chroma-key row intermediates are provisional only and must not be retained as final evidence.

Packaging requires:

- `final/spritesheet-extended.webp` at 1536x2288
- `final/validation-extended.json` with `ok: true`
- `qa/chroma-despill-extended.json` with `ok: true`
- standard and extended contact sheets plus preview GIFs
- direction semantics, blind validation, continuity, and any accepted minor override
- independent final visual QA pass

Create and verify a run-local package only after all gates pass, then use the safe installer and verify the installed readback:

```bash
PET_ID=$(jq -r '.pet_id' "$RUN_DIR/pet_request.json")
DISPLAY_NAME=$(jq -r '.display_name' "$RUN_DIR/pet_request.json")
DESCRIPTION=$(jq -r '.description' "$RUN_DIR/pet_request.json")
PACKAGE_DIR="$RUN_DIR/package/$PET_ID"
mkdir -p "$PACKAGE_DIR"
cp "$RUN_DIR/final/spritesheet-extended.webp" "$PACKAGE_DIR/spritesheet.webp"
jq -n --arg id "$PET_ID" --arg displayName "$DISPLAY_NAME" --arg description "$DESCRIPTION" \
  '{id:$id,displayName:$displayName,description:$description,spriteVersionNumber:2,spritesheetPath:"spritesheet.webp"}' \
  > "$PACKAGE_DIR/pet.json"

"$PYTHON" "$SKILL_DIR/scripts/verify_pet_package.py" "$PACKAGE_DIR"
"$PYTHON" "$SKILL_DIR/scripts/install_pet.py" "$PACKAGE_DIR"

PET_DIR="${CODEX_HOME:-$HOME/.codex}/pets/$PET_ID"
"$PYTHON" "$SKILL_DIR/scripts/verify_pet_package.py" "$PET_DIR" --require-checksum
```

Never write directly into `$PET_DIR`. `install_pet.py` owns staging, checksum creation, backup, the same-filesystem move-out/move-in sequence, rollback, and destination readback.

Write the run summary after installed readback succeeds:

```bash
jq -n \
  --arg run_dir "$RUN_DIR" \
  --arg spritesheet "$RUN_DIR/final/spritesheet-extended.webp" \
  --arg validation "$RUN_DIR/final/validation-extended.json" \
  --arg chroma_despill "$RUN_DIR/qa/chroma-despill-extended.json" \
  --arg contact_sheet "$RUN_DIR/qa/contact-sheet-extended.png" \
  --arg direction_sheet "$RUN_DIR/qa/look-directions.png" \
  --arg direction_semantics "$RUN_DIR/qa/direction-semantics.json" \
  --arg blind_direction_validation "$RUN_DIR/qa/direction-blind-validation.json" \
  --arg blind_review_resolution "$RUN_DIR/qa/blind-review-resolution.json" \
  --arg continuity "$RUN_DIR/qa/look-continuity.json" \
  --arg review "$RUN_DIR/qa/review.json" \
  --arg package "$PET_DIR" \
  '{ok:true,spriteVersionNumber:2,run_dir:$run_dir,spritesheet:$spritesheet,validation:$validation,chroma_despill:$chroma_despill,contact_sheet:$contact_sheet,direction_sheet:$direction_sheet,direction_semantics:$direction_semantics,blind_direction_validation:$blind_direction_validation,blind_review_resolution:$blind_review_resolution,continuity:$continuity,review:$review,package:$package}' \
  > "$RUN_DIR/qa/run-summary.json"
```

## Retained artifacts and cleanup

Keep the request, packaged atlas, validation, despill report, standard and extended contact sheets, direction sheets and verdicts, continuity, preview GIFs, review JSON, and run summary. Remove generated-image originals after decoded copies exist. Remove prompts, layout guides, decoded strips, extracted frame intermediates, PNG intermediates, the 8x9 atlas, and the manifest after successful packaging unless the user wants debug artifacts.
