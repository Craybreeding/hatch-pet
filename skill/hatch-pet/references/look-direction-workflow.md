# Look-Direction Workflow

Use this reference for every new v2 pet and every repair affecting rows 9-10. Read `qa-rubric.md` and `worker-prompts.md` with it.

## Contents

- Mechanics plan
- Cardinal anchors
- Coherent row generation and registration
- Direction acceptance policy
- Blind, semantic, continuity, and final QA

## Mechanics plan

Write `qa/look-mechanics.md` after standard-row QA. Define:

- what stays anchored and which parts lead or follow the gaze
- how eyes, eyelids, head, ears, body, appendages, and props move physically
- the natural pose family for up, screen-right, down, and screen-left
- which body side becomes visible or occluded at each cardinal
- a consistent motion budget for every 22.5-degree step

Use the pet's construction. Physical eyeballs rotate as complete eyes; printed or screen eyes redraw only surface features; separate heads combine eye and restrained head/body follow-through; flexible bodies bend while keeping a grounded base. Do not slide pupils across fixed physical eyes, add replacement/googly eyes, warp anatomy, or rotate/skew the entire sprite to fake gaze.

For calm companions, keep gaze changes subtle enough that frequent renderer look updates do not read as constant scanning. For held or attached props, define anchor points, rigidity, lag, and changing occlusion.

## Cardinal anchors

Generate `look-cardinals` as one four-pose strip in this order:

1. `000` up
2. `090` screen-right
3. `180` down
4. `270` screen-left

Directions use viewer/screen coordinates, never character-relative coordinates. `000` is up, not neutral.

Extract and compose the approved anchors:

```bash
CHROMA_KEY=$(jq -r '.chroma_key.hex' "$RUN_DIR/pet_request.json")

"$PYTHON" "$SKILL_DIR/scripts/extract_cardinal_anchors.py" \
  --strip "$RUN_DIR/decoded/look-cardinals.png" \
  --output-dir "$RUN_DIR/decoded/look-anchors" \
  --chroma-key "$CHROMA_KEY" \
  --json-out "$RUN_DIR/qa/cardinal-anchors.json"

"$PYTHON" "$SKILL_DIR/scripts/compose_cardinal_anchor_strip.py" \
  --anchors-dir "$RUN_DIR/decoded/look-anchors" \
  --output "$RUN_DIR/decoded/look-anchors-approved.png"
```

Approve each at final pet size using concrete landmarks such as pupils, nose tip, face plane, head turn, or the pet's natural aiming feature. A wrong or ambiguous cardinal is a hard failure. Repair only the failing anchor before composing the approved strip.

## Coherent row generation and registration

The fixed order is:

```text
row 9:  000, 022.5, 045, 067.5, 090, 112.5, 135, 157.5
row 10: 180, 202.5, 225, 247.5, 270, 292.5, 315, 337.5
```

Generate row 9 as one coherent eight-pose family from the approved cardinals. Recover the eight separated groups and register them against the neutral cell with one shared scale, baseline, and lower-body anchor:

```bash
"$PYTHON" "$SKILL_DIR/scripts/assemble_extended_atlas.py" \
  --base-atlas "$RUN_DIR/final/spritesheet.webp" \
  --look-row-9 "$RUN_DIR/decoded/look-row-9.png" \
  --neutral-cell "$RUN_DIR/frames/idle/00.png" \
  --chroma-key "$CHROMA_KEY" \
  --chroma-threshold 96 \
  --registered-row-output "$RUN_DIR/qa/look-row-9-registered.png" \
  --registration-manifest-output "$RUN_DIR/qa/look-row-9-registration.json"
```

Inspect all registered row-9 cells for edge safety, direction semantics, shared scale, stable body registration, and adjacent continuity. Mark row 9 complete only after it passes.

Generate row 10 only then, using the approved cardinals plus completed row 9 and the persisted row-9 transform as its continuity contract. Do not assemble or despill the final atlas in this reference. Return to `references/full-workflow.md` for the one authoritative final assembly, single despill, v2 validation, and sheet generation sequence.

Do not patch, mirror, or independently restyle individual final look cells. A failing look direction requires resynthesizing its complete coherent eight-frame source row. Preserve the ordered loop across `157.5 -> 180` and `337.5 -> 000`.

## Direction acceptance policy

Hard failures require repair:

- any wrong or ambiguous cardinal
- a labeled intermediate pose in the wrong principal quadrant or a visible loop reversal
- a conspicuous snap, scale pop, registration jump, identity change, broken prop attachment, clipping, seam, or transparent interior hole
- whole-sprite rotation/skew or anatomy/eye deformation that breaks identity
- deterministic structural or transparency failure

Warnings may be accepted after labeled loop review:

- a subtle diagonal cue or a pose similar to its neighbor
- blind disagreement or ambiguity on an intermediate direction when labeled normal-size review confirms the intended quadrant
- continuity metric warnings without a visible snap, pop, or semantic break

After any worker-level failure, classify it as `major` or `minor`. Never override a major failure. Record an accepted minor override in `qa/blind-review-resolution.json` with the failed checks, labeled and continuity evidence, severity, reviewer, and `decision: "accept"`.

## Post-assembly QA handoff

Stop this reference after row 9 is registered and the coherent row-10 source is ready. Do not assemble, despill, generate focused/blind sheets, collect blind verdicts, measure final continuity, or run final visual QA here.

Return to `references/full-workflow.md`. That reference owns one ordered chain from the final row sources: assemble the 8x11 atlas, run exactly one despill pass, validate v2, create immutable focused/blind sheets from those cleaned pixels, then collect blind verdicts, labeled semantics, continuity, and independent final visual QA. Any later pixel change invalidates all downstream direction evidence.
