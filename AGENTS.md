# mhh — agent guidance

*Synthesis of Agent and Niche: The Marriage of Heaven and Hell*: a dual-column document pairing a
"SAN" module with the corresponding section of Blake's poem, rendered to PDF or Markdown from
numbered Markdown sources. The published version is at <https://doi.org/10.5281/zenodo.17235138>.
[`README.md`](README.md) is the layout and usage table; [`ABSTRACT.md`](ABSTRACT.md) is the abstract.

## Layout and how it builds

- `mhh/` — the numbered source poem sections; `san/` — the numbered SAN modules. **The numbering
  pairs a module with a poem section**; the renderer relies on it, so an unpaired or renumbered file
  changes the output silently.
- [`src/render.py`](src/render.py) — the renderer: reads `config.yaml` for front matter, pairs the
  two columns and emits PDF or Markdown.
- [`config.yaml`](config.yaml) — author, ORCID, DOI and date. Change these here, not in the sources.
- `san_complete.pdf` (build output) and `SAN_DAF_10-01-2025.pdf` (a dated release) are committed
  artifacts; [`Makefile`](Makefile) has the entry points.

## Gates

- `make install` (`uv sync`), `make render` (→ `san_complete.pdf`), `make render-md`
  (→ `san_complete.md`), `make clean`. That is the whole loop: there is no test suite and no CI
  (`.github/` holds `dependabot.yml` only), so **the check is looking at the rendered output**.
- Python 3.11+ and `uv` are required, as declared in `pyproject.toml`. PDF output needs the **Pango/Cairo system
  libraries** that WeasyPrint uses; the renderer imports WeasyPrint defensively and degrades to
  Markdown-only when they are missing (`WEASYPRINT_AVAILABLE` is `False`), so *a successful
  Markdown render does not mean the PDF path works*.

## The dependency hold, and why you should not raise it

`WeasyPrint` is pinned to `>=66.0,<67.0` in [`pyproject.toml`](pyproject.toml), with an inline
comment stating the reason: **the committed `san_complete.pdf` was produced by WeasyPrint 66, and
version 70 renders measurably different output from it.** This is a deliberate compatibility hold to
keep the committed artifact reproducible, not a stale pin. Raising it changes the document's
appearance and invalidates the committed PDF — if that is intended, it is a re-render and a new
release, decided deliberately, with the new PDF committed and the pin's comment updated.

## Working here

- Edit the numbered sources in `mhh/` and `san/`, keep the pairing, then re-render; do not edit
  `san_complete.pdf` or `san_complete.md`, which are output.
- Keep front matter in [`config.yaml`](config.yaml) so the citation stays in one place.
- Report which render you ran (PDF or Markdown) and whether the WeasyPrint system libraries were
  available, because the two paths fail differently.

Basis: written 2026-11-02 against commit `c4240e3`, from the file listing, `README.md`,
`ABSTRACT.md`, `config.yaml`, `Makefile`, `pyproject.toml` and `src/render.py`. Nothing was rendered.

## Documentation entry

Use the [documentation index](docs/README.md). The [manuscript guide](docs/manuscript/README.md) records the edition scope.
