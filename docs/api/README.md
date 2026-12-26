# Renderer interfaces

The paired edition exposes a checkout-local command and Make targets. The Template reading companion has a separate [rendering workflow](../manuscript/README.md#build-the-template-reading-companion).

The generated [index.md](index.md) is produced from `src/render.py` and
repository metadata by `scripts/build_api_docs.py`; regenerate it with
`uv run --no-sync python scripts/build_api_docs.py --write` and verify it with
`--check` (CI runs the check). Do not edit `index.md` by hand.

## Command line

Run `uv sync --locked --no-install-project` from the checkout root, then use `uv run --no-sync python src/render.py`. The renderer reads `config.yaml` and the ten numbered Markdown pairs in `san/` and `mhh/`.

| Option | Contract |
| --- | --- |
| `--format`, `-f` | `pdf` (default) or `md`. PDF rendering requires WeasyPrint and its system libraries. |
| `--output`, `-o` | Path to write. A relative path is resolved from the caller’s working directory. Create its parent directory before calling the command. |
| `--project-root`, `-r` | Directory containing `config.yaml`, `san/`, and `mhh/`. Defaults to the repository containing the renderer. |

Without `--output`, PDF writes `build/san_complete.pdf` under the project root and creates the `build/` directory. Markdown writes `san_complete.md` in the working directory. Argument errors are handled by `argparse`. Unavailable WeasyPrint or its system libraries during PDF rendering, a caught filesystem error, or invalid edition data causes the command to report `Render failed` and exit with status 1.

The [Makefile](../../Makefile) puts both formats under `BUILD_DIR` (default
`build`), creates that directory for the render targets, and rejects the
repository root as `BUILD_DIR`. Direct CLI and Python calls with explicit
output paths use the caller's destination. Choose a review path away from
the retained edition. `make clean` removes only `san_complete.pdf` and
`san_complete.md` in `BUILD_DIR`. See [what the native checks cover](../manuscript/README.md#check-the-edition).

## Resource policy and trusted inputs

PDF output deliberately stays on the WeasyPrint 66.x line for visual parity with the retained v2 PDF: WeasyPrint 70 renders measurably different output, so moving to it is an edition change rather than a dependency bump. Because the 66.x line carries published SSRF and EPS/PostScript advisories, `render_pdf()` passes WeasyPrint a restrictive `url_fetcher` (`SANRenderer.fetch_resource()`):

- only `file:` URLs and relative paths that resolve inside `--project-root` are fetched;
- non-local schemes such as `http:`, `https:`, and `data:` are rejected;
- `.eps`, `.epsf`, `.epsi`, and `.ps` files are rejected so they cannot reach Ghostscript.

A blocked reference raises `ValueError`, which the command reports as `Render failed` with exit status 1. Markdown remains trusted input: raw HTML is disabled during conversion, and remote links stay plain hyperlinks that are never fetched. Render only source trees you trust.

## Internal Python interfaces

[`src/render.py`](../../src/render.py) is a checkout-local implementation. It declares no installed console entry point. The internal `main(argv=None)` parses flags and dispatches to the requested renderer.

| Method | Contract |
| --- | --- |
| `SANRenderer(project_root=None)` and `load_config()` | Load UTF-8 YAML from the edition root. Require the `project`, `author`, and `publication` mappings, with nonempty strings in their required fields. A YAML date object is converted with `isoformat()`. ORCID, email, URL, and string dates are accepted as text without syntax validation. Missing configuration, invalid YAML, and invalid required field types or empty values raise `ValueError`. |
| `load_san_module()`, `load_mhh_section()`, and `load_numbered_source()` | Read a UTF-8 source file for a mapped section number. Unknown section numbers raise `KeyError`. A missing or blank file for a known section raises `ValueError`. |
| `paired_sections()` | Yield `(title, san_content, mhh_content)` for sections 01–10 in order. |
| `front_matter()` | Return label, value, and optional link triples for the edition byline and publication reference. |
| `create_html_content()` and `process_content_for_pdf()` | Produce the paired HTML fragment and convert the source Markdown. The original poem column preserves verse line breaks. |
| `render_markdown()` and `render_pdf()` | Write the sequential UTF-8 Markdown or facing-column PDF to the supplied path. `render_markdown()` defaults to `san_complete.md` in the working directory; `render_pdf()` defaults to `build/san_complete.pdf` under the project root and creates the directory. PDF caps embedded-image resolution at 300 DPI unless `high_quality=False` selects 96 DPI (WeasyPrint’s `dpi` option; vector text is unaffected) and fetches resources only under [the resource policy](#resource-policy-and-trusted-inputs). |

[Renderer tests](../../tests/test_render.py) · [Verify a rendered edition](../manuscript/README.md#check-the-edition)
