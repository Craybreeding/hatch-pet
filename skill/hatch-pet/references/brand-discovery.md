# Brand Discovery for Pet Creation

Use this reference only when the user provides a bare brand, company, product, or prospect name without concrete mascot art or visual cues. Skip it when the user already supplied a specific avatar description or references unless they explicitly ask for research.

Run one lightweight research worker. Use narrow web research and prefer official brand, product, docs, about, press, or brand pages. Use reputable secondary sources only when official sources are too thin.

The worker must cover:

- canonical identity and product category
- audience and use context
- visual system: palette, shapes, line quality, material, typography feel, iconography, patterns
- personality and tone
- product/domain motifs and verbs
- mascot translation cues and signature traits
- avoidances and trademark-sensitive elements
- evidence, source URLs, confidence, and explicit inference labels

Do not copy logos, readable marks, UI screenshots, slogans, or text.

Use this prompt:

```text
Research a brand for hatch-pet mascot creation.

Brand/product/prospect: <brand name>
User context: <short request>
Output file: <absolute path to brand-discovery.md>

Use web search. Prefer official brand, product, docs, about, press, or brand pages. Use reputable secondary sources only when official sources are too thin. Write an adaptive markdown brief covering identity/category, audience/use context, visual system, personality/tone, product/domain motifs, mascot translation cues, avoidances, and evidence/confidence. Clearly label inference.

Do not copy logos, readable marks, UI screenshots, slogans, or text.

End with a Generation handoff containing exactly:
- brand_name=<canonical name>
- brand_brief=<one sentence, max 45 words>
- avatar_seed=<short mascot-safe visual idea>
- avoid=<short comma-separated list>
- brand_sources=<comma-separated source URLs>

Return exactly:
brand_discovery_file=<absolute output path>
brand_name=<canonical name>
brand_brief=<same compact sentence>
avatar_seed=<same short seed>
avoid=<same avoid list>
brand_sources=<same URLs>
```

The parent saves the brief, reviews it, and passes only the compact handoff fields into `prepare_pet_run.py`.
