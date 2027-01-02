import contextlib
import importlib.util
import io
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import MagicMock, patch

import yaml


SCRIPT = Path(__file__).resolve().parents[1] / "src" / "render.py"
SPEC = importlib.util.spec_from_file_location("mhh_render", SCRIPT)
render = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(render)


class RenderTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.config = {
            "project": {
                "title": 'A < B & "The Poem"',
                "subtitle": "A comparative reading",
                "edition": "Rebuilt reading edition",
                "status": "Speculative commentary",
            },
            "author": {"name": "A & B", "orcid": "0000-0001-6232-9096", "email": "editor@example.org"},
            "publication": {
                "related_doi": "10.5281/zenodo.123",
                "doi": "https://doi.org/10.5281/zenodo.456",
                "github_url": "https://example.org/repo?x=1&y=2",
                "date": "2025-10-01",
            },
        }
        self.write_config()
        self.renderer = render.SANRenderer(self.root)
        for side in ("mhh", "san"):
            source_dir = self.root / side
            source_dir.mkdir()
            for number, name in self.renderer.section_mapping.items():
                (source_dir / f"{number}_{name}.md").write_text(f"{side} {number}\n", encoding="utf-8")

    def write_config(self):
        (self.root / "config.yaml").write_text(yaml.safe_dump(self.config), encoding="utf-8")

    def test_invalid_config_is_reported_explicitly(self):
        config_path = self.root / "config.yaml"
        config_path.unlink()
        with self.assertRaisesRegex(ValueError, "Missing edition configuration.*config.yaml"):
            render.SANRenderer(self.root)

        for source, message in (("", "configuration mapping"), ("project: [", "Invalid YAML")):
            with self.subTest(source=source):
                config_path.write_text(source, encoding="utf-8")
                with self.assertRaisesRegex(ValueError, message):
                    render.SANRenderer(self.root)

        self.config["project"]["title"] = "  "
        self.write_config()
        with self.assertRaisesRegex(ValueError, "project.title"):
            render.SANRenderer(self.root)

    def test_missing_or_blank_counterpart_does_not_replace_output(self):
        target = self.root / "edition.md"
        target.write_text("prior edition", encoding="utf-8")
        missing = self.root / "san" / "02_voice_of_the_devil.md"
        missing.unlink()
        with self.assertRaisesRegex(ValueError, "Missing numbered source.*san/02_voice_of_the_devil.md"):
            self.renderer.render_markdown(target)
        self.assertEqual(target.read_text(encoding="utf-8"), "prior edition")

        missing.write_text("SAN module", encoding="utf-8")
        blank = self.root / "mhh" / "10_chorus.md"
        blank.write_text("\n \t\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Blank numbered source.*mhh/10_chorus.md"):
            self.renderer.create_html_content()

    def test_metadata_and_related_publication_are_rendered_in_both_formats(self):
        html = self.renderer.create_html_content()
        for expected in (
            "A &lt; B &amp; &quot;The Poem&quot;", "A &amp; B", "Rebuilt reading edition",
            "Speculative commentary", "Published reference:", "Published reference date:",
            "href=\"https://doi.org/10.5281/zenodo.123\"", "href=\"https://orcid.org/0000-0001-6232-9096\"",
            "x=1&amp;y=2",
        ):
            self.assertIn(expected, html)
        self.assertNotIn("zenodo.456", html)

        output = self.root / "edition.md"
        with contextlib.redirect_stdout(io.StringIO()):
            self.renderer.render_markdown(output)
        combined = output.read_text(encoding="utf-8")
        self.assertIn("# A < B & \"The Poem\"", combined)
        self.assertIn("**Published reference:** [10.5281/zenodo.123](<https://doi.org/10.5281/zenodo.123>)", combined)
        self.assertIn("**Published reference date:** 2025-10-01", combined)

        self.config["publication"].pop("related_doi")
        self.write_config()
        old_html = render.SANRenderer(self.root).create_html_content()
        self.assertIn("Published reference:", old_html)
        self.assertIn('href="https://doi.org/10.5281/zenodo.456"', old_html)

    def test_pdf_content_preserves_blocks_and_verse_lines(self):
        source = "## Heading\n\n> A quotation\n> continues\n\n- One\n- **Two**\n\n```\n### literal\n```\n\n</td>"
        html = self.renderer.process_content_for_pdf(source, is_san_content=True)
        for expected in ("<h2>Heading</h2>", "<blockquote>", "<ul>", "<strong>Two</strong>",
                         "<pre><code>### literal", "&lt;/td&gt;"):
            self.assertIn(expected, html)
        self.assertNotIn("</td>", html)

        poem = self.renderer.process_content_for_pdf("First verse line\nSecond verse line\n\nNew stanza")
        self.assertIn("First verse line<br />\nSecond verse line", poem)
        self.assertIn("<p>New stanza</p>", poem)

    def test_cli_honors_project_root_from_another_directory(self):
        workdir = self.root / "workdir"
        workdir.mkdir()
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "--project-root", str(self.root), "--format", "md"],
            cwd=workdir, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        output = (workdir / "san_complete.md").read_text(encoding="utf-8")
        self.assertIn("## 10: Chorus", output)
        self.assertIn("mhh 10", output)

    def test_cli_names_invalid_utf8_input_and_preserves_output(self):
        target = self.root / "edition.md"
        target.write_bytes(b"prior edition")
        sources = (
            self.root / "config.yaml",
            self.root / "san" / "02_voice_of_the_devil.md",
        )
        for source in sources:
            with self.subTest(source=source.name):
                original = source.read_bytes()
                source.write_bytes(b"\xff")
                try:
                    result = subprocess.run(
                        [sys.executable, str(SCRIPT), "--project-root", str(self.root),
                         "--format", "md", "--output", str(target)],
                        cwd=self.root, capture_output=True, text=True, timeout=30,
                    )
                finally:
                    source.write_bytes(original)
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertIn(f"Invalid UTF-8 in {source}", result.stderr)
                self.assertEqual(target.read_bytes(), b"prior edition")

    def test_default_pdf_path_preserves_retained_edition(self):
        retained = self.root / "san_complete.pdf"
        retained.write_bytes(b"retained")
        with patch.object(render.SANRenderer, "render_pdf") as write_pdf:
            render.main(["--project-root", str(self.root)])
        write_pdf.assert_called_once_with(self.root / "build" / "san_complete.pdf")
        self.assertTrue((self.root / "build").is_dir())
        self.assertEqual(retained.read_bytes(), b"retained")

    def test_render_pdf_method_default_preserves_retained_edition(self):
        retained = self.root / "san_complete.pdf"
        retained.write_bytes(b"retained")
        document = MagicMock()
        with patch.object(render, "WEASYPRINT_AVAILABLE", True), \
                patch.object(render, "HTML", create=True) as html_class, \
                patch.object(render, "FontConfiguration", create=True), \
                contextlib.redirect_stdout(io.StringIO()):
            html_class.return_value = document
            self.renderer.render_pdf()
        target = document.write_pdf.call_args.args[0]
        self.assertEqual(Path(target), self.root / "build" / "san_complete.pdf")
        self.assertTrue((self.root / "build").is_dir())
        self.assertEqual(retained.read_bytes(), b"retained")

    def test_render_pdf_uses_weasyprint_dpi_option(self):
        for high_quality, expected_dpi in ((True, 300), (False, 96)):
            with self.subTest(high_quality=high_quality):
                document = MagicMock()
                with patch.object(render, "WEASYPRINT_AVAILABLE", True), \
                        patch.object(render, "HTML", create=True) as html_class, \
                        patch.object(render, "FontConfiguration", create=True), \
                        contextlib.redirect_stdout(io.StringIO()):
                    html_class.return_value = document
                    self.renderer.render_pdf(self.root / "edition.pdf", high_quality=high_quality)
                kwargs = document.write_pdf.call_args.kwargs
                self.assertEqual(kwargs["dpi"], expected_dpi)
                self.assertNotIn("resolution", kwargs)

    def test_render_pdf_blocks_remote_and_postscript_resources(self):
        document = MagicMock()
        with patch.object(render, "WEASYPRINT_AVAILABLE", True), \
                patch.object(render, "HTML", create=True) as html_class, \
                patch.object(render, "FontConfiguration", create=True), \
                patch.object(render, "default_url_fetcher", create=True) as fetcher, \
                contextlib.redirect_stdout(io.StringIO()):
            html_class.return_value = document
            self.renderer.render_pdf(self.root / "edition.pdf")

            url_fetcher = html_class.call_args.kwargs["url_fetcher"]
            blocked = (
                "https://example.org/tracker.png",
                "http://127.0.0.1:8000/private.png",
                "data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg'/>",
                "figure.eps",
                (self.root / "figures" / "plate.eps").as_uri(),
                (self.root / ".." / "outside.png").resolve().as_uri(),
            )
            for url in blocked:
                with self.subTest(url=url):
                    with self.assertRaisesRegex(ValueError, "Blocked"):
                        url_fetcher(url)
            fetcher.assert_not_called()

            local_figure = self.root / "figures" / "plate.png"
            local_figure.parent.mkdir(exist_ok=True)
            local_figure.write_bytes(b"")
            fetcher.return_value = {"string": b""}
            self.assertEqual(url_fetcher(local_figure.as_uri()), {"string": b""})
            url_fetcher("figures/plate.png")
            self.assertEqual(fetcher.call_count, 2)

    def test_missing_weasyprint_fails_pdf_but_allows_markdown(self):
        output = self.root / "edition.pdf"
        stderr = io.StringIO()
        with patch.object(render, "WEASYPRINT_AVAILABLE", False), contextlib.redirect_stderr(stderr):
            with self.assertRaises(SystemExit) as result:
                render.main(["--project-root", str(self.root), "--output", str(output)])
            self.assertEqual(result.exception.code, 1)
            self.assertIn("WeasyPrint", stderr.getvalue())
            self.assertFalse(output.exists())
            with contextlib.redirect_stdout(io.StringIO()):
                self.renderer.render_markdown(output.with_suffix(".md"))
            self.assertTrue(output.with_suffix(".md").is_file())


if __name__ == "__main__":
    unittest.main()
