# Prompt Contract

Use this reference before preparing or repairing visual jobs. Keep generated prompts concise and state-specific; deterministic geometry, cleanup, and QA stay in scripts and reviewer checklists.

## 1. Assign every input one role

- canonical base: visual identity authority;
- original photos or art: evidence for visible markings, proportions, material, asymmetry, and stable accessories, never layout or background;
- layout guide: slot count, spacing, centering, and padding only, never visible content;
- accepted row/contact sheet: scale, baseline, prop construction, and continuity reference;
- failed row: edit target for a diagnosed repair, never a new identity source.

Attach only inputs needed for the job. When several originals are attached, keep their manifest order and role labels so the generator does not average unrelated framing or temporary objects into the pet.

Use `--reference` only for pet identity evidence that should ground every row. Use `--state-reference STATE=/absolute/path::ROLE` for an approved prop, mark, pose, or construction reference that belongs to one prompt family. The generated manifest attaches that input only to the named family.

## 2. Separate locks from the one allowed change

Every row prompt has four layers:

1. `LOCK`: canonical identity, explicit identity anchors, style, camera, scale, baseline, handedness, asymmetry, and accepted props;
2. `CHANGE ONLY`: one state action or one diagnosed repair condition;
3. `LAYOUT`: exact sequential frame count and invisible slot geometry;
4. `REJECT`: state-specific semantic failures plus user avoidances.

Do not ask for a general improvement. A row is one loopable state, not a collection of poster poses. The last frame must hand off cleanly to the first, and the action must remain readable at final `192x208` size.

## 3. Lock only evidence-backed identity

Write stable visible traits into `qa/identity-brief.md`, then pass the compact lock through repeated `--identity-anchor` flags. Preserve body side explicitly for asymmetric markings, ears, tail tips, collars, tags, and props. Record hidden or conflicting traits as uncertainty instead of inventing them.

Use `--required-visible-detail` only for a permanent detail the user explicitly requires. Use `--state-required-detail STATE=DETAIL` for a laptop, tool, mark, or other requirement that belongs to one state so it does not leak into base or unrelated rows. A brand mark is allowed only when the user requested it and supplied or approved a reference; require recognizability at final size and reject all other marks. Pass explicit negative preferences through repeated `--avoid` flags rather than hoping a generic style sentence will cover them.

## 4. Repair from evidence, not prompt drift

Transport retries use `retry_prompt_file` and keep the same intent. Visual repairs use `repair_prompt_file` only after replacing its `DIAGNOSED FAILURE` placeholder with one concrete failure from frame review or visual QA.

Use this edit instruction:

```text
Change only <diagnosed failure>. Keep every accepted identity, mark, material,
camera, scale, baseline, frame order, loop beat, and non-target frame unchanged.
```

Regenerate the smallest packaging-eligible unit: one complete standard row or one complete coherent look row. Never patch one final look cell. If the same root failure recurs twice, change the visual or deterministic strategy instead of lengthening the prompt.

## 5. Review in acceptance order

Reject before discussing polish when an earlier gate fails:

1. state meaning at tiny size;
2. loop closure and cadence;
3. identity and asymmetric anchors;
4. apparent scale and baseline;
5. anatomy and physical prop contact;
6. required visible details and forbidden marks;
7. slicing, chroma, halo, and packing safety.

Passing deterministic validation never waives a visible semantic, identity, required-detail, or rendered-edge defect.
