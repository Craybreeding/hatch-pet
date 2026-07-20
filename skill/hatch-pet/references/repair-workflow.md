# Existing Pet Repair Workflow

Use this reference when a packaged pet needs one standard row or one coherent look row repaired. Read `prompt-contract.md`, `qa-rubric.md`, `worker-prompts.md`, and, for rows 9-10, `look-direction-workflow.md`.

## Scope and backup

- Inspect the installed atlas, manifest, actual renderer behavior, and row preview before editing.
- Copy the accepted installed manifest, spritesheet, and checksum into the run backup area before replacement; never edit the live package in place.
- Repair the smallest packaging-eligible unit: one complete standard row or one complete coherent eight-frame look row.
- Preserve every unaffected cell exactly. Never rebuild the whole pet for a one-row defect.
- Classify the failure before generation. Use the prepared `repair_prompt_file`, replace its `DIAGNOSED FAILURE` placeholder with one evidence-backed condition, and attach the current failed row as the edit target. Change only that condition and preserve every passing identity, mark, material, camera, scale, baseline, frame order, loop beat, and non-target frame. A generic “improve/polish/fix this” prompt is not valid.

## Generate and inspect the replacement

Use one `$imagegen` row worker with the current row as edit target, canonical identity reference, and row layout guide. Require the original frame count and state semantics.

Extract and inspect the replacement immediately. Prefer component extraction. If the source strip is visibly stable and only component extraction fails, use `stable-slots` with the actual chroma key:

```bash
"$PYTHON" "$SKILL_DIR/scripts/extract_strip_frames.py" \
  --decoded-dir "$RUN_DIR/decoded" \
  --output-dir "$RUN_DIR/frames" \
  --states "$STATE" \
  --method stable-slots \
  --chroma-key "$CHROMA_KEY"

"$PYTHON" "$SKILL_DIR/scripts/inspect_frames.py" \
  --frames-root "$RUN_DIR/frames" \
  --json-out "$RUN_DIR/qa/review.json" \
  --states "$STATE" \
  --require-components \
  --allow-stable-slots
```

Do not omit `--chroma-key` in an isolated repair directory. Without `pet_request.json`, the extractor falls back to green; a magenta or other key background can survive as a full panel, and despill will not remove it.

## Replace one standard row

Write the generated row into a pre-despill candidate:

```bash
"$PYTHON" "$SKILL_DIR/scripts/replace_atlas_row.py" \
  --source-atlas "$RUN_DIR/backup/spritesheet.webp" \
  --frames-root "$RUN_DIR/frames" \
  --state "$STATE" \
  --output "$RUN_DIR/final/spritesheet.pre-despill.png"
```

Run one cleanup pass on the complete candidate, but do not accept its changes outside the repaired row:

```bash
"$PYTHON" "$SKILL_DIR/scripts/despill_chroma_edges.py" \
  "$RUN_DIR/final/spritesheet.pre-despill.png" \
  --output "$RUN_DIR/final/spritesheet.cleaned-temp.png" \
  --chroma-key "$CHROMA_KEY" \
  --json-out "$RUN_DIR/qa/chroma-despill-row.json"
```

Restore only the cleaned replacement row onto the original accepted source:

```bash
"$PYTHON" "$SKILL_DIR/scripts/replace_atlas_row.py" \
  --source-atlas "$RUN_DIR/backup/spritesheet.webp" \
  --replacement-atlas "$RUN_DIR/final/spritesheet.cleaned-temp.png" \
  --state "$STATE" \
  --output "$RUN_DIR/final/spritesheet.png" \
  --webp-output "$RUN_DIR/final/spritesheet.webp"
```

Do not despill the restored final atlas again; despill is not idempotent.

## Repair rows 9-10

Treat the containing eight-frame row as the minimum unit. Regenerate the coherent source row from approved cardinals, re-register it, repeat direction semantics, blind QA, continuity, final assembly, validation, and independent visual QA. Never paste an individual generated direction cell into the final atlas.

## Verification and installation

Before installation:

1. validate the candidate with `validate_atlas.py --require-v2`
2. create and inspect a full contact sheet plus repaired-row GIF at actual pet size
3. run independent visual QA
4. compare old and candidate atlases and prove only the intended row changed
5. create a run-local package containing the repaired `spritesheet.webp` and approved `pet.json`
6. run `verify_pet_package.py` on that package
7. install only through `install_pet.py`; never copy into the live pet directory
8. run `verify_pet_package.py --require-checksum` on `${CODEX_HOME:-$HOME/.codex}/pets/<pet-id>` and confirm its hash matches the candidate

The installer stages and verifies the replacement on the destination filesystem, rejects symlinked targets, writes `SHA256SUMS`, moves the existing package to a timestamped backup, uses same-filesystem directory renames for the move-out/move-in sequence, and rolls back on failure. Keep both the run backup and installer backup paths in the handoff. If the app still shows the old frame, report the renderer/cache reload requirement instead of claiming live UI verification.
