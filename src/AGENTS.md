# `src/` — one renderer, called through the Makefile

- This directory holds exactly one file, `render.py` (552 lines), and **no `__init__.py`**: nothing imports
  `src`, and nothing should. It is a script entry point, and the Makefile is how it is invoked.
- **Call it through the Makefile rather than by hand.** `make render` runs
  `uv run python3 src/render.py --format pdf --output san_complete.pdf` and `make render-md` runs
  `uv run python3 src/render.py --format md`; `make clean` removes both outputs. A third invocation typed by
  hand is how the documented paths drift apart.
- What it does: it reads `config.yaml` for the front matter, pairs each numbered poem section in `mhh/` with
  the SAN module carrying the same number in `san/`, and renders the result to PDF or to Markdown. The
  pairing is by section, so a section present on one side only is a source question before it is a code
  question — look in both directories first.
- **The PDF path degrades instead of failing.** `weasyprint` is imported inside a `try` that catches both
  `ImportError` and `OSError` (its Pango/Cairo system libraries), sets `WEASYPRINT_AVAILABLE`, and lets the
  Markdown path continue. So "no PDF came out" can be a missing system library rather than a defect in this
  file, and `make render-md` is the check that tells the two apart.
- **One output is committed and one is not, and the committed one is deleted by `make clean`.**
  `san_complete.pdf` is tracked — it is the deliverable this repository exists to produce, and a render that
  changes it is the change under review. `san_complete.md` is generated and untracked. Because `make clean`
  removes both, **a clean run leaves ` D san_complete.pdf` in `git status`**: restore it with
  `git checkout -- san_complete.pdf` instead of committing the deletion, and never hand-edit the PDF.
- `uv.lock` is tracked too, so a `uv run` that re-resolves rewrites it; restore it unless the change really
  is about dependencies.
- There is no test suite and no CI, so the loop is `make install`, `make render` or `make render-md`, read the
  result, `make clean`. An edit here is checked by a render somebody read, and a report should name the
  format that was rendered.
