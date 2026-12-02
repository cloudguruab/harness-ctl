SHELL := /bin/bash
.DEFAULT_GOAL := help

PY ?= python3
VENV := .venv
BIN := $(VENV)/bin
HARNESS := $(BIN)/harness

.PHONY: help setup install lint format test check skills private new-django pack-devstack act clean

help:
	@echo "harness"
	@echo ""
	@echo "  make setup                 create .venv, install, configure OpenCode"
	@echo "  make lint                  run the harness linter"
	@echo "  make format                run ruff format"
	@echo "  make test                  run pytest"
	@echo "  make check                 lint, test, validate skills"
	@echo "  make skills                list discovered skills"
	@echo "  make private               create and show the private skill folder"
	@echo "  make new-django NAME=app   generate ./app/backend"
	@echo "  make pack-devstack         clone the devstack pack at its pinned commit"
	@echo "  make act                   run the CI workflow locally"
	@echo "  make clean                 remove build and cache files"

$(BIN)/python:
	$(PY) -m venv $(VENV)
	$(BIN)/python -m pip install --upgrade pip
	$(BIN)/python -m pip install -e ".[dev]"

setup: $(BIN)/python
	@if git rev-parse --git-dir >/dev/null 2>&1; then $(BIN)/pre-commit install; else echo "skip: not a git repo"; fi
	@mkdir -p .opencode/skills/private
	@$(HARNESS) install
	@echo ""
	@echo "Ready. Run: opencode"
	@echo "  /duck      guided, read-only"
	@echo "  /scaffold  build and verify"

install: $(BIN)/python
	$(HARNESS) install

lint: $(BIN)/python
	$(HARNESS) lint --profile all README.md skills docs/devel docs/ste100.md packs

format: $(BIN)/python
	$(BIN)/ruff format src tests
	$(BIN)/ruff check --fix src tests

test: $(BIN)/python
	$(BIN)/pytest

check: lint test
	$(HARNESS) skills validate
	$(HARNESS) guard files --max 500

skills: $(BIN)/python
	$(HARNESS) skills list

private:
	@mkdir -p .opencode/skills/private
	@echo "Private skills live in .opencode/skills/private/"
	@echo "Create one with: $(HARNESS) skills new my-skill --private"
	@find .opencode/skills/private -maxdepth 2 -name SKILL.md -print 2>/dev/null || true

new-django:
	@test -n "$(NAME)" || (echo "usage: make new-django NAME=myapp"; exit 1)
	@test ! -e "$(NAME)" || (echo "already exists: $(NAME)"; exit 1)
	@mkdir -p "$(NAME)"
	@cp -R packs/django-starter "$(NAME)/backend"
	@rm -f "$(NAME)/backend/plugin.json"
	@echo "Created $(NAME)/backend"
	@echo "Next:"
	@echo "  cd $(NAME)/backend"
	@echo "  cp .env.example .env"
	@echo "  make install"

pack-devstack:
	@bash packs/containerized-devstack/install.sh

act:
	@bash scripts/act.sh

clean:
	rm -rf build dist .pytest_cache .ruff_cache .coverage htmlcov
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
