# ECS Bundle Files Test

Test project for `include_files` feature in PR [#20551](https://github.com/PrefectHQ/prefect/pull/20551).

## Prerequisites

- An [ECS cluster](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/clusters.html)
- An ECS [work pool](https://docs.prefect.io/v3/advanced/submit-flows-directly-to-dynamic-infrastructure) with an S3 bucket configured for storage:
  ```bash
  prefect work-pool create my-ecs-pool --type ecs

  prefect work-pool storage configure s3 my-ecs-pool \
      --bucket my-bucket-name
  ```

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
