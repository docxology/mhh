# Renderer guidance

`render.py` provides the Markdown and landscape PDF command-line routes. Run both through the root Makefile. The outputs go to `build/` by default.

- Read and validate `config.yaml` and the numbered poem/commentary pairs before writing an output file.
- Preserve poem line breaks and the Markdown structures used by the commentary. Keep source prose out of metadata and raw source markup out of generated HTML.
- PDF generation uses WeasyPrint and local Fontconfig fonts. Exercise Markdown separately when checking environments without PDF dependencies.
- Run `make check` for renderer regressions and inspect fresh PDF text and layout for presentation changes. Keep the tracked publication PDFs byte-for-byte intact when changing the source renderer.
