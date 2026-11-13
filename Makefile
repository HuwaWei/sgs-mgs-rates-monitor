PY ?= python3

.PHONY: all analysis test pdf clean

all: test analysis        ## one command: tests, then analytics, tables and charts

analysis:
	$(PY) -m src.main

test:
	$(PY) -m pytest -q

pdf:                      ## optional: render report PDFs (needs pandoc + Node Playwright/Chromium)
	bash scripts/build_pdf.sh

clean:
	rm -rf output/*.png output/tables output/summary.json
