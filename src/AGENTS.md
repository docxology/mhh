# Renderer guidance

`render.py` provides the Markdown and landscape PDF command-line routes. Run both through the root Makefile. The outputs go to `build/` by default.

- Read and validate `config.yaml` and the numbered poem/commentary pairs before writing an output file.
- Preserve poem line breaks and the Markdown structures used by the commentary. Keep source prose out of metadata and raw source markup out of generated HTML.
- PDF generation uses WeasyPrint and local Fontconfig fonts. Exercise Markdown separately when checking environments without PDF dependencies.
- Run `make check` (or `make test`) for renderer regressions and inspect fresh PDF text and layout for presentation changes. Keep the tracked publication PDFs byte-for-byte intact when changing the source renderer.
- Keep `src/san/__init__.py` `__version__` aligned with `pyproject.toml`, `CITATION.cff` top-level version, and `CHANGELOG.md`; see [docs/guides/versioning-and-releases.md](../docs/guides/versioning-and-releases.md).
- Regenerate `docs/api/index.md` with `uv run --no-sync python scripts/build_api_docs.py --write` after changing the renderer's public classes, methods, or CLI; verify with `--check`.
