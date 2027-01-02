# Verification — mhh

This page records what is verified in this repository and how to reproduce
it. Run the commands from the repository root with `uv` available and the
locked environment installed by `make install`
(`uv sync --locked --no-install-project`).

## Commands and what they prove

| Command | Proves |
| --- | --- |
| `make check` | Syncs the locked dependencies and runs the native renderer `unittest` suite in `tests/test_render.py` |
| `make test` | Alias for `make check`; used by CI so the test invocation is explicit |
| `make render-md` | Renders the sequential Markdown edition to `build/san_complete.md` from `mhh/`, `san/`, and `config.yaml` |
| `make render` | Renders the facing-column PDF to `build/san_complete.pdf`; requires WeasyPrint 66.x, its system libraries, and the documented fonts (not run in CI) |
| `uv run --no-sync python scripts/check_versioning.py --root .` | Package version `2026.12.29` is valid CalVer and agrees across `pyproject.toml`, `src/san/__init__.py`, `CITATION.cff` top-level `version`, and the newest `CHANGELOG.md` heading |
| `uv run --no-sync python scripts/build_api_docs.py --check` | `docs/api/index.md` exactly matches the generator output derived from `src/render.py` and repository metadata (no hand edits) |
| `uv run --no-sync python scripts/render_manuscript.py --root . --validate-only` | `docs/manuscript/config.yaml` lists the six `reader/` sections in `files`; all exist, are non-empty, stay inside `docs/manuscript/`, and contain no unresolved placeholders |
| `uv run --no-sync python scripts/render_manuscript.py --root . --formats md,html` | Renders the reading companion offline to `output/manuscript/_combined_manuscript.md`, `manuscript.html`, and `render_manifest.json` with source/output SHA-256 digests |
| `uv run --no-sync python scripts/render_manuscript.py --root . --check` | Rendered outputs exist and match `output/manuscript/render_manifest.json` |
| `uv run --no-sync python scripts/build_api_docs.py --write` | Regenerates the committed `docs/api/index.md` after renderer interface changes |
| `./run.sh all` | Runs install, tests, `render-md`, version, API-doc, and manuscript render/check commands in sequence |

The docxology public-repository audit is run from a checkout of
`docxology/template_docxology_public` with its environment active:

```sh
python scripts/check_compliance.py --root <path-to-mhh-checkout>
```

It reports required failures and recommended warnings. Render the manuscript
locally first so the recommended `manuscript.render.manifest` check sees
`output/manuscript/render_manifest.json`; rendered output is git-ignored and
regenerable.

## Expected results for development version 2026.12.29

- `make test` / `make check`: all renderer tests pass (`unittest` discovery,
  including source pairing, CLI, Markdown/HTML output, and PDF resource and
  fallback branches). Invalid UTF-8 in a renderer input produces an error
  that names the local file and leaves any previous Markdown output intact.
- `make render-md`: writes `build/san_complete.md` with all ten numbered pairs.
- `check_versioning.py` exits with status `0` and prints one line per check.
  From outside the checkout, pass `--root /path/to/mhh` to select the project.
  Without `--root`, the checker uses the current working directory.

  ```text
  PASS pyproject version: 2026.12.29
  PASS src/san/__init__.py __version__: 2026.12.29
  PASS CITATION.cff version: 2026.12.29
  PASS CHANGELOG newest: 2026.12.29
  ```

- `build_api_docs.py --check`: `docs/api/index.md is current`.
- `render_manuscript.py --formats md,html` followed by `--check`: sources and
  outputs match the generated manifest.
- `check_compliance.py`: all required checks pass (49/49, including the
  package `__version__` check once `src/san/__init__.py` exists) and all
  recommended checks pass (12/12) with the rendered manifest present. The
  published Zenodo
  v2 edition remains a separate artifact in `CITATION.cff`
  `preferred-citation`; its retained PDF checksums are verified per
  [docs/provenance.md](provenance.md).

## What is not claimed

- Native PDF byte-for-byte reproducibility across machines is not claimed;
  fresh renders are review candidates and the retained Zenodo v2 PDFs remain
  historical artifacts.
- CI checks the Markdown render, tests, version metadata, generated API index,
  and reading-companion render/check. Native PDF rendering requires local
  WeasyPrint libraries and fonts and is a documented local review step.
- The compliance checker inspects structure and declared metadata; it does not
  adjudicate the scholarly claims in the commentaries or verify a Zenodo
  deposit beyond the recorded checksums and provenance notes.
