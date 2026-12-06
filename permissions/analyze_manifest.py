#!/usr/bin/env python3
"""Inventory selected Chrome extension manifest declarations.

This is a syntax/inventory helper only. It does not assess permission necessity,
risk, behavior, policy disclosure, or compliance.
"""

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path


HOST_PATTERN = re.compile(r"^(?:<all_urls>|[^/]+://)")


def string_array(manifest, key):
    value = manifest.get(key, [])
    if not isinstance(value, list) or not all(isinstance(x, str) for x in value):
        raise ValueError(f"{key!r} must be an array of strings when present")
    return value


def content_script_matches(manifest):
    scripts = manifest.get("content_scripts", [])
    if not isinstance(scripts, list):
        raise ValueError("'content_scripts' must be an array when present")
    groups = []
    for index, script in enumerate(scripts):
        if not isinstance(script, dict):
            raise ValueError(f"content_scripts[{index}] must be an object")
        matches = script.get("matches", [])
        if not isinstance(matches, list) or not all(isinstance(x, str) for x in matches):
            raise ValueError(f"content_scripts[{index}].matches must be an array of strings")
        groups.append({"index": index, "matches": matches})
    return groups


def inventory(path):
    raw = path.read_bytes()
    manifest = json.loads(raw.decode("utf-8-sig"))
    if not isinstance(manifest, dict):
        raise ValueError("manifest root must be a JSON object")

    permissions = string_array(manifest, "permissions")
    embedded_hosts = [p for p in permissions if HOST_PATTERN.match(p)]
    api_permissions = [p for p in permissions if not HOST_PATTERN.match(p)]

    return {
        "notice": "Inventory only; no risk, behavior, necessity, or disclosure claims.",
        "source_path": str(path),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "manifest_version": manifest.get("manifest_version"),
        "extension_version": manifest.get("version"),
        "permissions": permissions,
        "api_permissions_excluding_host_patterns": api_permissions,
        "host_patterns_embedded_in_permissions": embedded_hosts,
        "host_permissions": string_array(manifest, "host_permissions"),
        "optional_permissions": string_array(manifest, "optional_permissions"),
        "optional_host_permissions": string_array(manifest, "optional_host_permissions"),
        "content_script_matches": content_script_matches(manifest),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, help="path to a supplied manifest.json")
    parser.add_argument("--output", type=Path, help="write JSON here instead of stdout")
    args = parser.parse_args()

    try:
        result = inventory(args.manifest)
        rendered = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
        if args.output:
            args.output.write_text(rendered, encoding="utf-8")
        else:
            sys.stdout.write(rendered)
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as exc:
        parser.exit(1, f"error: {exc}\n")


if __name__ == "__main__":
    main()
