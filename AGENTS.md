# mhh repository guidance

[README.md](README.md) introduces the paired edition. [The manuscript guide](docs/manuscript/README.md) records build and edition provenance.

- `mhh/` contains Blake’s passages. `san/` contains Friedman’s corresponding commentaries. Keep the ten numbered filename pairs aligned across the two directories and the renderer.
- Maintain author, title, and publication references in `config.yaml`. The DOI is a reference to the preserved Zenodo edition. Fresh build outputs have their own byte identity.
- Treat both tracked PDFs as historical artifacts. Verify the October 1 file against the v2 deposit before changing any published-edition metadata. [Zenodo v2](https://doi.org/10.5281/zenodo.17243488)
- Run `make check` (or `make test`), `make render-md`, and `make render` after changes to the sources, renderer, or publication metadata. `make clean` removes the generated pair under `BUILD_DIR`, which defaults to `build/`.
- Use the frozen Python dependency lock and the documented local fonts for PDF checks. Keep WeasyPrint on 66.x unless a deliberate edition update includes visual qualification.
- Keep scholarly background, edition verification, and reproduction instructions under [docs/](docs/README.md).

## Repository-standard working rules

- Follow [docs/repository-standard.md](docs/repository-standard.md) and keep
  `docs/`, `docs/manuscript/`, `docs/api/`, tests, CI, and version metadata in
  sync.
- Keep the package version `2026.12.29` consistent across `pyproject.toml`,
  `src/san/__init__.py`, `CITATION.cff` top-level `version`,
  `docs/manuscript/config.yaml` `paper.version`, and the newest released
  `CHANGELOG.md` heading. The Zenodo v2 published edition is separate and lives
  under `preferred-citation`.
- Never commit secrets, credentials, or private keys to tracked files.
- Never force-push, never move or delete tags or minted DOIs, and never bypass
  failing gates or weaken hooks, CI, or sandbox trust.
- Never hand-edit generated artifacts: regenerate `docs/api/index.md` with
  `scripts/build_api_docs.py --write`, regenerate `output/manuscript/` with
  `scripts/render_manuscript.py`, and keep the retained PDFs byte-identical.
- Run the checks in [docs/verification.md](docs/verification.md) before opening
  a pull request. Update code, docs, tests, and `CHANGELOG.md` together.
- Releases, tags, Zenodo deposits, and alphaXiv actions require explicit
  maintainer authorization. Private repositories do not publish.
- Verify with the commands in [docs/verification.md](docs/verification.md).
