# Synthesis of Agent and Niche: The Marriage of Heaven and Hell

Daniel Ari Friedman pairs ten passages from William Blake’s *The Marriage of Heaven and Hell* with ten contemporary commentaries on agency, embodiment, and the relation between an organism and its surroundings. The landscape PDF places the commentary on the left and Blake’s text on the right.

**Read the published edition.** Zenodo published the paired edition as *Synthesis of Agent and Niche*, version 2, on October 1, 2025. The dated PDF in this repository is byte-for-byte identical to that deposit. [Zenodo v2](https://doi.org/10.5281/zenodo.17243488) · [PDF](SAN_DAF_10-01-2025.pdf) · [Citation](CITATION.cff)

The repository software and documentation package version is `2026.12.29` (see [CHANGELOG.md](CHANGELOG.md) and [CITATION.cff](CITATION.cff)). That package version is distinct from the published Zenodo v2 edition dated October 1, 2025, which is recorded under `preferred-citation` in the citation metadata.

## Build from source

Install Python and `uv`, then run the commands below from the repository root. The PDF route also needs the WeasyPrint system libraries and two local font families. Verification output goes under `build/`. A direct PDF render also writes to `build/` by default.

```sh
make install
make check
make test
make render-md
make render
```

The renderer assembles each pair from matching numbered files in [`mhh/`](mhh) and [`san/`](san). The build guide explains how to set up the fonts and check a fresh PDF against the preserved edition. [Abstract](ABSTRACT.md) · [Build and provenance](docs/manuscript/README.md) · [Reading guide](docs/manuscript/reading-guide.md) · [Documentation](docs/README.md)

**Read the source companion.** Follow the ten pairs in order, then open each Blake passage and Friedman module from the close-reading notes. [Companion sections](docs/manuscript/reader/README.md) · [Build PDF and HTML](docs/manuscript/README.md#build-the-template-reading-companion)

## Repository standard and verification

Repository conventions, generated renderer interfaces, and reproducible checks live under [`docs/`](docs/):

- [Repository standard](docs/repository-standard.md) and [documentation index](docs/documentation-index.md)
- [Verification commands and expected results](docs/verification.md)
- [Getting started](docs/guides/getting-started.md) · [Testing](docs/guides/testing.md) · [Manuscript rendering](docs/guides/manuscript-rendering.md) · [Versioning and releases](docs/guides/versioning-and-releases.md)
- [Renderer interfaces](docs/api/README.md) and generated [API index](docs/api/index.md)
- [Contributing](CONTRIBUTING.md) and [repository guidance](AGENTS.md)

## Tests

Run the renderer test suite with `make test` (or `make check`; both sync the
locked dependencies and run `uv run --no-sync python -m unittest discover -s
tests -v`). CI in [`.github/workflows/check.yml`](.github/workflows/check.yml)
runs the tests, renders the Markdown edition, checks version consistency and
API-doc freshness, and validates/renders the reading-companion manuscript.
See [docs/verification.md](docs/verification.md) for the full command list and
expected results.

## License

The repository’s software, documentation, and commentary are licensed under [Apache License 2.0](LICENSE). The Blake transcriptions reproduce a public-domain work, and the retained PDFs are the v2 Zenodo deposit, which is also published under Apache-2.0. See [rights and font attribution](docs/provenance.md#rights-and-font-attribution).

## Citation

Use [CITATION.cff](CITATION.cff) for citation metadata. Cite the Zenodo v2 record ([DOI 10.5281/zenodo.17243488](https://doi.org/10.5281/zenodo.17243488), 2025-10-01) when referring to the published paired edition; the repository package metadata carries version `2026.12.29` for the software and documentation.
