.DEFAULT_GOAL := help
VENV := .venv
BIN := $(VENV)/bin
PY := $(BIN)/python

.PHONY: help install migrate run test lint check docker migrate-check

help:
	@echo "$project backend"
	@echo ""
	@echo "  make install        create .venv and install dependencies"
	@echo "  make migrate        apply database migrations"
	@echo "  make run            start the development server"
	@echo "  make test           run pytest"
	@echo "  make lint           run ruff"
	@echo "  make check          lint, test, migration check, deploy check"
	@echo "  make docker         start the Docker stack"

install:
	python3 -m venv $(VENV)
	$(BIN)/python -m pip install --upgrade pip
	$(BIN)/pip install -r requirements.txt
	$(BIN)/pip install -e ".[dev]"

migrate:
	$(PY) manage.py migrate

run:
	$(PY) manage.py runserver 0.0.0.0:8000

test:
	$(PY) -m pytest

lint:
	$(BIN)/ruff check .
	$(BIN)/ruff format --check .

migrate-check:
	$(PY) manage.py makemigrations --check --dry-run

check: lint test migrate-check
	DJANGO_SECRET_KEY=check-only-key-with-enough-length-and-variety-12345 DJANGO_ALLOWED_HOSTS=example.com \
	$(PY) manage.py check --deploy --settings=api.settings.production

docker:
	docker compose up --build
