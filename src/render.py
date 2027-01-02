#!/usr/bin/env python3
"""
Paired-edition renderer for Synthesis of Agent and Niche.

Combines numbered Blake (*The Marriage of Heaven and Hell*) poem sections in
``mhh/`` with corresponding SAN commentary modules in ``san/`` into Markdown
or a facing-column landscape PDF.
"""

from datetime import date
from html import escape
from pathlib import Path
from urllib.parse import unquote, urlparse

import markdown
import yaml

try:
    from weasyprint import HTML
    from weasyprint.text.fonts import FontConfiguration
    from weasyprint.urls import default_url_fetcher
    WEASYPRINT_AVAILABLE = True
except (ImportError, OSError):
    # OSError: WeasyPrint's Pango/Cairo system libraries are missing.
    # Markdown rendering does not need them, so degrade instead of failing.
    WEASYPRINT_AVAILABLE = False
    default_url_fetcher = None

# WeasyPrint 66 hands EPS/PostScript files to Ghostscript. The edition sources
# never reference such files, so refuse them along with every non-local scheme.
BLOCKED_RESOURCE_SUFFIXES = frozenset({".eps", ".epsf", ".epsi", ".ps"})

class SANRenderer:
    """Load edition configuration and render numbered poem/commentary pairs."""

    def __init__(self, project_root: Path | str | None = None):
        """Initialize the renderer for *project_root* and load edition config."""
        default_root = Path(__file__).resolve().parent.parent
        self.project_root = Path(project_root) if project_root is not None else default_root
        self.mhh_dir = self.project_root / "mhh"
        self.san_dir = self.project_root / "san"

        # Load configuration
        self.config = self.load_config()

        # Mapping of numbered sections
        self.section_mapping = {
            '01': 'argument',
            '02': 'voice_of_the_devil',
            '03': 'memorable_fancy_1',
            '04': 'proverbs_of_hell',
            '05': 'memorable_fancy_2',
            '06': 'memorable_fancy_3',
            '07': 'memorable_fancy_4',
            '08': 'memorable_fancy_5',
            '09': 'song_of_liberty',
            '10': 'chorus'
        }

    def load_config(self) -> dict:
        """Load and validate the edition's front matter."""
        config_file = self.project_root / "config.yaml"
        try:
            config = yaml.safe_load(config_file.read_text(encoding="utf-8"))
        except FileNotFoundError as error:
            raise ValueError(f"Missing edition configuration: {config_file}") from error
        except UnicodeDecodeError as error:
            raise ValueError(f"Invalid UTF-8 in {config_file}: {error}") from error
        except yaml.YAMLError as error:
            raise ValueError(f"Invalid YAML in {config_file}: {error}") from error
        if not isinstance(config, dict):
            raise ValueError(f"Expected a configuration mapping in {config_file}")

        required = {
            "project": ("title", "subtitle"),
            "author": ("name", "orcid", "email"),
            "publication": ("github_url", "date"),
        }
        for group, fields in required.items():
            section = config.get(group)
            if not isinstance(section, dict):
                raise ValueError(f"Expected {group} mapping in {config_file}")
            for field in fields:
                value = section.get(field)
                if field == "date" and isinstance(value, date):
                    section[field] = value.isoformat()
                elif not isinstance(value, str) or not value.strip():
                    raise ValueError(f"Expected nonempty {group}.{field} in {config_file}")

        optional = {"project": ("edition", "status"), "publication": ("related_doi", "doi")}
        for group, fields in optional.items():
            for field in fields:
                value = config[group].get(field)
                if value is not None and (not isinstance(value, str) or not value.strip()):
                    raise ValueError(f"Expected nonempty {group}.{field} in {config_file}")
        return config

    def load_mhh_section(self, section_num: str) -> str:
        """Load a numbered MHH poem section."""
        return self.load_numbered_source(self.mhh_dir, section_num)

    def load_san_module(self, section_num: str) -> str:
        """Load a SAN module."""
        return self.load_numbered_source(self.san_dir, section_num)

    def load_numbered_source(self, directory: Path, section_num: str) -> str:
        """Read a non-empty UTF-8 numbered source file from *directory*."""
        source = directory / f"{section_num}_{self.section_mapping[section_num]}.md"
        try:
            content = source.read_text(encoding="utf-8")
        except FileNotFoundError as error:
            raise ValueError(f"Missing numbered source: {source}") from error
        except UnicodeDecodeError as error:
            raise ValueError(f"Invalid UTF-8 in {source}: {error}") from error
        if not content.strip():
            raise ValueError(f"Blank numbered source: {source}")
        return content

    def paired_sections(self):
        """Yield title, SAN commentary, and Blake passage for sections 01–10."""
        for section_num, module_name in self.section_mapping.items():
            title = f"{section_num}: {module_name.replace('_', ' ').title()}"
            yield title, self.load_san_module(section_num), self.load_mhh_section(section_num)

    def front_matter(self):
        """Return label, value, and link triples for the edition front matter."""
        author = self.config["author"]
        publication = self.config["publication"]
        orcid = author["orcid"]
        orcid_url = orcid if orcid.startswith("https://orcid.org/") else f"https://orcid.org/{orcid}"
        fields = [
            ("Author", author["name"], None),
            ("ORCID", orcid, orcid_url),
            ("Email", author["email"], f"mailto:{author['email']}"),
            ("GitHub", publication["github_url"], publication["github_url"]),
        ]
        related_doi = publication.get("related_doi", publication.get("doi"))
        if related_doi:
            target = related_doi if related_doi.startswith("https://doi.org/") else f"https://doi.org/{related_doi}"
            fields.append(("Published reference", related_doi, target))
            fields.append(("Published reference date", publication["date"], None))
        else:
            fields.append(("Date", publication["date"], None))
        return fields

    def create_html_content(self) -> str:
        """Create the HTML content directly."""
        project = self.config["project"]
        html_parts = [
            f'<h1 class="document-title">{escape(project["title"])}</h1>',
            f'<p class="subtitle">{escape(project["subtitle"])}</p>',
        ]
        if project.get("edition"):
            html_parts.append(f'<p class="edition">{escape(project["edition"])}</p>')
        status = project.get("status") or "Speculative comparative reading."
        html_parts.append(f'<p class="epistemic-status">{escape(status)}</p>')

        # Front matter - placed after title to appear on page 1 below the title block
        html_parts.append('<div class="front-matter">')
        html_parts.append('<div class="front-matter-content">')
        for label, value, href in self.front_matter():
            content = escape(value)
            if href:
                content = f'<a href="{escape(href)}">{content}</a>'
            html_parts.append(f'<p><strong>{label}:</strong> {content}</p>')
        html_parts.append('</div>')
        html_parts.append('</div>')

        # Process each section
        for section_title, san_content, mhh_content in self.paired_sections():
            html_parts.append(f'<h2 class="section-title">{section_title}</h2>')

            html_parts.append('<table class="section-container">')
            html_parts.append('<tr>')

            # SAN Column (Left)
            html_parts.append('<td class="san-column">')
            html_parts.append('<h3 class="column-title">Synthesis of Agent &amp; Niche</h3>')
            html_parts.append(self.process_content_for_pdf(san_content, is_san_content=True))

            html_parts.append('</td>')  # End SAN column

            # MHH Column (Right)
            html_parts.append('<td class="mhh-column">')
            html_parts.append('<h3 class="column-title">Marriage of Heaven &amp; Hell</h3>')
            html_parts.append(self.process_content_for_pdf(mhh_content))

            html_parts.append('</td>')  # End MHH column
            html_parts.append('</tr>')
            html_parts.append('</table>')  # End section container

        return '\n'.join(html_parts)

    def process_content_for_pdf(self, content: str, is_san_content: bool = False) -> str:
        """Render Markdown blocks and keep each verse line in the poem column."""
        extensions = ["extra"] if is_san_content else ["extra", "nl2br"]
        converter = markdown.Markdown(extensions=extensions)
        # Literal HTML must not alter the markup around the paired sections.
        converter.preprocessors.deregister("html_block")
        converter.inlinePatterns.deregister("html")
        return converter.convert(content)

    def check_resource_url(self, url: str) -> None:
        """Reject resource references that leave the trusted local input set."""
        parsed = urlparse(url)
        scheme = parsed.scheme.lower()
        if scheme not in ("", "file") or parsed.netloc not in ("", "localhost"):
            raise ValueError(f"Blocked non-local resource reference: {url}")
        raw_path = unquote(
            parsed.path if scheme == "file" else url.split("#", 1)[0].split("?", 1)[0]
        )
        if Path(raw_path).suffix.lower() in BLOCKED_RESOURCE_SUFFIXES:
            raise ValueError(f"Blocked PostScript/EPS resource reference: {url}")
        candidate = Path(raw_path)
        if not candidate.is_absolute():
            candidate = self.project_root / candidate
        try:
            candidate.resolve().relative_to(self.project_root.resolve())
        except ValueError as error:
            raise ValueError(
                f"Blocked resource reference outside the project root: {url}"
            ) from error

    def fetch_resource(self, url: str, timeout: int = 10, ssl_context=None, http_headers=None):
        """Fetch only local, non-PostScript resources for WeasyPrint."""
        self.check_resource_url(url)
        if default_url_fetcher is None:
            raise ImportError("PDF rendering requires WeasyPrint's URL fetcher.")
        return default_url_fetcher(
            url, timeout=timeout, ssl_context=ssl_context, http_headers=http_headers
        )

    def render_pdf(self, output_file: str | Path | None = None, high_quality: bool = True):
        """Render the combined content to PDF.

        Args:
            output_file: Path to the output PDF. Defaults to
                build/san_complete.pdf under the project root.
            high_quality: If True, cap embedded-image resolution at 300 DPI;
                False selects 96 DPI.
        """
        if output_file is None:
            output_file = self.project_root / "build" / "san_complete.pdf"

        if not WEASYPRINT_AVAILABLE:
            raise ImportError(
                "PDF rendering requires WeasyPrint and its Pango/Cairo libraries. "
                "Install the system libraries and run uv sync, or use --format md."
            )

        output_path = Path(output_file)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        # Get HTML content directly
        html_content = self.create_html_content()

        # Add HTML wrapper with styling
        title = escape(self.config["project"]["title"])
        author = escape(self.config["author"]["name"])
        full_html = f"""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="utf-8">
            <meta name="author" content="{author}">
            <title>{title}</title>
            <style>
                body {{
                    font-family: 'Cormorant Garamond', 'Crimson Text', 'Noto Serif', 'DejaVu Serif', serif;
                    line-height: 1.62;
                    margin: 1cm;
                    color: #1a1a1a;
                    font-size: 12pt;
                    background: linear-gradient(to bottom, #fafafa 0%, #f5f5f5 100%);
                    text-rendering: optimizeLegibility;
                    -webkit-font-smoothing: antialiased;
                    -moz-osx-font-smoothing: grayscale;
                }}

                .subtitle {{
                    font-size: 16pt;
                    color: #555;
                    margin-bottom: 1em;
                    text-align: center;
                    font-style: italic;
                    letter-spacing: 0.5pt;
                }}

                .edition, .epistemic-status {{
                    font-size: 12pt;
                    color: #777;
                    margin-bottom: 1.5em;
                    text-align: center;
                    font-style: italic;
                    letter-spacing: 0.3pt;
                }}

                /* Front matter styling */
                .front-matter {{
                    margin: 0.5em 0 2em 0;
                    padding: 1em;
                    background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
                    border: 1px solid #dee2e6;
                    border-radius: 8px;
                    page-break-before: avoid;
                    page-break-after: avoid;
                }}

                .front-matter-content {{
                    display: grid;
                    grid-template-columns: 1fr 1fr;
                    gap: 1em;
                    font-size: 10pt;
                    line-height: 1.5;
                }}

                .front-matter p {{
                    margin: 0.3em 0;
                    padding: 0;
                }}

                .front-matter a {{
                    color: #495057;
                    text-decoration: none;
                }}

                .front-matter a:hover {{
                    text-decoration: underline;
                }}

                .document-title {{
                    font-size: 31pt;
                    line-height: 1.3;
                    color: #1a1a1a;
                    text-align: center;
                    margin-top: 0;
                    margin-bottom: 0.3em;
                    font-weight: 600;
                    letter-spacing: 1pt;
                    text-transform: uppercase;
                    border-bottom: 1px solid #666;
                    padding-bottom: 0.5em;
                    page-break-after: avoid;
                }}

                h2 {{
                    font-size: 20pt;
                    color: #2c2c2c;
                    margin-top: 0.8em;
                    margin-bottom: 1.2em;
                    page-break-after: avoid;
                    font-weight: 600;
                }}

                h2.section-title {{
                    text-align: center;
                    color: #1a1a1a;
                    font-size: 18pt;
                    margin-top: 0;
                    margin-bottom: 1em;
                    font-variant: small-caps;
                    letter-spacing: 2pt;
                    border-bottom: 1px solid #999;
                    padding-bottom: 0.5em;
                    page-break-before: always;
                    page-break-after: avoid;
                }}

                h3 {{
                    font-size: 15pt;
                    margin-top: 1.8em;
                    margin-bottom: 1em;
                    font-weight: 600;
                    font-variant: small-caps;
                    letter-spacing: 0.5pt;
                }}

                hr {{
                    border: none;
                    height: 1px;
                    background: linear-gradient(to right, transparent, #999, transparent);
                    margin: 0.5em 0;
                    page-break-after: avoid;
                }}

                p {{
                    margin-bottom: 0.9em;
                    text-align: justify;
                    hyphens: auto;
                    -webkit-hyphens: auto;
                }}

                strong {{
                    font-weight: 600;
                    color: #1a1a1a;
                }}

                em {{
                    font-style: italic;
                    color: #444;
                }}

                blockquote {{
                    border-left: 3px solid #999;
                    padding-left: 1.5em;
                    margin: 1.5em 0;
                    font-style: italic;
                    color: #444;
                }}

                /* Two-column table layout with refined aesthetics */
                .section-container {{
                    width: 100%;
                    margin: 0.5em 0 2em 0;
                    border: 1px solid #ccc;
                    border-collapse: collapse;
                    box-shadow: 0 2px 8px rgba(0,0,0,0.08);
                }}

                .section-container td {{
                    vertical-align: top;
                    padding: 1.5em;
                    width: 50%;
                }}

                .section-container td h1, .section-container td h2,
                .section-container td h3, .section-container td h4 {{
                    font-size: 12pt;
                    line-height: 1.4;
                    margin: 0.9em 0 0.45em;
                    page-break-after: avoid;
                }}

                .section-container td h1, .section-container td h2 {{
                    font-size: 13pt;
                }}

                .san-column {{
                    background: linear-gradient(135deg, #f8f9fa 0%, #f0f2f5 100%);
                    border-right: 2px dashed #000000;
                }}

                .san-column .column-title {{
                    color: #1a1a1a;
                    border-bottom: 2px solid #2d7a8a;
                    padding-bottom: 0.5em;
                    margin-bottom: 1em;
                    font-size: 14pt;
                }}

                .san-column strong {{
                    color: #1a5568;
                }}

                .mhh-column {{
                    background: linear-gradient(135deg, #ffffff 0%, #fafafa 100%);
                }}

                .mhh-column .column-title {{
                    color: #1a1a1a;
                    border-bottom: 2px solid #b8860b;
                    padding-bottom: 0.5em;
                    margin-bottom: 1em;
                    font-size: 14pt;
                }}

                .mhh-column strong {{
                    color: #6b5416;
                }}

                /* Enhanced poetry formatting for MHH column */
                .mhh-column p {{
                    margin-bottom: 0.7em;
                    line-height: 1.55;
                }}

                .mhh-column em {{
                    color: #5a5a5a;
                }}

                /* Blake quote styling removed */

                /* Technical terms highlighting */
                .san-column p {{
                    position: relative;
                }}

                /* Page layout with refined margins */
                @page {{
                    size: A4 landscape;
                    margin: 1cm;
                }}

                /* Print-specific refinements */
                @media print {{
                    body {{
                        font-size: 11pt;
                        background: white;
                    }}
                    .section-container {{
                        box-shadow: none;
                    }}
                    
                    /* Enhanced print quality */
                    * {{
                        -webkit-print-color-adjust: exact;
                        print-color-adjust: exact;
                        color-adjust: exact;
                    }}
                }}
            </style>
        </head>
        <body>
            {html_content}
        </body>
        </html>
        """

        # Create PDF with enhanced quality settings
        font_config = FontConfiguration()
        html_doc = HTML(string=full_html, url_fetcher=self.fetch_resource)
        
        # WeasyPrint's `dpi` option caps embedded-image resolution
        # (the default is 96 DPI). Vector text is unaffected.
        dpi = 300 if high_quality else 96
        html_doc.write_pdf(
            output_path,
            font_config=font_config,
            dpi=dpi,
            optimize_images=False,  # Preserve image quality
            uncompressed_pdf=False  # Keep file size reasonable while maintaining quality
        )

        quality_level = "high-quality (300 DPI)" if high_quality else "standard (96 DPI)"
        print(f"PDF rendered successfully at {quality_level}: {output_path}")

    def render_markdown(self, output_file: str = "san_complete.md"):
        """Render the combined content to a single markdown file."""
        project = self.config["project"]
        status = project.get("status") or "Speculative comparative reading."
        combined_parts = [f"# {project['title']}", project["subtitle"]]
        if project.get("edition"):
            combined_parts.append(project["edition"])
        combined_parts.append(status)

        for label, value, href in self.front_matter():
            if href:
                value = f"[{value}](<{href}>)"
            combined_parts.append(f"**{label}:** {value}")

        for title, san_content, mhh_content in self.paired_sections():
            combined_parts.extend([
                "---",
                f"## {title}",
                "### Synthesis of Agent & Niche",
                san_content.rstrip('\n'),
                "### Original Poem Section",
                mhh_content.rstrip('\n'),
            ])

        Path(output_file).write_text('\n\n'.join(combined_parts) + '\n', encoding="utf-8")

        print(f"Markdown rendered successfully: {output_file}")

def main(argv=None):
    """Parse CLI options and render the requested edition format."""
    import argparse

    parser = argparse.ArgumentParser(description='Render SAN document')
    parser.add_argument('--output', '-o', default=None,
                       help='Output file path (auto-generated if not specified)')
    parser.add_argument('--format', '-f', choices=['pdf', 'md'], default='pdf',
                       help='Output format')
    parser.add_argument('--project-root', '-r', type=Path,
                       help='Project root directory')

    args = parser.parse_args(argv)

    try:
        renderer = SANRenderer(args.project_root)
        if args.output is None and args.format == "md":
            args.output = "san_complete.md"
        if args.output is None:
            directory = renderer.project_root / 'build'
            directory.mkdir(exist_ok=True)
            args.output = directory / f'san_complete.{args.format}'
        if args.format == 'pdf':
            renderer.render_pdf(args.output)
        else:
            renderer.render_markdown(args.output)
    except (ImportError, OSError, ValueError) as error:
        parser.exit(1, f"Render failed: {error}\n")

if __name__ == "__main__":
    main()
