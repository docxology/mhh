#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
uv sync --locked --no-install-project
uv run --no-sync python -m unittest discover -s tests -v
