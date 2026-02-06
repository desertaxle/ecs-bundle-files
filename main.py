"""
Test project for @ecs include_files feature (PR #20551).

Deploy with: python main.py
"""

import json
from pathlib import Path
from typing import Any

import yaml
from prefect import flow, task
from prefect_aws.experimental.decorators import ecs


@task
def load_config() -> dict[str, Any]:
    """Load configuration from bundled YAML file."""
    config_path = Path("config/settings.yaml")
    print(f"Loading config from: {config_path.absolute()}")

    with open(config_path) as f:
        config = yaml.safe_load(f)

    print(f"Config loaded: {json.dumps(config, indent=2)}")
    return config


@task
def load_data() -> list[dict[str, Any]]:
    """Load data from bundled JSON files."""
    data_dir = Path("data")
    all_data: list[dict[str, Any]] = []

    for json_file in sorted(data_dir.glob("*.json")):
        print(f"Loading: {json_file}")
        with open(json_file) as f:
            all_data.append({"file": json_file.name, "content": json.load(f)})

    print(f"Loaded {len(all_data)} data files")
    return all_data


@task
def read_template() -> str:
    """Read bundled template file."""
    template_path = Path("templates/report.html")
    print(f"Reading template: {template_path}")

    with open(template_path) as f:
        content = f.read()

    print(f"Template loaded: {len(content)} chars")
    return content


@task
def process(
    config: dict[str, Any], data: list[dict[str, Any]], template: str
) -> dict[str, Any]:
    """Process the bundled files and return summary."""
    return {
        "app_name": config["app"]["name"],
        "data_files": [d["file"] for d in data],
        "total_records": sum(len(d["content"]) for d in data),
        "template_size": len(template),
    }


@ecs(
    work_pool="atcher-island",
    include_files=[
        "config/",
        "data/*.json",
        "templates/report.html",
    ],
    image="prefecthq/prefect:3-latest",
    configure_cloudwatch_logs=True,
)
@flow(log_prints=True)
def test_include_files() -> dict[str, Any]:
    """
    Flow that uses bundled non-Python files.

    The @ecs decorator with include_files will bundle:
    - config/ directory (settings.yaml)
    - data/*.json files (users.json, products.json)
    - templates/report.html
    """
    config = load_config()
    data = load_data()
    template = read_template()
    result = process(config, data, template)

    print(f"Result: {json.dumps(result, indent=2)}")
    return result


if __name__ == "__main__":
    test_include_files()
