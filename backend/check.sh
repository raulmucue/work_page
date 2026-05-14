#!/bin/bash

# Install dependencies
pipenv install --dev

# Run tests
pipenv run pytest

# Run linter
pipenv run flake8 app

# Run formatter check
pipenv run black --check app

# Run type checker
pipenv run mypy app
