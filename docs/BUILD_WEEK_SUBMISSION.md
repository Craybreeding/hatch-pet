# OpenAI Build Week submission draft

Status as of 2026-07-17: the reusable skill, reference pet, installer, and QA evidence are packaged for repository review. **Do not submit the Devpost eligibility declaration until the entrant confirms a genuine supported-country residence or eligible organization.**

## Recommended entry

- **Title:** Hatch Pet — turn your animal photos into a Codex companion
- **Track:** Apps for Your Life
- **Tagline:** Upload a few photos. Hatch a recognizably yours, state-aware Codex pet.
- **Repository:** <https://github.com/Craybreeding/hatch-pet> (public, MIT licensed)
- **Entrant posture:** submit as an individual builder / team representative. Treat "startup" as background only if a form asks for company context; do not make an organization the entrant unless the owner confirms the exact legal or operating entity and authorization.
- **Codex build evidence:** preserved locally; add a shareable task link to the submission form before filing.
- **Model evidence:** the local Codex thread record identifies the core build as `gpt-5.6-sol` with `xhigh` reasoning.

## Identity and eligibility posture

Use the builder identity for this submission.

Reason: Hatch Pet is an open-source Codex skill produced as a Build Week project. The strongest evidence is the working repository, Codex build trail, installable skill, and demo. Calling the entrant a startup would add unnecessary proof burden around organization ownership, authorization, and company details without improving the judging story.

If Devpost offers several profile-style choices, use:

- **Primary identity:** builder, developer, creator, or individual entrant.
- **Team mode:** solo unless a collaborator is actually added through Devpost.
- **Organization/company field:** optional; use only if required by the form, and describe it as the project/account context rather than the legal entrant.
- **Startup programs or credits outside Build Week:** handle separately after this submission; those have different eligibility gates.

## Submission description

Hatch Pet is a reusable Codex skill that turns three to five photos of one animal, plus an optional personality note, into a complete Codex Desktop companion. It treats the photos as an identity set rather than isolated image prompts: the skill records the animal's face, markings, eyes, body proportions, tail, and other signature details, then carries that identity through nine software-state animations and sixteen renderer-selected gaze directions.

The result is not just a generated character sheet. Hatch Pet maps personality to cadence and motion, assembles the exact Codex v2 atlas, validates geometry and transparency, checks continuity and cardinal directions, asks isolated reviewers to catch visual reversals, and regenerates only failed rows. A local installer verifies the package, preserves a timestamped backup of any existing version, and installs the pet under the user's Codex home.

Mika, a quiet calico cat, is the included reference implementation and regression example—not the product. Her build exposed the general problems this skill now handles: drifting markings, an overactive idle loop, a reversed left gaze, cross-cell tail fragments, and a laptop that initially looked pasted onto the work animation even though structural checks passed.

Source photographs remain local to the run and are not included in the final pet package. Hatch Pet contains no telemetry, credentials, or network service.

## Why it fits the judging criteria

- **Technological implementation:** a complete Codex skill, deterministic atlas pipeline, package verifier, non-destructive installer, automated tests, visual-review protocol, and a working v2 reference package.
- **Design:** a photo-to-identity contract plus personality-to-motion mapping, so generated pets remain recognizable and behave differently without breaking Codex state semantics.
- **Potential impact:** any Codex user can turn an animal they care about into a quiet, glanceable companion without hand-tuning every animation row.
- **Quality of idea:** combines personal identity, software-state legibility, and a repairable visual QA workflow rather than stopping at one attractive generated sprite.

## Submission-period record

The core workflow and Mika reference were created after the submission period opened on 2026-07-13:

- **2026-07-15:** created the initial generic Hatch Pet workflow while producing Mika: identity lock, nine semantic rows, sixteen directions, v2 atlas validation, blind direction QA, and local install.
- **2026-07-16:** measured real Codex idle timing and repaired the generic cadence guidance after Mika's first loop was too active.
- **2026-07-17:** repaired the work-state prop-contact contract, formalized the three-to-five-photo intake, added reusable verification and installation tools, and packaged Mika as a replaceable example.

The submission should describe only this post-2026-07-13 work.

## Judge test path

1. Copy `skill/hatch-pet` into the local Codex skills directory.
2. Upload three to five photos of one animal.
3. Ask: `Use $hatch-pet to turn these photos into my Codex pet.`
4. Optionally add a personality note, preferred art direction, or work-state prop.
5. Review the identity brief before generation.
6. Inspect the state previews, direction sheet, and validation artifacts.
7. Run `install_pet.py` on the finished package.
8. In Codex Desktop, use Settings → Personalization → Pets → Refresh → Select → Wake Pet.

Judges can test the packaging path without generating a new animal by using `examples/mika`.

## Remaining submission gates

- [x] Reusable photo-to-pet skill
- [x] Working installable reference project
- [x] Core workflow built with Codex and GPT-5.6 during the submission period
- [x] English description
- [x] Installation and testing path
- [x] Local primary Codex build record retained
- [x] QA evidence and sample media
- [ ] Entrant eligibility confirmed truthfully
- [x] Repository visibility, license, and judge access confirmed
- [ ] Shareable Codex task link confirmed for judges
- [ ] Real Codex Desktop screen recording captured after Refresh → Select → Wake Pet
- [ ] Public YouTube demo with English audio uploaded
- [ ] Devpost form reviewed and submitted

Official submission deadline: 2026-07-21 17:00 PT (2026-07-22 08:00 Asia/Shanghai). The optional credit request closes 2026-07-17 12:00 PT (2026-07-18 03:00 Asia/Shanghai), while supplies last and subject to approval.

Official references: <https://openai.devpost.com/>, <https://openai.devpost.com/rules>, <https://openai.devpost.com/details/faqs>, <https://developers.openai.com/api/docs/supported-countries>.
