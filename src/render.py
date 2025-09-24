#!/usr/bin/env python3
"""
SAN Render Module
Combines numbered poem sections with corresponding SAN modules
"""

import os
import re
from pathlib import Path
from typing import Dict, List
import markdown

try:
    from weasyprint import HTML, CSS
    from weasyprint.text.fonts import FontConfiguration
    WEASYPRINT_AVAILABLE = True
except ImportError:
    WEASYPRINT_AVAILABLE = False

class SANRenderer:
    def __init__(self, project_root: Path = None):
        if project_root is None:
            project_root = Path(__file__).parent.parent

        self.project_root = project_root
        self.mhh_dir = project_root / "mhh"
        self.san_dir = project_root / "san"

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
        html_parts.append('<p class="subtitle"><em>A dialogue between William Blake\'s revolutionary vision and contemporary ecological psychology</em></p>')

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

        # Define key Blake quotes to highlight in MHH content
        key_quotes = [
            "Without contraries is no progression. Attraction and repulsion, reason and energy, love and hate, are necessary to human existence.",
            "Energy is the only life, and is from the Body; and Reason is the bound or outward circumference of Energy.",
            "How do you know but every bird that cuts the airy way Is an immense world of delight, closed by your senses five?",
            "Enough! or Too much.",
            "All poets believe that it does, and in ages of imagination this firm persuasion removed mountains; but many are not capable of a firm persuasion of anything.",
            "In the fifth chamber were unnamed forms, which cast the metals into the expanse.",
            "But when he has done this, let him not say that he knows better than his master, for he only holds a candle in sunshine.",
            "The worship of God is, honouring His gifts in other men each according to his genius, and loving the greatest men best.",
            "The fire, the fire is falling!",
            "For everything that lives is holy."
        ]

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
                # Check if this line contains a key Blake quote and highlight it
                clean_line = line.strip()
                for quote in key_quotes:
                    if quote in clean_line:
                        line = f'<span class="blake-quote">{line}</span>'
                        break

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

    def render_pdf(self, output_file: str = "san_complete.pdf"):
        """Render the combined content to PDF."""
        if not WEASYPRINT_AVAILABLE:
            raise ImportError("WeasyPrint is required for PDF rendering. Install with: pip install weasyprint")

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
                body {{
                    font-family: 'Times New Roman', serif;
                    line-height: 1.6;
                    margin: 2cm;
                    color: #333;
                    font-size: 12pt;
                }}

                .subtitle {{
                    font-size: 18pt;
                    color: #666;
                    margin-bottom: 2em;
                    text-align: center;
                }}

                h1 {{
                    font-size: 40pt;
                    color: #2c3e50;
                    text-align: center;
                    margin-bottom: 0.5em;
                    border-bottom: 3px solid #3498db;
                    padding-bottom: 0.3em;
                }}

                h2 {{
                    font-size: 24pt;
                    color: #2c3e50;
                    margin-top: 2em;
                    margin-bottom: 1em;
                    page-break-after: avoid;
                }}

                h2.section-title {{
                    text-align: center;
                    color: #34495e;
                    font-size: 22pt;
                    margin-top: 1.5em;
                    margin-bottom: 1em;
                }}

                h3 {{
                    font-size: 18pt;
                    margin-top: 1.5em;
                    margin-bottom: 0.8em;
                    font-weight: bold;
                }}

                hr {{
                    border: none;
                    height: 2px;
                    background-color: #bdc3c7;
                    margin: 2em 0;
                    page-break-after: avoid;
                }}

                p {{
                    margin-bottom: 0.8em;
                    text-align: justify;
                }}

                strong {{
                    font-weight: bold;
                    color: #2c3e50;
                }}

                em {{
                    font-style: italic;
                    color: #555;
                }}

                blockquote {{
                    border-left: 4px solid #95a5a6;
                    padding-left: 1em;
                    margin: 1em 0;
                    font-style: italic;
                    color: #555;
                    background-color: #ecf0f1;
                    padding: 1em;
                    border-radius: 4px;
                }}

                /* Two-column table layout */
                .section-container {{
                    width: 100%;
                    margin: 1.5em 0;
                    border: 1px solid #bdc3c7;
                    border-radius: 8px;
                    border-collapse: collapse;
                    page-break-inside: avoid;
                }}

                .section-container td {{
                    vertical-align: top;
                    padding: 1.2em;
                    width: 50%;
                }}

                .san-column {{
                    background-color: #f8f9fa;
                    border-right: 3px solid #3498db;
                }}

                .san-column h3 {{
                    color: #2c3e50;
                    border-bottom: 2px solid #3498db;
                    padding-bottom: 0.3em;
                    margin-bottom: 0.8em;
                }}

                .san-column strong {{
                    color: #2980b9;
                }}

                .mhh-column {{
                    background-color: #ffffff;
                }}

                .mhh-column h3 {{
                    color: #e74c3c;
                    border-bottom: 2px solid #e74c3c;
                    padding-bottom: 0.3em;
                    margin-bottom: 0.8em;
                }}

                .mhh-column strong {{
                    color: #c0392b;
                }}

                /* Poetry formatting for MHH column */
                .mhh-column p {{
                    margin-bottom: 0.5em;
                    line-height: 1.4;
                }}

                .mhh-column em {{
                    color: #8e44ad;
                }}

                /* Connection styling for Blake quotes */
                .mhh-column .blake-quote {{
                    border-left: 3px solid #e74c3c;
                    padding-left: 1em;
                    background-color: #fdf2f2;
                    font-weight: bold;
                    margin: 1em 0;
                    font-style: italic;
                }}

                /* Page layout */
                @page {{
                    size: A4 landscape;
                    margin: 1.5cm;
                }}

                /* Print-specific adjustments */
                @media print {{
                    body {{
                        font-size: 11pt;
                    }}
                    .section-container {{
                        break-inside: avoid;
                    }}
                    .san-column, .mhh-column {{
                        page-break-inside: avoid;
                    }}
                }}
            </style>
        </head>
        <body>
            {html_content}
        </body>
        </html>
        """

        # Create PDF
        font_config = FontConfiguration()
        html_doc = HTML(string=full_html)
        html_doc.write_pdf(output_file, font_config=font_config)

        print(f"PDF rendered successfully: {output_file}")

    def render_markdown(self, output_file: str = "san_complete.md"):
        """Render the combined content to a single markdown file."""
        # For markdown, we'll create a readable text version
        combined_parts = []

        # Title and introduction
        combined_parts.append("# Synthesis of Agent and Niche")
        combined_parts.append("## The Marriage of Heaven and Hell")
        combined_parts.append("")
        combined_parts.append("*A dialogue between William Blake's revolutionary vision and contemporary ecological psychology*")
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
