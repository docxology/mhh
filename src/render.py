#!/usr/bin/env python3
"""
SAN Render Module
Combines numbered poem sections with corresponding SAN modules
"""

import yaml
from pathlib import Path
import markdown
from datetime import datetime

try:
    from weasyprint import HTML
    from weasyprint.text.fonts import FontConfiguration
    WEASYPRINT_AVAILABLE = True
except (ImportError, OSError):
    # OSError: WeasyPrint's Pango/Cairo system libraries are missing.
    # Markdown rendering does not need them, so degrade instead of failing.
    WEASYPRINT_AVAILABLE = False

class SANRenderer:
    def __init__(self, project_root: Path = None):
        if project_root is None:
            project_root = Path(__file__).parent.parent

        self.project_root = project_root
        self.mhh_dir = project_root / "mhh"
        self.san_dir = project_root / "san"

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
        """Load configuration from config.yaml file."""
        config_file = self.project_root / "config.yaml"
        if config_file.exists():
            with open(config_file, 'r', encoding='utf-8') as f:
                return yaml.safe_load(f)
        else:
            # Return default config (mirrors config.yaml) if file doesn't exist
            return {
                'author': {
                    'name': 'Daniel Ari Friedman',
                    'orcid': '0000-0001-6232-9096',
                    'email': 'daniel@activeinference.institute'
                },
                'publication': {
                    'doi': 'https://doi.org/10.5281/zenodo.17235138',
                    'github_url': 'https://github.com/docxology',
                    'date': datetime.now().strftime('%Y-%m-%d')
                },
                'project': {
                    'title': 'Synthesis of Agent and Niche: The Marriage of Heaven and Hell',
                    'subtitle': 'A Dialogue Between William Blake\'s Vision and Contemporary Ecological Psychology'
                }
            }

    def load_mhh_section(self, section_num: str) -> str:
        """Load a numbered MHH poem section."""
        section_file = self.mhh_dir / f"{section_num}_{self.section_mapping[section_num]}.md"
        if section_file.exists():
            with open(section_file, 'r', encoding='utf-8') as f:
                return f.read()
        return ""

    def load_san_module(self, section_num: str) -> str:
        """Load a SAN module."""
        module_file = self.san_dir / f"{section_num}_{self.section_mapping[section_num]}.md"
        if module_file.exists():
            with open(module_file, 'r', encoding='utf-8') as f:
                return f.read()
        return ""

    def create_html_content(self) -> str:
        """Create the HTML content directly."""
        html_parts = []

        # Title and introduction
        html_parts.append('<h1>Synthesis of Agent and Niche</h1>')
        html_parts.append('<h2>The Marriage of Heaven and Hell</h2>')
        html_parts.append('<p class="subtitle"><em>A dialogue between William Blake\'s revolutionary vision and esoteric ecological psychology</em></p>')
        html_parts.append('<p class="epistemic-status"><em>Epistemic status: Definitely Speculative & Claude 4.5-pilled</em></p>')

        # Front matter - placed after title to appear on page 1 below the title block
        html_parts.append('<div class="front-matter">')
        html_parts.append('<div class="front-matter-content">')
        html_parts.append(f'<p class="author"><strong>Author:</strong> {self.config["author"]["name"]}</p>')
        html_parts.append(f'<p class="orcid"><strong>ORCID:</strong> <a href="{self.config["author"]["orcid"]}">{self.config["author"]["orcid"]}</a></p>')
        html_parts.append(f'<p class="email"><strong>Email:</strong> <a href="mailto:{self.config["author"]["email"]}">{self.config["author"]["email"]}</a></p>')
        html_parts.append(f'<p class="doi"><strong>DOI:</strong> <a href="{self.config["publication"]["doi"]}">{self.config["publication"]["doi"]}</a></p>')
        html_parts.append(f'<p class="github"><strong>GitHub:</strong> <a href="{self.config["publication"]["github_url"]}">{self.config["publication"]["github_url"]}</a></p>')
        html_parts.append(f'<p class="date"><strong>Date:</strong> {self.config["publication"]["date"]}</p>')
        html_parts.append('</div>')
        html_parts.append('</div>')

        # Process each section
        for section_num, module_name in self.section_mapping.items():
            san_content = self.load_san_module(section_num)
            mhh_content = self.load_mhh_section(section_num)

            section_title = f"{section_num}: {module_name.replace('_', ' ').title()}"
            html_parts.append(f'<hr><h2 class="section-title">{section_title}</h2>')

            html_parts.append('<table class="section-container">')
            html_parts.append('<tr>')

            # SAN Column (Left)
            html_parts.append('<td class="san-column">')
            html_parts.append('<h3>Synthesis of Agent & Niche</h3>')

            if san_content:
                # Process SAN content as markdown and clean it up
                san_html = self.process_content_for_pdf(san_content, is_san_content=True)
                html_parts.append(san_html)

            html_parts.append('</td>')  # End SAN column

            # MHH Column (Right)
            html_parts.append('<td class="mhh-column">')
            html_parts.append('<h3>Marriage of Heaven & Hell</h3>')

            if mhh_content:
                # Process MHH content as markdown and clean it up
                mhh_html = self.process_content_for_pdf(mhh_content, is_san_content=False)
                html_parts.append(mhh_html)

            html_parts.append('</td>')  # End MHH column
            html_parts.append('</tr>')
            html_parts.append('</table>')  # End section container

        return '\n'.join(html_parts)

    def process_content_for_pdf(self, content: str, is_san_content: bool = False) -> str:
        """Process markdown content for PDF rendering."""
        # Clean up markdown headers that would show as literal # symbols
        lines = content.split('\n')
        cleaned_lines = []

        # Key quotes list removed - no highlighting needed

        for i, line in enumerate(lines):
            # Remove markdown headers (#) and convert to clean text
            if line.startswith('# '):
                line = f'<strong>{line[2:].strip()}</strong>'
            elif line.startswith('## '):
                line = f'<em>{line[3:].strip()}</em>'
            elif line.startswith('### '):
                line = f'<strong>{line[4:].strip()}</strong>'
            elif line.startswith('> '):
                line = f'<blockquote>{line[2:].strip()}</blockquote>'
            elif line.strip() == '---':
                continue  # Remove horizontal rules
            elif line.strip() == '':
                line = '</p><p>'  # Convert empty lines to paragraph breaks
            elif line.startswith('*') and line.endswith('*'):
                line = f'<em>{line[1:-1]}</em>'
            elif line.startswith('**') and line.endswith('**'):
                line = f'<strong>{line[2:-2]}</strong>'
            elif line.startswith('_') and line.endswith('_'):
                line = f'<em>{line[1:-1]}</em>'
            elif line.startswith('__') and line.endswith('__'):
                line = f'<strong>{line[2:-2]}</strong>'
            else:
                # No highlighting applied
                pass

            if line and line != '</p><p>':
                cleaned_lines.append(line)

        # Wrap in paragraph tags and convert to HTML
        if cleaned_lines:
            content = '<p>' + '</p><p>'.join(cleaned_lines) + '</p>'
            # Convert to proper HTML using markdown
            content = markdown.markdown(content, extensions=['extra'])
        else:
            content = '<p></p>'

        return content

    def render_pdf(self, output_file: str = "san_complete.pdf", high_quality: bool = True):
        """Render the combined content to PDF with enhanced quality settings.
        
        Args:
            output_file: Path to output PDF file
            high_quality: If True, use 300 DPI resolution for print quality (default: True)
        """
        if not WEASYPRINT_AVAILABLE:
            raise ImportError("WeasyPrint is required for PDF rendering. Install project dependencies with: uv sync")

        # Get HTML content directly
        html_content = self.create_html_content()

        # Add HTML wrapper with styling
        full_html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="utf-8">
            <title>Synthesis of Agent and Niche</title>
            <style>
                @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,600;1,400&family=Crimson+Text:ital@0;1&display=swap');
                
                body {{
                    font-family: 'Cormorant Garamond', 'Crimson Text', 'Palatino', 'Book Antiqua', serif;
                    line-height: 1.7;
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

                .epistemic-status {{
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

                .author, .orcid, .email, .doi, .github, .date {{
                    font-family: 'Crimson Text', serif;
                }}

                h1 {{
                    font-size: 36pt;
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
                    page-break-inside: avoid;
                    box-shadow: 0 2px 8px rgba(0,0,0,0.08);
                }}

                .section-container td {{
                    vertical-align: top;
                    padding: 1.5em;
                    width: 50%;
                }}

                .san-column {{
                    background: linear-gradient(135deg, #f8f9fa 0%, #f0f2f5 100%);
                    border-right: 2px dashed #000000;
                }}

                .san-column h3 {{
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

                .mhh-column h3 {{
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
                    line-height: 1.6;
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
                        break-inside: avoid;
                        box-shadow: none;
                    }}
                    .san-column, .mhh-column {{
                        page-break-inside: avoid;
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
        html_doc = HTML(string=full_html)
        
        # Use 300 DPI for high-quality print output (default is 96 DPI)
        dpi = 300 if high_quality else 96
        html_doc.write_pdf(
            output_file, 
            font_config=font_config,
            resolution=dpi,
            optimize_images=False,  # Preserve image quality
            uncompressed_pdf=False  # Keep file size reasonable while maintaining quality
        )

        quality_level = "high-quality (300 DPI)" if high_quality else "standard (96 DPI)"
        print(f"PDF rendered successfully at {quality_level}: {output_file}")

    def render_markdown(self, output_file: str = "san_complete.md"):
        """Render the combined content to a single markdown file."""
        # For markdown, we'll create a readable text version
        combined_parts = []

        # Title and introduction
        combined_parts.append("# Synthesis of Agent and Niche")
        combined_parts.append("## The Marriage of Heaven and Hell")
        combined_parts.append("")
        combined_parts.append("*A dialogue between William Blake's vision and contemporary ecological psychology*")
        combined_parts.append("")
        combined_parts.append("*Epistemic status: Definitely Speculative & Claude 4.5-pilled*")
        combined_parts.append("")

        # Process each section
        for section_num, module_name in self.section_mapping.items():
            san_content = self.load_san_module(section_num)
            mhh_content = self.load_mhh_section(section_num)

            section_title = f"## {section_num}: {module_name.replace('_', ' ').title()}"
            combined_parts.append("---")
            combined_parts.append("")
            combined_parts.append(section_title)
            combined_parts.append("")

            # SAN Column
            combined_parts.append("### Synthesis of Agent & Niche")
            combined_parts.append("")
            if san_content:
                combined_parts.append(san_content)
            combined_parts.append("")

            # MHH Column
            combined_parts.append("### Original Poem Section")
            combined_parts.append("")
            if mhh_content:
                combined_parts.append(mhh_content)
            combined_parts.append("")

        combined_content = '\n'.join(combined_parts)

        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(combined_content)

        print(f"Markdown rendered successfully: {output_file}")

def main():
    import argparse

    parser = argparse.ArgumentParser(description='Render SAN document')
    parser.add_argument('--output', '-o', default=None,
                       help='Output file path (auto-generated if not specified)')
    parser.add_argument('--format', '-f', choices=['pdf', 'md'], default='pdf',
                       help='Output format')
    parser.add_argument('--project-root', '-r', default=None,
                       help='Project root directory')

    args = parser.parse_args()

    # Set default output based on format
    if args.output is None:
        args.output = 'san_complete.pdf' if args.format == 'pdf' else 'san_complete.md'

    renderer = SANRenderer(args.project_root)

    if args.format == 'pdf':
        renderer.render_pdf(args.output)
    else:
        renderer.render_markdown(args.output)

if __name__ == "__main__":
    main()
