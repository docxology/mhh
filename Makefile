.PHONY: install check test render render-md clean help

BUILD_DIR ?= build
RUN = uv run --no-sync python

ifeq ($(realpath $(BUILD_DIR)),$(CURDIR))
$(error BUILD_DIR must differ from the repository root to protect the retained PDF)
endif

help:
	@echo "install    Install locked dependencies"
	@echo "check      Verify source pairing and rendering behavior"
	@echo "test       Run the renderer test suite (alias for check)"
	@echo "render     Write $(BUILD_DIR)/san_complete.pdf"
	@echo "render-md  Write $(BUILD_DIR)/san_complete.md"
	@echo "clean      Remove the generated PDF and Markdown"

install:
	uv sync --locked --no-install-project

check: install
	$(RUN) -m unittest discover -s tests -v

test: check

render: install
	mkdir -p "$(BUILD_DIR)"
	$(RUN) src/render.py --format pdf --output "$(BUILD_DIR)/san_complete.pdf"

render-md: install
	mkdir -p "$(BUILD_DIR)"
	$(RUN) src/render.py --format md --output "$(BUILD_DIR)/san_complete.md"

clean:
	rm -f "$(BUILD_DIR)/san_complete.pdf" "$(BUILD_DIR)/san_complete.md"
