VENV=.venv
PYTHON=$(VENV)/bin/python
PIP=$(VENV)/bin/pip

init:
	python3 -m venv $(VENV)
	$(PIP) install -r requirements.txt

sync:
	$(PYTHON) sync.py

run: sync
	datasette genset.db -c config.json

clean:
	rm -f genset.db
	rm -rf $(VENV)
