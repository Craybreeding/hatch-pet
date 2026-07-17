# Photo input contract

Use this reference when the pet is grounded in real animal photos.

## Recommended photo set

Prefer 3–5 photos of the same animal:

1. face or front three-quarter view with readable eyes, nose, muzzle or beak;
2. full body with natural proportions;
3. left or right side showing silhouette and tail;
4. opposite side or rear three-quarter view when markings are asymmetric;
5. optional close-up of a signature feature or stable accessory.

Do not reject a run because fewer photos exist. One clear photo can establish a usable identity, but note hidden-side uncertainty.

## Identity brief

Before base generation, write a short internal identity brief covering only visible, stable traits:

- species and body type;
- head, muzzle or beak shape;
- eye color, shape, spacing, and eyelids;
- nose and mouth construction;
- coat, feather, scale, or skin palette;
- asymmetric markings and which screen/body side they belong to;
- ears, crest, horns, whiskers, paws, wings, fins, and tail;
- stable collar, tag, harness, or accessory;
- features that must remain readable inside a `192x208` cell.

Save the full brief as `qa/identity-brief.md`. Condense its locked traits and the approved personality-to-motion mapping into the `--pet-notes` value passed to `prepare_pet_run.py`; every row prompt will inherit that value and the original reference images.

Do not infer breed, age, sex, health, temperament, or ownership facts from appearance unless the user states them. Do not merge traits from multiple animals.

## Personality to motion

Translate user-provided personality into animation behavior:

- sleepy, lazy, calm: long holds, rare blink or ear twitch, subtle look rows;
- clingy, friendly: slightly quicker greeting and expectant waiting, still no detached effects;
- shy, cautious: smaller gestures and guarded posture, without making every state look failed;
- energetic, playful: broader but controlled movement and clearer jump/greeting, without crossing slots;
- proud, aloof: restrained greeting, steady review gaze, low motion density;
- mischievous, curious: readable head/eye participation and tail or ear follow-through, without constant scanning.

When no personality is supplied, choose a neutral companion baseline: calm idle, readable greeting, distinct waiting/work/review, and medium-low look amplitude.

## Props

Keep the base identity prop-free unless a stable accessory appears in every reference. A work-state laptop, book, tool, or toy is state-specific and must be generated as part of the complete pose family. Require physical contact, correct occlusion, coherent perspective, believable scale, and matching lighting.

## Privacy

- Keep source photos inside the local run folder.
- Do not embed source paths or metadata in `pet.json`.
- Do not include original photos in the installed package, public repo, QA contact sheets, or notifications.
- Use generated pet art, previews, and validation artifacts for handoff.

## Output handoff

Show the final extended contact sheet, the app-timing idle preview, the work/waiting/review previews, and the labeled look-direction sheet. State which visual traits were locked and which hidden traits remained uncertain.
