# Genericity evidence protocol

Mika proves that the complete pipeline can work; she does not by herself prove that Hatch Pet generalizes. Snow now provides a second complete individual-pet run, but both public examples are cats. This demonstrates same-body-plan repeatability, not cross-species generalization. A dog, rabbit, or bird remains the next meaningful test.

## Completed Snow repeatability run

| Field | Value |
| --- | --- |
| Pet alias | Snow |
| Species / body plan | Domestic cat / small quadruped |
| Authorized input photos | 3; retained locally and excluded from the repository |
| Initial visual plan | Base, 9 standard states, 4-cardinal anchors, and 2 coherent look rows |
| Evidence-backed repairs | running-left split tails; row-10 down/left-up semantics and edge safety; jumping/review scale normalization; final chroma extraction and preview provenance |
| Identity review | pass; uniform white coat, round dark grey-green eyes, pink nose/inner ears, compact build |
| State semantics review | pass after independent final visual QA |
| Direction review | hard cardinals pass; every horizontal blind pair passes; accepted minor vertical ambiguity at 112.5 and 135 |
| Atlas validation | pass, v2 1536x2288, no structural warnings |
| Package verification | pass, SHA-256 `924188084bf79263245ad4601fec059541bdac14e337ab1256ab4513c75247b8` |
| Install/readback | pass; installed hash matches approved candidate |
| Owner recognition | pass; a person familiar with the source photos explicitly confirmed recognizability on 2026-07-20; exact reply retained privately |
| Publication scope | generated package and selected QA assets only; no source photos or metadata |

## Recommended test set

| Case | Why it matters | Minimum useful traits |
| --- | --- | --- |
| Dog or rabbit | Different muzzle, ear, leg, and tail proportions from Mika | At least one asymmetric marking and one distinctive body-proportion cue |
| Bird | Different body plan and no quadruped assumptions | Beak shape, eye ring, wing pattern, tail silhouette, and perch/foot behavior |

Use only photos the owner has authorized for this test. Record the permission scope separately. Do not commit source photos, EXIF, names, locations, or private run directories. Publish derived contact sheets or video only when the owner separately approves those exact outputs.

## Run record

Copy this table into a private run note for each pet:

| Field | Value |
| --- | --- |
| Pet alias | |
| Species / body plan | |
| Number of authorized input photos | |
| Personality note | |
| Start and finish time | |
| Initial visual jobs | |
| Regeneration jobs | |
| Rows repaired | |
| Identity review result | |
| State semantics review result | |
| Direction review result | |
| Atlas validation result | |
| Package verification result | |
| Isolated install/readback result | |
| Owner recognition feedback | |
| Publication permission | private / derived media only / approved outputs listed separately |

## Acceptance gates

The run counts as genericity evidence only when all applicable gates pass:

- the photos are confirmed to show one animal and are handled as one identity set;
- at least three signature identity traits survive base, idle, locomotion, work, and reaction states;
- left/right asymmetric traits do not silently flip;
- the animation semantics remain legible for the animal's actual body plan;
- personality changes timing and anticipation without turning every state into the same motion;
- all sixteen gaze directions pass blind direction review;
- final atlas geometry, transparency, residue, fringe, and package checks pass;
- the installed file hash matches the approved candidate;
- a human familiar with the animal says the result is recognizable, with the exact question and answer retained privately.

## Evidence to retain

- sanitized identity brief;
- generation job manifest with input roles, not source photos;
- labeled state contact sheet;
- blind direction sheet;
- key animated strips at their configured cadence;
- validation JSON and package checksum;
- repair count and before/after failed-row evidence;
- isolated install/readback output;
- short owner-recognition note.

## Claim discipline

Until a non-Mika run passes, say: **"Hatch Pet is designed for cats, dogs, birds, rabbits, and other animals; Mika is the first complete reference."**

After one contrasting animal passes, say: **"The complete pipeline has been validated on two individual pets across two body plans."**

Do not claim broad cross-species generalization until multiple body plans have passed the same end-to-end gates.
