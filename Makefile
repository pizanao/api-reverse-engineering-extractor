.PHONY: install test compile demo extract
install:
	python -m pip install -r requirements.txt
test:
	pytest
compile:
	python -m compileall app tests
demo:
	python -m app.cli serve-demo --host 127.0.0.1 --port 8000
extract:
	python -m app.cli extract --base-url http://127.0.0.1:8000 --output-dir output
