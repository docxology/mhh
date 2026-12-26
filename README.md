# Synthesis of Agent and Niche: The Marriage of Heaven and Hell

Daniel Ari Friedman pairs ten passages from William Blake’s *The Marriage of Heaven and Hell* with ten contemporary commentaries on agency, embodiment, and the relation between an organism and its surroundings. The landscape PDF places the commentary on the left and Blake’s text on the right.

**Read the published edition.** Zenodo published the paired edition as *Synthesis of Agent and Niche*, version 2, on October 1, 2025. The dated PDF in this repository is byte-for-byte identical to that deposit. [Zenodo v2](https://doi.org/10.5281/zenodo.17243488) · [PDF](SAN_DAF_10-01-2025.pdf) · [Citation](CITATION.cff)

## Build from source

Install Python and `uv`, then run the commands below from the repository root. The PDF route also needs the WeasyPrint system libraries and two local font families. Verification output goes under `build/`. A direct PDF render also writes to `build/` by default.

```sh
make install
make check
make render-md
make render
```

The renderer assembles each pair from matching numbered files in [`mhh/`](mhh) and [`san/`](san). The build guide explains how to set up the fonts and check a fresh PDF against the preserved edition. [Abstract](ABSTRACT.md) · [Build and provenance](docs/manuscript/README.md) · [Reading guide](docs/manuscript/reading-guide.md) · [Documentation](docs/README.md)

**Read the source companion.** Follow the ten pairs in order, then open each Blake passage and Friedman module from the close-reading notes. [Companion sections](docs/manuscript/reader/README.md) · [Build PDF and HTML](docs/manuscript/README.md#build-the-template-reading-companion)

## License

The repository’s software, documentation, and commentary are licensed under [Apache License 2.0](LICENSE). The Blake transcriptions reproduce a public-domain work, and the retained PDFs are the v2 Zenodo deposit, which is also published under Apache-2.0. See [rights and font attribution](docs/provenance.md#rights-and-font-attribution).

## Tests

Run the renderer test suite with `make check` (which syncs locked dependencies and runs `uv run --no-sync python -m unittest discover -s tests -v`). CI in `.github/workflows/check.yml` runs the same checks and renders the Markdown edition.
