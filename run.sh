#!/usr/bin/env bash
# Convenience entry point for the mhh repository-standard checks.
set -euo pipefail
cd "$(dirname "$0")"

usage() {
  cat <<'EOF'
Usage: ./run.sh <command>

Commands:
  check              Run the renderer unittest suite through make check
  test               Run the renderer unittest suite through make test
  render-md          Render build/san_complete.md
  render             Render build/san_complete.pdf (requires WeasyPrint and fonts)
  manuscript         Validate and render docs/manuscript/ to output/manuscript/
  manuscript-check   Verify the rendered manuscript manifest
  version            Check version consistency across metadata files
  api                Regenerate docs/api/index.md
  api-check          Verify docs/api/index.md is current
  all                Run install, tests, render-md, version, api, and manuscript checks
EOF
}

cmd="${1:-check}"
case "$cmd" in
  check)            make check ;;
  test)             make test ;;
  render-md)        make render-md ;;
  render)           make render ;;
  manuscript)
    make install
    uv run --no-sync python scripts/render_manuscript.py --root . --formats md,html
    ;;
  manuscript-check)
    make install
    uv run --no-sync python scripts/render_manuscript.py --root . --check
    ;;
  version)
    make install
    uv run --no-sync python scripts/check_versioning.py --root .
    ;;
  api)
    make install
    uv run --no-sync python scripts/build_api_docs.py --write
    ;;
  api-check)
    make install
    uv run --no-sync python scripts/build_api_docs.py --check
    ;;
  all)
    make install
    make test
    make render-md
    uv run --no-sync python scripts/check_versioning.py --root .
    uv run --no-sync python scripts/build_api_docs.py --check
    uv run --no-sync python scripts/render_manuscript.py --root . --formats md,html
    uv run --no-sync python scripts/render_manuscript.py --root . --check
    ;;
  -h|--help|help) usage ;;
  *) echo "unknown command: $cmd" >&2; usage >&2; exit 2 ;;
esac
