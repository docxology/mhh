# Manuscript rendering

`mhh` has two distinct manuscript build routes that share the same paired
sources. Neither tracks freshly rendered output.

## 1. Native paired edition (`src/render.py`)

The root [`config.yaml`](../../config.yaml) holds edition metadata. The
renderer reads ten numbered Blake passages from `mhh/` and the matching
commentaries from `san/` via its fixed section mapping (01–10).

```sh
make install
make render-md   # writes build/san_complete.md
make render      # writes build/san_complete.pdf (WeasyPrint 66.x + fonts)
```

`BUILD_DIR` selects another destination (it must differ from the repository
root). `make clean` removes generated files in that directory. The two tracked
PDFs (`SAN_DAF_10-01-2025.pdf` and `san_complete.pdf`) are retained Zenodo v2
artifacts and must stay byte-identical; a fresh render is a review candidate.
See [../manuscript/README.md](../manuscript/README.md#check-the-edition) for
the review and comparison procedure.

## 2. Reading companion (`docs/manuscript/`)

The sequential companion lives in `docs/manuscript/` and follows the docxology
public-repository manuscript contract:

- [`config.yaml`](../manuscript/config.yaml) — `paper.title`, `paper.version`,
  `authors`, `publication`, Template `units`, and the ordered `files` list of
  the six `reader/` sections.
- [`references.bib`](../manuscript/references.bib) — BibTeX bibliography.
- `reader/00_abstract.md` through `reader/05_provenance.md` — the sections
  listed in `files`; all exist, stay inside `docs/manuscript/`, are non-empty,
  and contain no unresolved result placeholders.
- `figures/` — figure registry note; the companion has no separate figure
  assets.

Validate, render offline, and verify the manifest from the repository root:

```sh
uv run --no-sync python scripts/render_manuscript.py --root . --validate-only
uv run --no-sync python scripts/render_manuscript.py --root . --formats md,html
uv run --no-sync python scripts/render_manuscript.py --root . --check
```

Rendered output is written to git-ignored `output/manuscript/`:
`_combined_manuscript.md`, `manuscript.html`, and `render_manifest.json` with
SHA-256 digests of sources, bibliography, config, and outputs. PDF output is
produced when Pandoc and XeLaTeX are available and otherwise recorded under
`skipped` in the manifest. `--check` validates sources and fails if any source
or output hash no longer matches the manifest, so re-render after source edits
instead of hand-editing output.

## Relation to the Template companion

The Template pipeline build (Pandoc, pandoc-crossref, XeLaTeX; Python 3.14.10
with `docxology/template` pinned at `87704fe`) is documented in
[../manuscript/README.md](../manuscript/README.md#build-the-template-reading-companion).
It reads the same `docs/manuscript/` sources and produces the PDF/HTML
companion; the offline script above is the lightweight reproducible check of
the same sources used in CI.
