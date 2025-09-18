.PHONY: install render render-md clean help

# Default target
help:
	@echo "Synthesis of Agent and Niche (SAN) - Document Rendering"
	@echo ""
	@echo "Available targets:"
	@echo "  install     Install Python dependencies with uv"
	@echo "  render      Render the complete SAN document to PDF"
	@echo "  render-md   Render the complete SAN document to Markdown"
	@echo "  clean       Remove generated files"
	@echo "  help        Show this help message"

install:
	uv sync

render:
	uv run python3 src/render.py --format pdf --output san_complete.pdf

render-md:
	uv run python3 src/render.py --format md

clean:
	rm -f *.pdf *.md

# Quick render (assumes dependencies are installed)
quick: render
