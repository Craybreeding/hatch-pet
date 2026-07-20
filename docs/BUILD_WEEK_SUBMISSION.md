# OpenAI Build Week submission plan

Status as of 2026-07-20: the public repository, installable Mika and Snow references, verifier, installer, QA artifacts, Devpost copy, and a local 2:19 English demo draft are available. The remaining work is entrant-controlled eligibility, account, publication, merge, and final-submit actions. **Do not submit an eligibility declaration until the entrant confirms it truthfully.**

## Recommended entry

- **Title:** Hatch Pet — your real pet, alive in Codex
- **Track:** Apps for Your Life
- **Tagline:** Upload 3–5 photos. Hatch a recognizable, state-aware Codex companion with your animal's identity and personality.
- **Repository:** <https://github.com/Craybreeding/hatch-pet>
- **Entrant posture:** individual builder or genuine team representative. Treat "startup" as background only; do not name an organization as the entrant without confirming the exact entity and authorization.
- **Primary evidence:** public repository, dated commits after 2026-07-13, two working Codex Desktop pets, deterministic validation artifacts, and the primary `/feedback` Codex Session ID.
- **Model evidence:** the primary build thread used Codex with GPT-5.6 Sol. GPT-5.6 was a build-time reasoning and implementation collaborator; Hatch Pet does not claim to call a hosted model at pet runtime.

Use the prepared copy in [`DEVPOST_SUBMISSION_COPY.md`](DEVPOST_SUBMISSION_COPY.md) and the timed recording plan in [`DEMO_SCRIPT.md`](DEMO_SCRIPT.md).

## Why this track

Hatch Pet is implemented as a Codex skill, but the product outcome is personal rather than developer infrastructure: it lets an everyday Codex user bring a real animal they care about into the interface. The emotional use case, personalization, and visible desktop experience fit **Apps for Your Life** better than Developer Tools.

## Product in one paragraph

Hatch Pet turns three to five photos of one animal, plus an optional personality note, into an installable Codex Desktop companion. It treats the photos as one identity set, locks signature features, maps temperament to motion cadence, generates nine software-state animations and sixteen gaze directions, validates the exact Codex v2 atlas, repairs only failed rows, and installs the result with checksum verification, backup, rollback, and post-install readback. Source photos remain local and are not included in the pet package.

## Honest upstream and submission-period disclosure

OpenAI published an Apache-2.0 curated `hatch-pet` skill before Build Week. This entry is an extension of that baseline, not a claim that the original 8x9 workflow was invented during the event.

The work submitted for judging is the meaningful post-2026-07-13 extension:

- multi-photo real-animal identity sets and asymmetry locks;
- personality-to-motion cadence and tiny-UI legibility guidance;
- a Codex v2 8x11 atlas with sixteen renderer-selected look directions;
- evidence-scoped prompt and repair contracts;
- deterministic geometry, transparency, continuity, direction, and package validation;
- independent visual QA and minimal-row regeneration;
- non-destructive install, checksum readback, backup, and rollback;
- working Mika and Snow reference packages plus judge-ready test instructions.

Inherited upstream files retain Apache-2.0 attribution; new project material is MIT-licensed. Merge and verify the attribution change before submission.

## Codex and GPT-5.6 contribution

Codex with GPT-5.6 Sol was used for substantive product and engineering work, not decorative copy generation. It helped turn pet photographs and behavior notes into explicit identity and animation contracts, isolate state-specific requirements, structure bounded visual jobs, build deterministic atlas and installer tooling, diagnose failed visual states, add regression tests, and run independent review loops. The human owner made the recognition, personality, privacy, motion-density, and final acceptance decisions.

## Judge test path

Fast path, without generating a new animal:

1. Install `skill/hatch-pet` with `$skill-installer` or copy it into the local Codex skills directory.
2. Verify and install either `examples/mika` or `examples/snow` using the documented isolated-home path.
3. In Codex Desktop, use Settings → Personalization → Pets → Refresh → Select → Wake Pet.

Full creation path:

1. Upload three to five authorized photos of one animal.
2. Ask: `Use $hatch-pet to turn these photos into my Codex pet.`
3. Optionally add one sentence about personality, art direction, or a work-state prop.
4. Review the identity brief, state previews, direction sheet, and final QA artifacts.
5. Install only the verified run-local package with `install_pet.py`.

The currently verified runtime is Codex Desktop on macOS. Windows remains explicitly unverified.

## Submission gates

- [x] Public repository and anonymous install path
- [x] Working installable reference package
- [x] Post-2026-07-13 Codex and GPT-5.6 build evidence
- [x] English Devpost copy
- [x] Installation, supported-platform, and judge test instructions
- [x] Timed English demo script with required Codex/GPT-5.6 narration
- [x] Open-source baseline and Build Week delta documented
- [x] Prompt-hardening and attribution changes combined in the integration candidate
- [x] One non-Mika individual-pet repeatability run recorded using [`GENERICITY_EVIDENCE.md`](GENERICITY_EVIDENCE.md)
- [ ] Entrant confirms legal-age, residence, conflicts, ownership, and authorization declarations
- [x] Primary build thread `/feedback` Session ID recovered and ready to paste into the private Devpost form
- [x] Local real-product demo draft recorded with consented generated assets
- [ ] Public YouTube video under three minutes uploaded with English audio
- [ ] Devpost draft reviewed against the live form
- [ ] Integration PR merged into the public default branch
- [ ] Entrant gives action-time confirmation for final submission

Official submission deadline: 2026-07-21 17:00 PT (2026-07-22 08:00 Asia/Shanghai). The optional credit request closes 2026-07-17 12:00 PT (2026-07-18 03:00 Asia/Shanghai), while supplies last and subject to approval.

Official references: <https://openai.com/build-week/>, <https://openai.devpost.com/>, <https://openai.devpost.com/rules>, and <https://openai.devpost.com/details/faqs>.
