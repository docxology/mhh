# Testing

## Layout

```text
tests/
└── test_render.py    unittest suite for the native renderer (src/render.py)
```

The tests use real temporary edition trees written to a temporary directory
and real config/source files for validation, pairing, CLI, and output checks.
External PDF writing is isolated with mocks only in the PDF-branch tests
(default PDF path, WeasyPrint `dpi` option, resource blocking, and missing
WeasyPrint fallback); the native configuration and source behavior under test
is exercised with real files.

## What is covered

- Missing, empty, invalid YAML, and incomplete edition configuration errors.
- Missing or blank numbered Blake/commentary sources without replacing prior
  output.
- Metadata and related-publication rendering in HTML and Markdown.
- Markdown block/verse preservation and HTML escaping in the PDF fragment.
- CLI behavior from another working directory and `--project-root`.
- Default PDF destination under `build/` without touching the retained
  `san_complete.pdf`.
- WeasyPrint DPI selection (`300` high quality, `96` standard) and blocking of
  remote, data, PostScript/EPS, and out-of-root resource references.
- Missing WeasyPrint fails PDF rendering but allows Markdown rendering.

## Run

```sh
make test
# or the existing alias
make check
```

Both targets sync the locked dependencies (`uv sync --locked --no-install-project`)
and run `uv run --no-sync python -m unittest discover -s tests -v`. There is no
pytest dependency or pytest suite in this repository.

## CI

[`.github/workflows/check.yml`](../../.github/workflows/check.yml) runs on
pushes to `main` and on pull requests with read-only contents permission and
SHA-pinned `checkout` and `setup-uv` actions:

1. `make test` — renderer tests.
2. `make render-md` — sequential Markdown edition render.
3. `uv run --no-sync python scripts/check_versioning.py --root .` — version
   consistency across package metadata.
4. `uv run --no-sync python scripts/build_api_docs.py --check` — generated API
   index freshness.
5. `uv run --no-sync python scripts/render_manuscript.py --root . --formats md,html`
   followed by `--check` — reading-companion validation, deterministic render,
   and manifest verification.

Required checks must be green on the candidate commit; do not bypass failing
gates. Native PDF rendering requires WeasyPrint system libraries and local
fonts, so it remains a documented local review step. See
[../verification.md](../verification.md) for exact expected output and what is
not claimed.
