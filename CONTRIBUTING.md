# Contributing to mhh

Contributions to the paired edition, the native renderer, the sequential
reading companion, tests, and documentation are welcome. Read
[AGENTS.md](AGENTS.md) and [docs/repository-standard.md](docs/repository-standard.md)
before making changes.

## Development setup

The repository selects the Python 3.15 development line in
[`.python-version`](.python-version); the package floor declared in
[`pyproject.toml`](pyproject.toml) is Python 3.11. The locked dependency set is
[`uv.lock`](uv.lock). From the repository root:

```sh
uv sync --locked --no-install-project
uv run --no-sync python --version
uv run --no-sync weasyprint --version
```

Native PDF rendering also needs WeasyPrint 66.x system libraries and the
Cormorant Garamond and Crimson Text font families documented in
[docs/manuscript/README.md](docs/manuscript/README.md#install-the-rendering-environment).
The Markdown renderer and the test suite do not require PDF fonts.

## Making a change

1. Read [`docs/repository-standard.md`](docs/repository-standard.md) and
   [`AGENTS.md`](AGENTS.md).
2. Create a focused branch from `main`.
3. Keep the ten numbered pairs in `mhh/` and `san/` aligned, and keep edition
   metadata in the root `config.yaml` accurate. Preserve the tracked PDFs
   byte-for-byte.
4. For reading-companion changes, update `docs/manuscript/reader/*.md`,
   `docs/manuscript/references.bib`, and the ordered `files` list in
   `docs/manuscript/config.yaml` together.
5. Do not hand-edit generated artifacts. Regenerate instead:
   - API docs: `uv run --no-sync python scripts/build_api_docs.py --write`
   - reading companion: `uv run --no-sync python scripts/render_manuscript.py --root . --formats md,html`
6. Keep `CHANGELOG.md` current. If the package version changes, align it across
   `pyproject.toml`, `src/san/__init__.py`, `CITATION.cff` top-level `version`,
   `docs/manuscript/config.yaml` `paper.version`, and the newest
   `CHANGELOG.md` heading. Add `docs/releases/v<version>.md` and update the
   recommended release note in `compliance_profile.yaml`.
7. Run the local checks from [docs/verification.md](docs/verification.md):

   ```sh
   make check
   make render-md
   uv run --no-sync python scripts/check_versioning.py --root .
   uv run --no-sync python scripts/build_api_docs.py --check
   uv run --no-sync python scripts/render_manuscript.py --root . --formats md,html
   uv run --no-sync python scripts/render_manuscript.py --root . --check
   ```

   The native PDF path (`make render`) requires the documented system
   libraries and fonts; record the comparison when changing edition sources or
   renderer output.
8. Open a pull request that states the problem, the change, and the validation
   evidence (exact commands and results). Required CI checks must be green on
   the candidate commit; do not bypass failing gates.

## Versioning and releases

The repository uses Semantic Versioning for the software package (CalVer
`YYYY.MM.DD[.N]` is also accepted by the checker). Current package version:
`0.1.0`. The published Zenodo edition *Synthesis of Agent and Niche* v2
(2025-10-01, DOI `10.5281/zenodo.17243488`) is a separate published artifact
recorded under `preferred-citation` in `CITATION.cff`; do not conflate it with
the repository package version and do not invent DOIs.

Releases and DOI/Zenodo/alphaXiv actions require explicit maintainer
authorization. Never move or delete an existing tag or minted DOI. See
[docs/guides/versioning-and-releases.md](docs/guides/versioning-and-releases.md)
for the full checklist.

## Code of conduct

Be precise, kind, and evidence-driven. Cite file paths and reproducible
commands in reviews and issues, and keep scholarly claims distinct from
checkable build or verification results.
