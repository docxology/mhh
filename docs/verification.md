# Verification — mhh

Run from a clean checkout with uv and Python 3.11+:

```bash
uv sync --locked --no-install-project
uv run --no-sync python -m unittest discover -s tests -v
make render-md
```

PDF rendering additionally needs WeasyPrint system libraries and the two local font families documented in `docs/manuscript/README.md`; CI runs the renderer tests and Markdown edition.

| Surface | Verified by |
| --- | --- |
| Tests | `uv run --no-sync python -m unittest discover -s tests -v` (also `make check`) |
| Markdown edition | `make render-md` writes `build/san_complete.md` |
| Manuscript | `docs/manuscript/config.yaml` lists the six `reader/` sections; all placeholder-free |
| Versioning | `0.1.0` in `pyproject.toml`, `CITATION.cff` (software), and `CHANGELOG.md` |

## Expected results

Renderer tests pass, the Markdown render succeeds, and `check_compliance.py --root .` reports all required checks passed.
