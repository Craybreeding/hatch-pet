# Hatch Pet

Turn a few pet photos into a complete, installable Codex companion.

[![Project license: MIT](https://img.shields.io/badge/project-MIT-yellow.svg)](LICENSE)
[![Upstream license: Apache-2.0](https://img.shields.io/badge/upstream-Apache--2.0-blue.svg)](skill/hatch-pet/LICENSE.txt)

Hatch Pet is a reusable Codex skill. A user supplies 3–5 photos of one animal and, optionally, a short personality note. The skill locks the pet's identity, generates the complete Codex v2 animation contract, repairs failed states, validates the atlas, and installs the finished pet locally.

This project extends [OpenAI's curated `hatch-pet` skill](https://github.com/openai/skills/tree/main/skills/.curated/hatch-pet), which provided the original 8x9 atlas workflow. The Build Week work adds the real-pet photo identity contract, personality-to-motion guidance, Codex v2 8x11 packaging, sixteen look directions, targeted repair workflows, stricter visual QA, package verification, safe installation, and an end-to-end reference pet.

Mika, a quiet calico cat, is the primary reference implementation—not the product itself. Snow, a white cat built from a separate three-photo identity set, is the second complete repeatability sample.

## The user experience

Example request:

```text
Use $hatch-pet to turn these four photos of Baozi into my Codex pet.
He is sleepy, clingy, and only gets energetic when I start working.
```

Hatch Pet then:

1. reads the photos as an identity set rather than independent style prompts;
2. records species, face, coat, eyes, body proportions, tail, and signature markings;
3. maps the personality to motion amplitude and cadence;
4. creates nine semantic animation rows and sixteen look directions;
5. runs structural, visual, continuity, cardinal-direction, transparency, and persona QA;
6. regenerates only the failed row when a gate fails;
7. packages and installs a Codex v2 pet.

The generation layer uses a tested prompt contract: every reference has one role, identity/asymmetry is locked separately from the one allowed state change, rows must loop at tiny UI size, and repairs change only an evidence-backed failure. See [`docs/PROMPT_BENCHMARK.md`](docs/PROMPT_BENCHMARK.md) for the official and community implementations reviewed.

## Install the skill

The easiest route is to ask Codex:

```text
Use $skill-installer to install the skill from
https://github.com/Craybreeding/hatch-pet/tree/main/skill/hatch-pet
```

The skill becomes available on the next turn. To install it manually instead:

```bash
git clone https://github.com/Craybreeding/hatch-pet.git
cd hatch-pet

SKILLS_HOME="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$SKILLS_HOME/hatch-pet"
cp -R skill/hatch-pet/. "$SKILLS_HOME/hatch-pet/"
```

Restart or refresh Codex skills, upload 3–5 photos of one pet, then invoke `$hatch-pet`.

The skill uses Codex's installed `$imagegen` skill for visual generation and bundled deterministic Python scripts for atlas work and QA.

## Requirements and expectations

- Codex Desktop on macOS; Windows has not yet been verified;
- the built-in `$imagegen` and `$skill-installer` skills;
- Python with Pillow for atlas scripts; Codex's bundled Python is supported;
- `jq` on `PATH` for the operator commands in the full workflow.

A complete new pet is a multi-stage generation job: the initial plan contains thirteen visual jobs, followed by deterministic assembly and visual review. Runtime and image-generation usage vary with repairs, so it is not an instant or quota-free operation. The bundled Mika package lets you test verification and installation without generating a new animal first.

## Inputs

- one animal, preferably shown in 3–5 clear photos;
- at least one readable face/front view;
- at least one full-body or side view;
- views that reveal unique markings, ears, tail, paws, or accessories;
- optional name, personality, energy level, style, and work-state prop.
- optional explicit identity anchors, permanent or state-scoped final-size details, and avoidances (for example “keep the left ear patch,” “show the approved laptop mark only while working,” or “no colored halo”).

The skill can proceed from one good photo, but it reports the resulting identity-confidence limitation. It never mixes multiple animals silently.

## Outputs

- `pet.json` with `spriteVersionNumber: 2`;
- `spritesheet.webp`, exactly `1536×2288`;
- nine standard state previews;
- a labeled sixteen-direction QA sheet;
- deterministic validation and visual-review artifacts;
- an installed package under `${CODEX_HOME:-$HOME/.codex}/pets/<pet-id>/`.

## Reference implementation

[`examples/mika`](examples/mika) contains the finished Mika package and selected QA evidence. Original pet photographs are deliberately excluded.

| Quiet idle | Focused work |
| --- | --- |
| ![Mika's low-motion idle](examples/mika/assets/idle-app-timing.gif) | ![Mika working at a small laptop](examples/mika/assets/working.gif) |

![Mika state atlas](examples/mika/assets/contact-sheet.png)

## Second individual-pet sample

[`examples/snow`](examples/snow) contains a separately generated and independently reviewed Snow package. The run caught and repaired a reversed look quadrant, split running tails, scale popping, and chroma-fringed provisional previews before packaging. Original photos remain private; only the derived pet and QA evidence are distributed.

| Final left-running loop | Stable jump loop |
| --- | --- |
| ![Snow running left](examples/snow/assets/running-left.gif) | ![Snow jumping](examples/snow/assets/jumping.gif) |

![Snow state atlas](examples/snow/assets/contact-sheet.png)

Mika plus Snow demonstrate repeatability across two individual cats. They do not yet establish cross-species or cross-body-plan generalization.

## How Codex was used

The Build Week extensions were built and exercised in Codex with GPT-5.6 Sol. Starting from the disclosed upstream workflow, Codex helped turn real photo and behavior observations into an explicit identity/animation contract, prepare bounded visual jobs, assemble and repair v2 atlas rows, measure continuity and cadence, build safer installation tooling, and run deterministic plus independent visual QA. The human owner made the recognition, personality, privacy, motion-density, and final acceptance decisions.

## Verify

Load the bundled workspace dependencies and set `PYTHON` to the returned Python path. The bundled runtime has Pillow for the product scripts but may not include pytest, so create an isolated test environment from the checked-in requirements:

```bash
TEST_ENV="$(mktemp -d)/hatch-pet-venv"
"$PYTHON" -m venv "$TEST_ENV"
"$TEST_ENV/bin/python" -m pip install -r requirements-dev.txt
"$TEST_ENV/bin/python" -m pytest skill/hatch-pet/tests -q
"$PYTHON" skill/hatch-pet/scripts/verify_pet_package.py examples/mika --require-checksum
"$PYTHON" skill/hatch-pet/scripts/validate_atlas.py \
  examples/mika/spritesheet.webp \
  --json-out /tmp/hatch-pet-mika-validation.json \
  --chroma-key '#00FF00' \
  --require-v2
```

To test installation without touching a real Codex home:

```bash
"$PYTHON" skill/hatch-pet/scripts/install_pet.py \
  examples/mika \
  --codex-home "$(mktemp -d)"
```

## Upstream and licensing

Portions of `skill/hatch-pet` are derived from OpenAI's curated `hatch-pet` skill and remain subject to the Apache License 2.0 in [`skill/hatch-pet/LICENSE.txt`](skill/hatch-pet/LICENSE.txt). See [`NOTICE`](NOTICE) for provenance and the modified-file disclosure. Project-specific additions and the bundled example are released under the repository's [MIT License](LICENSE), except where otherwise noted.

## Privacy and scope

- Source photographs stay in the local run and are excluded from the final pet package.
- Generated pets contain no telemetry, credentials, or network calls.
- Codex Desktop on macOS is the currently verified runtime; Windows is not yet claimed.
- Project-specific code and bundled example assets are released under the [MIT License](LICENSE); upstream-derived skill files remain subject to the Apache-2.0 terms described above.

Hatch Pet is an independent community project and is not affiliated with or endorsed by OpenAI.

Build Week submission notes live in [`docs/BUILD_WEEK_SUBMISSION.md`](docs/BUILD_WEEK_SUBMISSION.md).
