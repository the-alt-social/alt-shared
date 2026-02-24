from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft202012Validator
from openapi_spec_validator import validate


def load_openapi_spec(path: str | Path) -> dict[str, Any]:
    with Path(path).open("r", encoding="utf-8") as file:
        spec = yaml.safe_load(file)
    if not isinstance(spec, dict):
        raise TypeError("OpenAPI spec must be a mapping")
    return spec


def validate_openapi_contract(path: str | Path) -> dict[str, Any]:
    spec = load_openapi_spec(path)
    validate(spec)
    return spec


def load_ws_schema(path: str | Path) -> dict[str, Any]:
    with Path(path).open("r", encoding="utf-8") as file:
        schema = json.load(file)
    if not isinstance(schema, dict):
        raise TypeError("WS schema must be a mapping")
    return schema


def ws_validator(schema_path: str | Path) -> Draft202012Validator:
    schema = load_ws_schema(schema_path)
    return Draft202012Validator(schema)


def validate_ws_frame(schema_path: str | Path, frame: dict[str, Any]) -> None:
    validator = ws_validator(schema_path)
    validator.validate(frame)


def assert_required_paths(spec: dict[str, Any], required_paths: list[str]) -> None:
    paths = spec.get("paths", {})
    if not isinstance(paths, dict):
        raise TypeError("OpenAPI paths must be an object")

    missing = [path for path in required_paths if path not in paths]
    if missing:
        raise ValueError(f"missing required OpenAPI paths: {', '.join(missing)}")
