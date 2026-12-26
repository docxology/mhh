# Versioning and releases

## Scheme

The repository uses Semantic Versioning (`MAJOR.MINOR.PATCH`, optional
pre-release/build suffix) for the software and documentation package; the
docxology checker also accepts CalVer (`YYYY.MM.DD[.N]`). Current package
version: **`0.1.0`**.

The published Zenodo edition *Synthesis of Agent and Niche* v2 (2025-10-01,
DOI `10.5281/zenodo.17243488`) is a separate published artifact. It is
recorded under `preferred-citation` in `CITATION.cff` with version `"2"` and
must not be confused with the repository package version. This repository has
not minted or changed any Zenodo DOI for package `0.1.0`.

## Single source of version truth

| Location | Field |
| --- | --- |
| `pyproject.toml` | `[project].version` |
| `src/san/__init__.py` | `__version__` |
| `CITATION.cff` | top-level `version:` (package version; `preferred-citation.version` is the Zenodo edition) |
| `CHANGELOG.md` | newest released `## [0.1.0] - 2026-12-26` heading |
| `docs/manuscript/config.yaml` | `paper.version` (reading companion) |

Check consistency:

```sh
uv run --no-sync python scripts/check_versioning.py --root .
```

The script checks SemVer shape and agreement across `pyproject.toml`,
`src/*/__init__.py`, `CITATION.cff` top-level version, and the newest
`CHANGELOG.md` heading. The manuscript `paper.version` is aligned in the same
release step.

## Changelog

Follow [Keep a Changelog](https://keepachangelog.com/en/1.1.0/):

```markdown
## [Unreleased]

## [0.2.0] - YYYY-MM-DD

### Added
- ...
```

Keep the newest released heading equal to the package version; `Unreleased`
is never treated as a released version. Document the distinction between the
package version and any published edition when both appear.

## CITATION.cff

Keep accurate metadata: `title`, `type`, `authors` (with ORCID), `repository-code`,
`url`, `license`, top-level `version`/`date-released`, and the separate
`preferred-citation` for the Zenodo v2 report. Never invent a DOI or date.

## Release checklist

1. Update sources, docs, tests, and `CHANGELOG.md`.
2. Update the version in all locations in the table above and add
   `docs/releases/v<version>.md` with validation evidence; update the
   `recommended_files` release-note path in `compliance_profile.yaml`.
3. Regenerate derived artifacts:
   - `uv run --no-sync python scripts/build_api_docs.py --write`
   - `uv run --no-sync python scripts/render_manuscript.py --root . --formats md,html`
4. Run the checks in [../verification.md](../verification.md) and ensure CI is
   green on the exact candidate commit.
5. Only with explicit maintainer authorization: create tags, GitHub releases,
   Zenodo deposits, or alphaXiv posts. Tags and minted DOIs must never be moved
   or deleted. Private repositories do not publish.
