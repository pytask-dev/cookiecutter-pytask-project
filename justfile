# Install all dependencies
install:
    uv sync --all-extras

# Run tests
test:
    uv run --group test pytest

# Run tests with coverage
test-cov:
    uv run --group test pytest --cov=./ --cov-report=xml

# Run type checking
typing:
    uv run --group typing --group test --isolated ty check hooks/ tests/

# Run linting and formatting
lint:
    uvx prek run -a -c .pre-commit-config.yaml

# Run all checks (format, lint, typing, test)
check: lint typing test

# Build docs
docs:
    uv run --group docs zensical build --strict

# Serve docs with auto-reload
docs-serve:
    uv run --group docs zensical serve
