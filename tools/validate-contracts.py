#!/usr/bin/env python3
"""Validate repository JSON contracts with jsonschema."""

import json
from pathlib import Path

from jsonschema.validators import validator_for


ROOT = Path(__file__).resolve().parents[1]
SPECS = ROOT / "specs"
SCHEMA_DIR = SPECS / "schemas"


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> int:
    schema_paths = sorted(SCHEMA_DIR.glob("*.schema.json"))
    if not schema_paths:
        raise SystemExit("No JSON schemas found")

    for path in schema_paths:
        schema = load(path)
        validator_class = validator_for(schema)
        validator_class.check_schema(schema)

    checks = [
        ("specs/schemas/platform.schema.json", "specs/desired-state.json"),
        ("specs/schemas/network-policy.schema.json", "specs/network-policy.json"),
    ]

    from referencing import Registry, Resource

    registry_entries = {}
    for path in schema_paths:
        schema = load(path)
        resource = Resource.from_contents(schema)
        registry_entries[path.as_uri()] = resource
        if "$id" in schema:
            registry_entries[schema["$id"]] = resource
    registry = Registry().with_resources(registry_entries.items())

    failures = []
    for schema_name, instance_name in checks:
        schema = load(ROOT / schema_name)
        instance = load(ROOT / instance_name)
        validator_class = validator_for(schema)
        validator = validator_class(schema, registry=registry)
        for error in sorted(validator.iter_errors(instance), key=lambda item: list(item.path)):
            location = ".".join(str(part) for part in error.absolute_path) or "<root>"
            failures.append(f"{instance_name}: {location}: {error.message}")

    if failures:
        print("\n".join(f"FAIL: {failure}" for failure in failures))
        return 1

    print(f"PASS: meta-validation for {len(schema_paths)} schemas")
    print("PASS: desired-state.json")
    print("PASS: network-policy.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
