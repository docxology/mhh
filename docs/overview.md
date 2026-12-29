# Repository overview

*Synthesis of Agent and Niche: The Marriage of Heaven and Hell* sets a speculative contemporary commentary alongside Blake’s work. The pairing makes it possible to consult a section of the poem while reading the corresponding interpretation. [Abstract](../ABSTRACT.md) · [Reading guide](manuscript/reading-guide.md)

## Layout

| Path | Purpose |
| --- | --- |
| [`mhh/`](../mhh/) | Ten numbered Blake texts, from Argument to Chorus. |
| [`san/`](../san/) | Ten corresponding *Synthesis of Agent and Niche* modules. |
| [`config.yaml`](../config.yaml) | Front matter and the related published edition. |
| [`src/render.py`](../src/render.py) | Native Markdown and WeasyPrint PDF renderer. |
| [`src/san/__init__.py`](../src/san/__init__.py) | Package version marker (`__version__ = "2026.12.29"`). |
| [`scripts/`](../scripts/) | Version, API-doc, and manuscript validation/rendering scripts. |
| [`docs/`](README.md) | Standard, guides, verification, provenance, API reference, and reading-companion sources. |
| [`Makefile`](../Makefile) | Local build, testing, checking, and cleanup commands. |
| [`SAN_DAF_10-01-2025.pdf`](../SAN_DAF_10-01-2025.pdf) and [`san_complete.pdf`](../san_complete.pdf) | Byte-identical retained copies of the v2 deposit. |
| `build/` | Default destination for newly generated review outputs. |

## Install

Use Python 3.15 as selected by [`.python-version`](../.python-version). The [project metadata](../pyproject.toml) declares Python 3.11 and later. Install the locked dependencies with [uv](https://docs.astral.sh/uv/).

```sh
uv sync --locked --no-install-project
```

The PDF path also needs WeasyPrint’s native libraries and local fonts. [Font and rendering setup](manuscript/README.md#install-the-rendering-environment)

## Render

From the repository root:

```sh
make render-md
make render
```

The results are `build/san_complete.md` and `build/san_complete.pdf`. Use `BUILD_DIR` to choose a fresh destination for a particular review. `make clean` removes the generated files under the selected build directory.

## Verify

Run `make check` (or `make test`) for local source, CLI, and assembly tests. A fresh
`make render` and inspection of its PDF provide the separate native
facing-column check. The [manuscript guide](manuscript/README.md#check-the-edition)
explains how to record that result. Use the [provenance guide](provenance.md)
to verify the retained files against the published v2 edition.

Repository-standard verification commands, version/API/manuscript checks, and
expected results are in [verification.md](verification.md). The normative
docxology contract this repository follows is in
[repository-standard.md](repository-standard.md).
