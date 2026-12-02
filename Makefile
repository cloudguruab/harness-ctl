SHELL := /bin/bash
.DEFAULT_GOAL := help

PY ?= python3
VENV := .venv
BIN := $(VENV)/bin
CTL := $(BIN)/harness-ctl

.PHONY: help setup install lint format test check skills private act clean

help:
	@echo "harness-ctl"
	@echo ""
	@echo "  make setup       create .venv, link the command, install skills with Lola"
	@echo "  make install     refresh skills in OpenCode through Lola"
	@echo "  make lint        run the linter"
	@echo "  make format      run ruff format"
	@echo "  make test        run pytest"
	@echo "  make check       lint, test, and validate skills"
	@echo "  make skills      list public and private skills"
	@echo "  make private     create and show the private skill folder"
	@echo "  make act         run the CI workflow locally"
	@echo "  make clean       remove build and cache files"

$(BIN)/python:
	$(PY) -m venv $(VENV)
	$(BIN)/python -m pip install --upgrade pip
	$(BIN)/python -m pip install -e ".[dev]"

setup: $(BIN)/python
	@if git rev-parse --git-dir >/dev/null 2>&1; then $(BIN)/pre-commit install; else echo "skip: not a git repo"; fi
	@mkdir -p .opencode/skills/private
	@bash scripts/install-skills.sh
	@mkdir -p "$(HOME)/.local/bin"
	@ln -sfn "$(CURDIR)/.venv/bin/harness-ctl" "$(HOME)/.local/bin/harness-ctl"
	@ln -sfn "$(CURDIR)/.venv/bin/harness" "$(HOME)/.local/bin/harness"
	@echo ""
	@echo "Ready. Run: opencode"
	@echo "  /duck      guided, read-only"
	@echo "  /scaffold  build and verify"
	@echo ""
	@echo "harness-ctl is linked at $(HOME)/.local/bin/harness-ctl"

install:
	bash scripts/install-skills.sh

lint: $(BIN)/python
	$(CTL) lint --profile all README.md skills docs

format: $(BIN)/python
	$(BIN)/ruff format src tests
	$(BIN)/ruff check --fix src tests

test: $(BIN)/python
	$(BIN)/pytest

check: lint test
	$(CTL) skills validate
	$(CTL) guard files --max 1500

skills: $(BIN)/python
	$(CTL) skills list

private:
	@mkdir -p .opencode/skills/private
	@echo "Private skills live in .opencode/skills/private/"
	@echo "Create one with: $(CTL) skills new my-skill --private"
	@find .opencode/skills/private -maxdepth 2 -name SKILL.md -print 2>/dev/null || true

act:
	@bash scripts/act.sh

clean:
	rm -rf build dist .pytest_cache .ruff_cache .coverage htmlcov
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
