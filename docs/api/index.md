# API index — mhh (Synthesis of Agent and Niche)

The maintained interface reference is [`README.md`](README.md) in this
directory. The repository is a paired-edition renderer rather than an
installable library package.

| Surface | Location / contract |
| --- | --- |
| Renderer CLI | `src/render.py` (`--format pdf|md`, `--output`, `--project-root`) |
| Make targets | `Makefile`: `install`, `check`, `render`, `render-md`, `clean` |
| Renderer tests | `tests/test_render.py` (unittest discovery) |
| Paired sources | `mhh/` and `san/` numbered passages; `config.yaml` project metadata |
| Manuscript reading companion | `docs/manuscript/reader/` with Template-compatible `config.yaml` `units` and `files` |

Run `uv sync --locked --no-install-project` then
`uv run --no-sync python src/render.py --format md --output build/san_complete.md`.
See [`../manuscript/README.md`](../manuscript/README.md) for the reading-companion build.
