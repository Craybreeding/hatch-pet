# Genericity evidence protocol

Mika proves that the complete pipeline can work; she does not by herself prove that Hatch Pet generalizes. Before the Build Week deadline, run at least one non-Mika animal through the full workflow and record the evidence below. Two contrasting animals are preferred.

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
