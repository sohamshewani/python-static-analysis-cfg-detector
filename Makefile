all: tests

tests:
mkdir -p build/
cd tests && pytest -vv --cov=src/