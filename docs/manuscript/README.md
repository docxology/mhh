# Manuscript scope

The native renderer pairs each poem section with its corresponding SAN module
and produces Markdown and a landscape PDF. The historical edition is retained
with its DOI. [Published edition](https://doi.org/10.5281/zenodo.17235138)

## Qualify a native candidate

Use Python 3.11 or later, the frozen dependency lock, and WeasyPrint's system
libraries. The historical PDF embeds Cormorant Garamond and Crimson Text.
Install those font families locally and check that Fontconfig resolves both
before making an offline comparison. Record the font sources and hashes with
the runtime. [Cormorant Garamond source](https://github.com/google/fonts/tree/a20b18752460f9ad19b91d2cc17d0b4d39752b74/ofl/cormorantgaramond) · [Crimson Text source](https://github.com/google/fonts/tree/19cdcec59967f4aa6defb86bd0550dff1ac43abb/ofl/crimsontext)

From the project root, generate both outputs in a fresh directory.

```bash
uv sync --locked --no-install-project
edition=$(mktemp -d)
uv run --no-sync python src/render.py --format md --output "$edition/san_complete.md"
uv run --no-sync python src/render.py --format pdf --output "$edition/san_complete.pdf"
sha256sum "$edition/san_complete.md" "$edition/san_complete.pdf"
```

Verify the complete ordered roster of poem and module pairs in the Markdown
and compare the PDF with the retained edition. Record the exact source
revision, runtime, page geometry, text extraction, and any visual differences.
Keep this evidence with the candidate for review before a replacement edition
or a Template migration.

[Documentation index](../README.md)
