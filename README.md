# ECS Bundle Files Test

Test project for `include_files` feature in PR [#20551](https://github.com/PrefectHQ/prefect/pull/20551).

## Setup

```bash
uv sync
```

## Deploy

```bash
uv run python main.py
```

## What it tests

The flow bundles these non-Python files with the deployment:

- `config/settings.yaml` - YAML config
- `data/*.json` - JSON data files
- `templates/report.html` - HTML template

The flow reads all these files at runtime in ECS to verify they were bundled correctly.
