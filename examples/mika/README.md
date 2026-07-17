# Mika reference pet

Mika is the first full reference implementation produced by Hatch Pet.

- species: calico cat
- persona: quiet, lazy, observant; alert while working
- v2 atlas: `1536×2288`
- idle cadence: one slow blink in a measured 6.6-second Codex loop
- work state: both front paws maintain physical keyboard contact
- package SHA-256: `f0a0cde7b30ac5886aa57c5ca7cfeb438fbd99bfbae62c6d4763deab32d116ed`

Install into an isolated test home:

```bash
PYTHON=/absolute/path/to/python-with-Pillow \
  ./install.sh --codex-home "$(mktemp -d)"
```

Inside Codex, use the exact Python returned by `load_workspace_dependencies`.

Original reference photos are not distributed with the example.

The generated example package and preview assets are distributed under the repository's MIT License.
