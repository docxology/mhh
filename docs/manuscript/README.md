# Render and verify the paired manuscript

The native renderer pairs matching numbered sections from `mhh/` and `san/`. It writes the SAN module followed by Blake’s text in Markdown, and places the two texts side by side in landscape PDF. The retained v2 PDF is the October 1, 2025 deposit. A fresh build produces local review files. [Reading guide](reading-guide.md) · [Published editions and citation](../provenance.md)

## Install the rendering environment

Use the Python 3.15 line selected by [`.python-version`](../../.python-version). [Project metadata](../../pyproject.toml) declares Python 3.11 and later. From the root, install the exact dependencies in [`uv.lock`](../../uv.lock).

```sh
uv sync --locked --no-install-project
uv run --no-sync python --version
uv run --no-sync weasyprint --version
```

The native PDF path uses WeasyPrint 66 and its Pango and Fontconfig dependencies. The retained PDF embeds Cormorant Garamond and Crimson Text. Install those font families locally, then check the names and resolved file paths. A fallback family can still give `fc-match` a successful exit status. [WeasyPrint 66 setup](https://doc.courtbouillon.org/weasyprint/v66.0/first_steps.html) · [Cormorant Garamond source](https://github.com/google/fonts/tree/a20b18752460f9ad19b91d2cc17d0b4d39752b74/ofl/cormorantgaramond) · [Crimson Text source](https://github.com/google/fonts/tree/19cdcec59967f4aa6defb86bd0550dff1ac43abb/ofl/crimsontext)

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

1. Check that the Markdown contains each numbered pair 01–10 in order. Read the module and poem headings, including the ending Song of Liberty and Chorus.
2. Inspect the PDF’s page count, landscape geometry, and embedded fonts. Extract its text, then compare it with the assembled Markdown and the retained edition. Record the text-normalization rules used in the comparison. The retained v2 baseline is 46 landscape A4 pages.
3. Inspect the whole candidate. Pay particular attention to the front matter, pair transitions, long paragraphs, typography, and the final Chorus. Record actual differences to the baseline along with the exact source revision and artifact hashes.
4. Verify the retained copies against the published digest. Qualification of a candidate is a local review result. Any later use of the Docxology Template should demonstrate that the paired reading order, column alignment and provenance survive in its PDF and web editions.

```sh
git rev-parse HEAD
pdfinfo "$edition/san_complete.pdf"
pdffonts "$edition/san_complete.pdf"
pdftotext -layout "$edition/san_complete.pdf" "$edition/san_complete.txt"
```

[Verify published files](../provenance.md#verify-the-retained-v2) · [Documentation index](../README.md)
