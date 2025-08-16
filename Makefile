MAKEFLAGS += --warn-undefined-variables
SHELL := /bin/bash
.SHELLFLAGS := -eu -o pipefail -c
.DEFAULT_GOAL := run

# all targets are phony
.PHONY: $(shell egrep -o ^[a-zA-Z_-]+: $(MAKEFILE_LIST) | sed 's/://')

PORT=8000
TIMEOUT_KEEP_ALIVE=300
API_KEY=xxxxxx
DOCS_DIR=doc

ifneq ("$(wildcard ./.env)","")
  include ./.env
endif

install: ## Install package by pip
	@uv add -r requirements.txt

install-dev: ## Install package by pip in development mode
	@uv add -r requirements-dev.txt --dev

sync: ## Sync package by pip
	@uv sync

tree: ## Tree
	@uv tree

run: ## Run script
	@uv run uvicorn app.main:app --host 0.0.0.0 --port ${PORT} --reload --timeout-keep-alive ${TIMEOUT_KEEP_ALIVE}

run-help: ## Show application help
	@uv run python -m app -h

curl: ## Run curl command
	@uv run curl -H 'X-Key: ${API_KEY}' -H 'X-Application: renderapp' http://localhost:${PORT}/api/v1/fetch

curl-render: ## Run curl command for render.com
	@uv run curl -H 'X-Key: ${API_KEY}' -H 'X-Application: renderapp' https://fastapi-render-com.onrender.com/api/v1/fetch

test: test-quiet ## Run test

test-quiet: ## Run test quiet
	@uv run py.test -s -m "not integration"

test-verbose: ## Run test verbose
	@uv run py.test -s -v -m "not integration"

test-integration: ## Run test (integration)
	@uv run py.test -s -v -m "integration"

test-routing: ## Run test for routing
	@@uv run py.test -s -v -m "routing"

test-net: ## Run test for net
	@@uv run py.test -s -v -m "net"

test-slack: ## Run test for slack
	@@uv run py.test -s -v -m "slack"

deploy:  ## Deploy on Github Pages
	@git add .
	@git commit -m "rebuilding site on `date '+%Y-%m-%d %H:%M:%S'`"
	@git push

help: ## Print this help
	@echo 'Usage: make [target]'
	@echo ''
	@echo 'Targets:'
	@awk 'BEGIN {FS = ":.*?## "} /^[a-zA-Z0-9_-]+:.*?## / {printf "\033[33m%-30s\033[0m %s\n", $$1, $$2}' $(MAKEFILE_LIST)
