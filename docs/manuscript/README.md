# Render and verify the paired manuscript

The native renderer pairs matching numbered sections from `mhh/` and `san/`. It writes the SAN module followed by Blake’s text in Markdown, and places the two texts side by side in landscape PDF. The retained v2 PDF is the October 1, 2025 deposit. A fresh build produces local review files. [Reading guide](reading-guide.md) · [Published editions and citation](../provenance.md)

## Install the rendering environment

Use the Python 3.15 line selected by [`.python-version`](../../.python-version). [Project metadata](../../pyproject.toml) declares Python 3.11 and later. From the root, install the exact dependencies in [`uv.lock`](../../uv.lock).

```sh
uv sync --locked --no-install-project
uv run --no-sync python --version
uv run --no-sync weasyprint --version
```

The native PDF path uses WeasyPrint 66 and its Pango and Fontconfig dependencies. WeasyPrint 66 is pinned deliberately: the retained PDF was produced with it, and 70 changes the layout. Because 66.x has published SSRF and EPS/PostScript advisories, the renderer blocks non-local resource URLs and PostScript files and only fetches local resources under the project root; see [the resource policy](../api/README.md#resource-policy-and-trusted-inputs). The retained PDF embeds Cormorant Garamond and Crimson Text. Install those font families locally, then check the names and resolved file paths. A fallback family can still give `fc-match` a successful exit status. [WeasyPrint 66 setup](https://doc.courtbouillon.org/weasyprint/v66.0/first_steps.html) · [Cormorant Garamond source](https://github.com/google/fonts/tree/a20b18752460f9ad19b91d2cc17d0b4d39752b74/ofl/cormorantgaramond) · [Crimson Text source](https://github.com/google/fonts/tree/19cdcec59967f4aa6defb86bd0550dff1ac43abb/ofl/crimsontext)

```sh
fc-match -f '%{family}\t%{file}\n' 'Cormorant Garamond'
fc-match -f '%{family}\t%{file}\n' 'Crimson Text'
```

Run the render with outbound networking blocked after provisioning dependencies and fonts. Retain the Fontconfig results, font file SHA-256 hashes, interpreter and renderer versions with the comparison.

## Build a review candidate

Choose a fresh output directory outside the tracked artifact paths. From the repository root:

```sh
export SOURCE_DATE_EPOCH=$(git show -s --format=%ct HEAD)
export PYTHONHASHSEED=0
edition=$(mktemp -d)
make BUILD_DIR="$edition" render-md
make BUILD_DIR="$edition" render
make BUILD_DIR="$edition" check
sha256sum "$edition/san_complete.md" "$edition/san_complete.pdf"
```

The exported controls stabilize repeated font subsetting and PDF generation in the same pinned runtime. The Markdown path exercises assembly without a PDF rendering requirement. A separate successful PDF build verifies the native PDF path. Both generated files are candidates for review. Keep the two tracked v2 copies unchanged.

## Check the edition

`make check` runs the [native unittest suite](../../tests/test_render.py).
It verifies input errors, pairing, front matter, HTML conversion, and
Markdown output. The default PDF destination and missing-WeasyPrint
cases simulate those branches without writing a real PDF. Use
`make render` with the documented libraries and fonts for actual native PDF
production. The pinned Template reader below is a separate build.

1. Check that the Markdown contains each numbered pair 01–10 in order. Read the module and poem headings, including the ending Song of Liberty and Chorus.
2. Inspect the PDF’s page count, landscape geometry, and embedded fonts. Extract its text, then compare it with the assembled Markdown and the retained edition. Record the text-normalization rules used in the comparison. The retained v2 baseline is 46 landscape A4 pages.
3. Inspect the whole candidate. Pay particular attention to the front matter, pair transitions, long paragraphs, typography, and the final Chorus. Record actual differences to the baseline along with the exact source revision and artifact hashes.
4. Verify the retained copies against the published digest. Qualification of a candidate is a local review result. The Template companion below follows the same sequence of pairs and links to the parallel-column edition for column comparison.

```sh
git rev-parse HEAD
pdfinfo "$edition/san_complete.pdf"
pdffonts "$edition/san_complete.pdf"
pdftotext -layout "$edition/san_complete.pdf" "$edition/san_complete.txt"
```

[Verify published files](../provenance.md#verify-the-retained-v2) · [Documentation index](../README.md)

## Validate and render the reading companion offline

The ordered `files` list in [config.yaml](config.yaml) points at the six
`reader/` sections that form the sequential companion. Validate the sources,
render deterministic Markdown/HTML with a SHA-256 manifest, and verify the
manifest from the repository root:

```sh
uv run --no-sync python scripts/render_manuscript.py --root . --validate-only
uv run --no-sync python scripts/render_manuscript.py --root . --formats md,html
uv run --no-sync python scripts/render_manuscript.py --root . --check
```

Outputs go to git-ignored `output/manuscript/`: `_combined_manuscript.md`,
`manuscript.html`, and `render_manifest.json`. PDF rendering is added when
Pandoc and XeLaTeX are available and is otherwise recorded under `skipped` in
the manifest. Do not hand-edit rendered output; fix the `reader/` sources and
re-render. The offline renderer consumes the same companion sources as the
Template pipeline below and is the manuscript gate run in CI.

## Build the Template reading companion

The sequential companion gives readers a close reading of all ten pairs, with a link to each Blake passage and its matching Friedman module. Browse the [companion sections](reader/README.md) or start with [How to read the edition](reader/01_edition.md). The [published PDF](https://doi.org/10.5281/zenodo.17243488) and the native render above present the facing columns.

Use [Docxology Template at `87704fe`](https://github.com/docxology/template/commit/87704feae0a4490ef7dad9c931d268e8c30273c2) with CPython 3.14.10 and its documented Pandoc, pandoc-crossref, and XeLaTeX toolchain. This is a separate environment from the native renderer’s Python 3.15. From the root of a committed MHH checkout, set `TEMPLATE_DIR` to a dedicated Template checkout and run:

```sh
(
  set -eu
  template_dir=$(cd "${TEMPLATE_DIR:?Set TEMPLATE_DIR to a Template checkout}" && pwd)
  git -C "$template_dir" switch --detach 87704feae0a4490ef7dad9c931d268e8c30273c2
  mkdir -p "$template_dir/projects/working"
  project_dir=$(mktemp -d "$template_dir/projects/working/mhh-XXXXXXXX")
  git worktree add --detach "$project_dir" HEAD

  export SOURCE_DATE_EPOCH
  SOURCE_DATE_EPOCH=$(git show -s --format=%ct HEAD)
  export TEMPLATE_DETERMINISTIC=1 TEMPLATE_SKIP_LINK_SYNC=1
  cd "$template_dir"
  uv sync --locked --python 3.14.10
  project="working/${project_dir##*/}"
  uv run --offline --no-sync python scripts/pipeline/stage_03_render.py --project "$project"
  uv run --offline --no-sync python scripts/pipeline/stage_04_validate.py --project "$project"
  printf 'Output directory\n%s\n' "$project_dir/output"
)
```

Open the combined PDF under `output/pdf/` and the HTML at `output/web/index.html`. Verify the sequence from Argument to Chorus, the bibliography, and the twenty links to paired source files. Use the dated archival PDF when citing the 2025 deposit.
