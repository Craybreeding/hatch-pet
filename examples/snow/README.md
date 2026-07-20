# Snow repeatability pet

Snow is the second complete individual-pet run produced by Hatch Pet and the first public repeatability sample beyond Mika.

- species: white domestic cat
- identity input: three authorized photos of one animal; source photos and metadata are not distributed
- v2 atlas: `1536×2288`
- state repair evidence: running-left was resynthesized after independent QA caught split tails; jumping and review use stable source-scale extraction
- direction evidence: all four cardinals and all horizontal blind pairs passed; `112.5°` and `135°` retain documented minor vertical ambiguity at blind thumbnail size
- final QA: native-size atlas and nine GIF previews pass without visible chroma fringe
- recognition feedback: pass; a person familiar with the source photos confirmed that Snow closely resembles the photographed cat
- package SHA-256: `924188084bf79263245ad4601fec059541bdac14e337ab1256ab4513c75247b8`

Install into an isolated test home:

```bash
PYTHON=/absolute/path/to/python-with-Pillow \
  ./install.sh --codex-home "$(mktemp -d)"
```

Inside Codex, use the exact Python returned by `load_workspace_dependencies`.

Snow demonstrates repeatability across two individual cats. It does not by itself establish cross-species or cross-body-plan generalization.

The generated example package and preview assets are distributed under the repository's MIT License.
