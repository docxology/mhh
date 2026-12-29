# Getting started

*Synthesis of Agent and Niche* pairs ten passages from William Blake’s *The
Marriage of Heaven and Hell* (`mhh/`) with ten contemporary commentaries
(`san/`). This repository contains the native Markdown/PDF renderer, the
retained Zenodo v2 PDFs, and the sequential reading companion under
`docs/manuscript/reader/`.

## Install dependencies

The development interpreter is selected by [`.python-version`](../../.python-version)
(Python 3.15); [`pyproject.toml`](../../pyproject.toml) declares Python 3.11
and later as the package floor. From the repository root:

```sh
uv sync --locked --no-install-project
```

Native PDF rendering (`make render`) additionally needs WeasyPrint 66.x system
libraries and the local Cormorant Garamond and Crimson Text fonts documented in
[../manuscript/README.md](../manuscript/README.md#install-the-rendering-environment).
Markdown rendering, the reading companion, and the test suite work without the
PDF fonts.

## Run the local checks

```sh
make test
make render-md
uv run --no-sync python scripts/check_versioning.py --root .
uv run --no-sync python scripts/build_api_docs.py --check
uv run --no-sync python scripts/render_manuscript.py --root . --formats md,html
uv run --no-sync python scripts/render_manuscript.py --root . --check
```

`make check` is equivalent to `make test` and runs the renderer `unittest`
suite. `make render-md` writes `build/san_complete.md` (git-ignored); the
reading-companion render writes `output/manuscript/` (also git-ignored) with a
deterministic SHA-256 manifest. `./run.sh all` runs the non-PDF sequence in one
command.

Inspect [../verification.md](../verification.md) for what each command proves
and [../repository-standard.md](../repository-standard.md) for the repository
contract. `check_compliance.py` from a checkout of
`docxology/template_docxology_public` audits this repository.

## Make a change

1. Read [../../AGENTS.md](../../AGENTS.md) and
   [../../CONTRIBUTING.md](../../CONTRIBUTING.md).
2. Keep the ten numbered `mhh/` and `san/` pairs aligned; preserve the tracked
   PDFs byte-for-byte.
3. Update the paper sources, `docs/manuscript/config.yaml` `files` list, docs,
   tests, and `CHANGELOG.md` together.
4. Regenerate derived files instead of editing them:
   `uv run --no-sync python scripts/build_api_docs.py --write` and
   `uv run --no-sync python scripts/render_manuscript.py --root . --formats md,html`.
5. Run the checks above before opening a pull request.

## Where things live

- `mhh/`, `san/`, `config.yaml` — paired source texts and edition metadata.
- `src/render.py` — native Markdown and WeasyPrint PDF renderer.
- `src/san/__init__.py` — package version marker (`__version__ = "2026.12.29"`).
- `scripts/` — version, API-doc, and manuscript validation/rendering scripts.
- `docs/` — standard, guides, verification, provenance, API reference, and
  reading-companion sources.
- `tests/test_render.py` — renderer unittest suite; `.github/workflows/check.yml`
  runs CI.
- `Makefile` and `run.sh` — local task entry points.
