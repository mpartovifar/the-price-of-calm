# Common tasks. Run `make help` for the list.
# Every target uses the project virtualenv in .venv/.

PY      := .venv/bin/python
PIP     := .venv/bin/pip
RAW_DIR := src/data/raw
HOLDOUT_DIR := src/data/holdout
PANEL_DIR := src/data/panel

.DEFAULT_GOAL := help
.PHONY: help venv install install-locked analysis holdout panel download app test lint deck thesis-pdf checksums verify-data lock changelog sourcing sourcing-strict clean

help:  ## Show this list
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  make %-15s %s\n", $$1, $$2}'

venv:  ## Create the virtualenv in .venv/
	python3 -m venv .venv

install: venv  ## Install the flexible ranges from requirements.txt
	$(PIP) install -r requirements.txt

install-locked: venv  ## Install the exact pinned versions (byte-for-byte reproduction)
	$(PIP) install -r requirements-lock.txt

analysis:  ## Re-run the full pipeline from the frozen raw CSVs (no network)
	MPLBACKEND=Agg $(PY) src/main.py --offline

holdout:  ## Run the pre-registered out-of-sample test (PREREGISTRATION.md)
	MPLBACKEND=Agg $(PY) src/main.py --offline --no-charts --holdout

panel:  ## Run the pre-registered panel study (PREREGISTRATION_PANEL.md)
	MPLBACKEND=Agg $(PY) src/main.py --offline --no-charts --panel

download:  ## Re-download from Yahoo Finance (changes the raw snapshot!)
	MPLBACKEND=Agg $(PY) src/main.py
	@echo "Raw data refreshed. The Yahoo price files are not committed (see DATA_NOTICE.md); 'make verify-data' compares them with the recorded sums."

app:  ## Launch the Streamlit dashboard
	.venv/bin/streamlit run src/app.py

test:  ## Run the test suite
	MPLBACKEND=Agg $(PY) -m pytest tests/ -q

lint:  ## Lint with ruff
	.venv/bin/ruff check src tests presentation thesis

deck:  ## Build the decks and infographics in English, Spanish and German
	MPLBACKEND=Agg $(PY) presentation/build.py

thesis-pdf:  ## Build the thesis manuscript as one PDF (needs LibreOffice and pdftotext)
	MPLBACKEND=Agg $(PY) thesis/make_figures.py
	$(PY) thesis/build_pdf.py

checksums:  ## Re-record SHA-256 sums of the raw, holdout and panel CSVs
	cd $(RAW_DIR) && sha256sum *.csv > SHA256SUMS
	cd $(HOLDOUT_DIR) && sha256sum *.csv > SHA256SUMS
	cd $(PANEL_DIR) && sha256sum *.csv > SHA256SUMS

verify-data:  ## Check the CSVs you have still match their recorded sums (Yahoo files are not in the repo)
	cd $(RAW_DIR) && sha256sum -c --ignore-missing SHA256SUMS
	cd $(HOLDOUT_DIR) && sha256sum -c --ignore-missing SHA256SUMS
	cd $(PANEL_DIR) && sha256sum -c --ignore-missing SHA256SUMS

lock:  ## Regenerate requirements-lock.txt from the current .venv
	@{ sed -n '1,4p' requirements-lock.txt; $(PIP) freeze --exclude-editable; } > requirements-lock.tmp
	mv requirements-lock.tmp requirements-lock.txt

changelog:  ## Regenerate CHANGELOG.md from the commit messages (needs Node.js)
	npx --yes conventional-changelog-cli@5 -n .changelog.cjs -k .changelog-package.json -r 0 -i CHANGELOG.md -s

sourcing:  ## Check the sourcing-evidence log (src/data/sourcing)
	PYTHONPATH=src $(PY) -m utils.sourcing

sourcing-strict:  ## Fail unless every sourcing-evidence row is verified
	PYTHONPATH=src $(PY) -m utils.sourcing --strict

clean:  ## Remove caches
	rm -rf .pytest_cache .ruff_cache
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
