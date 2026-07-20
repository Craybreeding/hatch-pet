#!/usr/bin/env bash
set -euo pipefail

EXAMPLE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(cd "$EXAMPLE_DIR/../.." && pwd)"
PYTHON_BIN="${PYTHON:-python3}"

exec "$PYTHON_BIN" "$PROJECT_DIR/skill/hatch-pet/scripts/install_pet.py" "$EXAMPLE_DIR" "$@"
