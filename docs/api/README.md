# Renderer interfaces

The paired edition exposes a checkout-local command and Make targets. The Template reading companion has a separate [rendering workflow](../manuscript/README.md#build-the-template-reading-companion).

## Command line

Run `uv sync --locked --no-install-project` from the checkout root, then use `uv run --no-sync python src/render.py`. The renderer reads `config.yaml` and the ten numbered Markdown pairs in `san/` and `mhh/`.

| Option | Contract |
| --- | --- |
| `--format`, `-f` | `pdf` (default) or `md`. PDF rendering requires WeasyPrint and its system libraries. |
| `--output`, `-o` | Path to write. A relative path is resolved from the caller’s working directory. Create its parent directory before calling the command. |
| `--project-root`, `-r` | Directory containing `config.yaml`, `san/`, and `mhh/`. Defaults to the repository containing the renderer. |

Without `--output`, PDF writes `build/san_complete.pdf` under the project root and creates the `build/` directory. Markdown writes `san_complete.md` in the working directory. Argument errors are handled by `argparse`. Unavailable WeasyPrint or its system libraries during PDF rendering, a caught filesystem error, or invalid edition data causes the command to report `Render failed` and exit with status 1.

The [Makefile](../../Makefile) puts both formats under `BUILD_DIR` (default `build`), provisions locked dependencies, and protects the tracked copies from a repository-root output directory. `make check` runs the native rendering tests. `make clean` removes the two generated files in `BUILD_DIR`.

## Internal Python interfaces

[`src/render.py`](../../src/render.py) is a checkout-local implementation. It declares no installed console entry point. The internal `main(argv=None)` parses flags and dispatches to the requested renderer.

| Method | Contract |
| --- | --- |
| `SANRenderer(project_root=None)` and `load_config()` | Load edition metadata from `config.yaml`. Validate the `project`, `author`, and `publication` mappings. Normalize a YAML publication date to an ISO date string. |
| `load_san_module()`, `load_mhh_section()`, and `load_numbered_source()` | Read a UTF-8 source file for a mapped two-digit section number. Missing or blank files raise `ValueError`. |
| `paired_sections()` | Yield `(title, san_content, mhh_content)` for sections 01–10 in order. |
| `front_matter()` | Return label, value, and optional link triples for the edition byline and publication reference. |
| `create_html_content()` and `process_content_for_pdf()` | Produce the paired HTML fragment and convert the source Markdown. The original poem column preserves verse line breaks. |
| `render_markdown()` and `render_pdf()` | Write the sequential UTF-8 Markdown or facing-column PDF to the supplied path. The methods default to `san_complete.md` and `san_complete.pdf` respectively. PDF uses 300 DPI unless `high_quality=False` selects 96 DPI. |

[Renderer tests](../../tests/test_render.py) · [Verify a rendered edition](../manuscript/README.md#check-the-edition)
