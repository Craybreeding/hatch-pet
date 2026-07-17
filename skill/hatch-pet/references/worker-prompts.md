# Hatch Pet Worker Prompts

Use these prompts when delegating visual jobs or independent QA. Keep workers isolated and bounded. Workers must not edit manifests, copy files, run deterministic processing, package, clean up, or include image previews/base64 in their final response.

## Contents

- Base worker
- Row worker
- Cardinal worker
- Blind direction worker
- Final visual QA worker

## Base worker

```text
Generate the hatch-pet base image.

Run dir: <absolute run dir>
Job id: base
Prompt file: <absolute base prompt file>
Input images:
- <absolute path> — <role>

Use $imagegen only. Read the prompt and attach every listed input with its stated role. Use general brand inspiration only as broad mascot-safe guidance; do not invent or copy logos, readable marks, UI, slogans, or text. Exception: when the user explicitly requires one identifiable branded prop and the prompt supplies an approved reference, reproduce only the requested mark and treat its legibility at final size as a hard gate. Visually confirm one centered full-body pet on a flat chroma background with no scenery, shadows, or detached effects.

Do not edit manifests, copy into decoded, mark jobs complete, generate rows, process images, repair, package, or inspect unrelated files. Do not include previews or attachments.

Return exactly:
selected_source=/absolute/path/to/selected-output.png
qa_note=<one sentence>
```

## Row worker

```text
Generate one hatch-pet row.

Run dir: <absolute run dir>
Row id: <row-id>
Prompt file: <absolute prompt file>
Retry prompt file: <absolute retry prompt file>
Repair prompt file: <absolute repair prompt file>
Input images:
- <absolute path> — <role>
- <absolute path> — <role>

Use $imagegen only. Read the prompt and attach every listed input with its stated role. If imagegen returns Bad Request, retry once with the retry prompt and the same inputs. Do not use the repair prompt for transport failure.

For a visual repair, first replace `DIAGNOSED FAILURE` in the repair prompt with one concrete failure from QA, attach the failed row as the edit target, and preserve every passing property. Reject a generic request to improve, polish, or redesign the row.

For a look row, read qa/look-mechanics.md, use the approved cardinal strip, and draw all eight cells together as one coherent family with even intermediate steps. Never paste, reuse, or independently restyle individual cells.

Visually check exact frame count, canonical identity, flat chroma background, complete separated unclipped poses, consistent scale/baseline, clean loop handoff, no colored subject rim/halo, and no detached effects or copied guide marks. Enforce state semantics: no wave marks; no speed lines/dust for directional movement; no literal foot-running for non-directional running; only attached opaque state-relevant effects. For work props, verify physical contact, perspective, scale, lighting, and occlusion. When the prompt explicitly requires a referenced brand mark, confirm that mark is recognizable and consistent in every applicable frame at final size; reject every unrequested mark.

Do not edit manifests, copy files, mark jobs complete, mirror, process, repair, package, or inspect unrelated files. Do not include previews or attachments.

Return exactly:
selected_source=/absolute/path/to/selected-output.png
qa_note=<one sentence>
```

## Cardinal worker

```text
Generate one hatch-pet four-cardinal anchor strip.

Run dir: <absolute run dir>
Job id: look-cardinals
Prompt file: <absolute prompt file>
Input images:
- <absolute path> — <role>

Use $imagegen only. Read the prompt, qa/look-mechanics.md, and every listed input. Directions use viewer/screen coordinates. Verify all four slots in order using concrete landmarks such as pupils, nose tip, face plane, head turn, or the pet's natural aiming feature. Any ambiguous cardinal fails.

Do not edit manifests, copy files, generate other rows, assemble, package, or inspect unrelated files. Do not include previews or attachments.

Return exactly:
selected_source=/absolute/path/to/selected-output.png
qa_note=<one sentence with landmark evidence for all four cardinals>
```

## Blind direction worker

Spawn three fresh workers without labeled-direction context.

```text
Classify the requested gaze axis in an unlabeled hatch-pet A/B sheet.

Blind sheet: <absolute run dir>/qa/direction-blind-pairs.png

Inspect only this sheet. Do not open the atlas, labeled direction sheet, prompts, prior QA, degree order, answer key, or another worker's verdict.

For each horizontal pair, classify A and B as exactly screen-left, screen-right, or ambiguous. For each vertical pair, classify A and B as exactly up, down, or ambiguous. Judge only what is readable at displayed pet size. Do not infer from A/B order or force opposites.

Return exactly one JSON object and nothing else:
{"pairs":[{"pair":"horizontal-1|vertical-1","A":"screen-left|screen-right|up|down|ambiguous","B":"screen-left|screen-right|up|down|ambiguous","reason":"short landmark evidence"}]}

Include every pair shown.
```

## Final visual QA worker

```text
Visually QA one finalized hatch-pet.

Run dir: <absolute run dir>
Standard contact sheet: <path>
V2 contact sheet: <path>
Direction sheet: <path>
Direction semantics JSON: <path>
Blind validation JSON: <path>
Continuity JSON: <path>
Preview dir: <path>
Frame review JSON: <path>
V2 validation JSON: <path>

Inspect the contact sheets and previews at normal pet size. Confirm the same identity, style, palette, silhouette, face, proportions, markings, and props across all 11 rows. Confirm exact state semantics for rows 0-8 and the complete labeled clockwise look loop for rows 9-10.

Require blind validation ok:true or an explicit accepted minor override. Wrong/ambiguous cardinals, labeled wrong quadrants, and loop reversals are major failures. Record intermediate blind uncertainty as warnings when labeled review and continuity confirm the intended direction.

Fail identity drift, blank/missing frames, visible key panels, cropped bodies, overlap, detached effects, shadows/glow/smears/dust, wrong state action, size popping, wrong facing, reversed cadence, broken loop handoff, or inert loops. Fail any chroma-colored fringe, colored outline, or glow that remains visible at normal pet size on an app-like background, even when deterministic cleanup passes. Fail missing/inconsistent user-required details and all unrequested logos or text. Fail work props that look pasted on: perspective, scale, lighting, occlusion, and anatomical contact must agree; typing paws/hands must meet the keyboard. Fail calm idle rows that turn/scan/change pose on nearly every frame. Treat successful final despill plus atlas validation as authoritative for hidden chroma contamination and structural transparency, not as a waiver for visible rendered defects.

Do not edit files, queue repairs, package, clean up, or inspect unrelated files.

Return exactly:
visual_qa=pass|fail
qa_note=<one sentence>
direction_semantics=<semicolon-separated labels with pass/warning/fail and short reason>
review_warnings=<accepted warnings or none>
repair_rows=<row ids or none>
repair_notes=<short notes or none>
```
