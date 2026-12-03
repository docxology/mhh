# mhh repository guidance

[README.md](README.md) introduces the paired edition. [The manuscript guide](docs/manuscript/README.md) records build and edition provenance.

- `mhh/` contains Blake’s passages. `san/` contains Friedman’s corresponding commentaries. Keep the ten numbered filename pairs aligned across the two directories and the renderer.
- Maintain author, title, and publication references in `config.yaml`. The DOI is a reference to the preserved Zenodo edition. Fresh build outputs have their own byte identity.
- Treat both tracked PDFs as historical artifacts. Verify the October 1 file against the v2 deposit before changing any published-edition metadata. [Zenodo v2](https://doi.org/10.5281/zenodo.17243488)
- Run `make check`, `make render-md`, and `make render` after changes to the sources, renderer, or publication metadata. `make clean` removes the generated pair under `BUILD_DIR`, which defaults to `build/`.
- Use the frozen Python dependency lock and the documented local fonts for PDF checks. Keep WeasyPrint on 66.x unless a deliberate edition update includes visual qualification.
- Keep scholarly background, edition verification, and reproduction instructions under [docs/](docs/README.md).
