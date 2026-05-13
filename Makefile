.PHONY: install test run

install:
	.venv/bin/pip install -r requirements.txt

test:
	.venv/bin/python -m pytest -q

run:
	.venv/bin/uvicorn app.main:app --reload

