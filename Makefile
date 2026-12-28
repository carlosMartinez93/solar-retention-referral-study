# One-command reproducibility: `make all` rebuilds data and re-executes every notebook.
.PHONY: setup data notebooks test all
setup:
	python -m venv .venv && .venv/bin/pip install -q -r requirements.txt && .venv/bin/pip install -q -e .
data:
	python -m solar_study.data_download
	python -m solar_study.data_adapt
	python -m solar_study.simulate
notebooks:
	jupyter nbconvert --to notebook --execute --inplace notebooks/*.ipynb
test:
	pytest -q
all: data test notebooks
