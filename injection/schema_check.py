"""Dependency-free validator for the exact subset in evidence_schema.json.

Unsupported schema keywords fail closed rather than being silently ignored.
"""
import json
from pathlib import Path

SUPPORTED_KEYWORDS = {"$schema", "title", "description", "type", "required",
                      "properties", "items", "enum", "minimum", "maximum"}
TYPE_MAP = {"object": dict, "array": list, "string": str, "boolean": bool}


class UnsupportedSchemaError(ValueError):
    pass


def check_schema_keywords(schema, path="$"):
    if not isinstance(schema, dict):
        return
    for key, value in schema.items():
        if key not in SUPPORTED_KEYWORDS:
            raise UnsupportedSchemaError(f"unsupported schema keyword {key!r} at {path}")
        if key == "properties":
            for name, subschema in value.items():
                check_schema_keywords(subschema, f"{path}.properties.{name}")
        elif key == "items":
            check_schema_keywords(value, f"{path}.items")


def _type_ok(instance, expected):
    if expected == "integer":
        return isinstance(instance, int) and not isinstance(instance, bool)
    if expected == "number":
        return isinstance(instance, (int, float)) and not isinstance(instance, bool)
    if expected not in TYPE_MAP:
        raise UnsupportedSchemaError(f"unsupported type {expected!r}")
    return isinstance(instance, TYPE_MAP[expected])


def validate(instance, schema, path="$"):
    errors = []
    if "type" in schema and not _type_ok(instance, schema["type"]):
        return [f"{path}: expected type {schema['type']!r}"]
    if "enum" in schema and instance not in schema["enum"]:
        errors.append(f"{path}: {instance!r} not in enum {schema['enum']!r}")
    if isinstance(instance, dict):
        for key in schema.get("required", []):
            if key not in instance:
                errors.append(f"{path}: missing required property {key!r}")
        for key, subschema in schema.get("properties", {}).items():
            if key in instance:
                errors.extend(validate(instance[key], subschema, f"{path}.{key}"))
    if isinstance(instance, list) and "items" in schema:
        for index, item in enumerate(instance):
            errors.extend(validate(item, schema["items"], f"{path}[{index}]"))
    if isinstance(instance, (int, float)) and not isinstance(instance, bool):
        if "minimum" in schema and instance < schema["minimum"]:
            errors.append(f"{path}: below minimum")
        if "maximum" in schema and instance > schema["maximum"]:
            errors.append(f"{path}: above maximum")
    return errors


def load_schema(path):
    schema = json.loads(Path(path).read_text(encoding="utf-8"))
    check_schema_keywords(schema)
    return schema


def main(argv=None):
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bundle", type=Path)
    parser.add_argument("--schema", type=Path, default=Path(__file__).resolve().parent.parent
                        / "capture" / "evidence_schema.json")
    args = parser.parse_args(argv)
    schema = load_schema(args.schema)
    instance = json.loads(args.bundle.read_text(encoding="utf-8"))
    errors = validate(instance, schema)
    for error in errors:
        print(error)
    print("VALID" if not errors else f"INVALID: {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
