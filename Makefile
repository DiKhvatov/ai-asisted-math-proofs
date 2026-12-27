PY = /usr/bin/python3 -B
.PHONY: setup dataset validate-dataset test dry-run smoke analyze
setup:
	$(PY) src/setup_lean.py
dataset:
	$(PY) src/lab.py dataset
validate-dataset:
	$(PY) src/lab.py validate
test:
	@test -x .tools/lean-4.19.0-darwin_aarch64/bin/lean || (echo 'Run make setup first'; exit 1)
	$(PY) -m unittest -v
dry-run:
	$(PY) src/lab.py dry-run
smoke:
	$(PY) src/lab.py smoke
analyze:
	$(PY) src/lab.py analyze
