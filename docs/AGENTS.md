# Documentation guidance

Use [provenance.md](provenance.md) for the Zenodo version history, checksums, and attribution. Use [manuscript/README.md](manuscript/README.md) for the native build, offline companion checks, and Template route, and [manuscript/reading-guide.md](manuscript/reading-guide.md) to introduce the paired reading. Resolve edition metadata against the exact Zenodo record and deposited file.

Follow [repository-standard.md](repository-standard.md) and keep
[documentation-index.md](documentation-index.md) and
[verification.md](verification.md) in sync with tracked documentation.

Keep historical PDFs at their tracked paths. Keep numbered source files in `mhh/` and `san/`. The numbered sections under [manuscript/](manuscript/) are the Docxology Template companion.

Do not hand-edit generated artifacts: regenerate `api/index.md` with
`uv run --no-sync python scripts/build_api_docs.py --write` and
`output/manuscript/` with
`uv run --no-sync python scripts/render_manuscript.py --root . --formats md,html`.
Keep package version `2026.12.29` aligned across the metadata files listed in
[guides/versioning-and-releases.md](guides/versioning-and-releases.md).
