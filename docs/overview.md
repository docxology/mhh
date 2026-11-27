# Synthesis of Agent and Niche: The Marriage of Heaven and Hell

A dialogue between contemporary ecological psychology and William Blake's *The Marriage of Heaven and Hell*, rendered as a dual-column document: SAN modules on the left, the source poem on the right. See [ABSTRACT.md](../ABSTRACT.md) for the full abstract.

Published version: <https://doi.org/10.5281/zenodo.17235138>

## Layout

| Path | Contents |
| --- | --- |
| `config.yaml` | Front matter (author, ORCID, DOI, date) used by the renderer |
| `mhh/` | Numbered source poem sections |
| `san/` | Numbered "Synthesis of Agent and Niche" modules |
| `src/render.py` | Renderer: pairs both columns and emits PDF or Markdown |
| `san_complete.pdf` | Rendered document (build output) |
| `SAN_DAF_10-01-2025.pdf` | Dated release PDF |

## Install

Requires Python 3.11 or later, as declared in [pyproject.toml](../pyproject.toml), and
[uv](https://docs.astral.sh/uv/). PDF output also needs WeasyPrint and its
Pango/Cairo system libraries.

```bash
make install    # uv sync
```

## Render

```bash
make render     # -> san_complete.pdf
make render-md  # -> san_complete.md
make clean      # remove the generated files above
```

## Verify

There is no test suite. Check Markdown assembly with the following command.

```bash
uv run python3 src/render.py --format md --output /tmp/san_check.md
```

This smoke check exercises Markdown assembly without the PDF system libraries.
Verify PDF generation and page layout with the WeasyPrint runtime.
