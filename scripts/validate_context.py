# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "jsonschema>=4.23,<5",
#   "pyyaml>=6.0,<7",
# ]
# ///
"""Validate Company Context registries, references, secrets and PR governance."""

from __future__ import annotations

import datetime as dt
import json
import os
from pathlib import Path
import re
import subprocess
import sys

import yaml
from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[1]
FILES = {
    "applications": ROOT / "registry" / "applications.yaml",
    "locations": ROOT / "registry" / "data-locations.yaml",
    "databases": ROOT / "registry" / "databases.yaml",
    "roles": ROOT / "registry" / "roles.yaml",
}
PROHIBITED_KEYS = {
    "password",
    "token",
    "secret",
    "api_key",
    "private_key",
    "connection_string",
    "credentials",
}
SECRET_PATTERNS = {
    "private key block": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "GitHub token-shaped value": re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9_]{20,})\b"),
    "OpenAI key-shaped value": re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b"),
    "AWS access-key-shaped value": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
}
TEXT_SUFFIXES = {".md", ".yaml", ".yml", ".json", ".py", ".txt"}
GOVERNANCE_PATHS = (
    "governance/",
    ".github/CODEOWNERS",
    ".github/workflows/",
    "schemas/",
    "scripts/",
    ".agents/skills/onboard-person/",
)


def load_yaml(path: Path) -> object:
    with path.open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def walk_keys(value: object, path: str = ""):
    if isinstance(value, dict):
        for key, child in value.items():
            child_path = f"{path}.{key}" if path else str(key)
            yield str(key), child_path
            yield from walk_keys(child, child_path)
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from walk_keys(child, f"{path}[{index}]")


def ids(records: list[dict], label: str, errors: list[str]) -> set[str]:
    values = [record["id"] for record in records]
    duplicates = sorted({value for value in values if values.count(value) > 1})
    if duplicates:
        errors.append(f"{label}: duplicate ids: {', '.join(duplicates)}")
    return set(values)


def check_references(bundle: dict, errors: list[str]) -> None:
    roles = bundle["roles"]["roles"]
    applications = bundle["applications"]["applications"]
    locations = bundle["locations"]["locations"]
    databases = bundle["databases"]["databases"]
    role_ids = ids(roles, "roles", errors)
    application_ids = ids(applications, "applications", errors)
    location_ids = ids(locations, "locations", errors)
    database_ids = ids(databases, "databases", errors)

    def require(values: list[str], valid: set[str], where: str) -> None:
        unknown = sorted(set(values) - valid)
        if unknown:
            errors.append(f"{where}: unknown ids: {', '.join(unknown)}")

    for app in applications:
        require(app["used_by"], role_ids, f"applications.{app['id']}.used_by")
        require([app["owner_role"], app["access"]["approval_role"]], role_ids, f"applications.{app['id']}.roles")
    for location in locations:
        require(location["used_by"], role_ids, f"locations.{location['id']}.used_by")
        require([location["source_of_truth_owner_role"]], role_ids, f"locations.{location['id']}.owner")
    for database in databases:
        require(database["allowed_roles"], role_ids, f"databases.{database['id']}.allowed_roles")
        require([database["owner_role"], database["access"]["approval_role"]], role_ids, f"databases.{database['id']}.roles")
    for role in roles:
        require([role["sponsor_role"]], role_ids, f"roles.{role['id']}.sponsor_role")
        require(role["default_applications"], application_ids, f"roles.{role['id']}.default_applications")
        require(role["default_locations"], location_ids, f"roles.{role['id']}.default_locations")
        require(role["default_databases"], database_ids, f"roles.{role['id']}.default_databases")


def check_review_dates(bundle: dict, errors: list[str], warnings: list[str]) -> None:
    today = dt.date.today()
    for registry_name, list_name in (("applications", "applications"), ("locations", "locations"), ("databases", "databases"), ("roles", "roles")):
        for record in bundle[registry_name][list_name]:
            value = record["last_reviewed"]
            reviewed = value if isinstance(value, dt.date) else dt.date.fromisoformat(str(value))
            if reviewed > today + dt.timedelta(days=1):
                errors.append(f"{registry_name}.{record['id']}: last_reviewed is in the future")
            elif (today - reviewed).days > 180:
                warnings.append(f"{registry_name}.{record['id']}: review is older than 180 days")


def check_for_secrets(bundle: dict, errors: list[str]) -> None:
    for registry_name, document in bundle.items():
        for key, path in walk_keys(document):
            if key.lower() in PROHIBITED_KEYS:
                errors.append(f"{registry_name}.{path}: prohibited credential field name")

    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for label, pattern in SECRET_PATTERNS.items():
            if pattern.search(text):
                errors.append(f"{path.relative_to(ROOT)}: contains a {label}")


def changed_paths(event: dict) -> list[str]:
    base_sha = event.get("pull_request", {}).get("base", {}).get("sha")
    if not base_sha:
        return []
    result = subprocess.run(
        ["git", "diff", "--name-only", f"{base_sha}...HEAD"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    return [line for line in result.stdout.splitlines() if line]


def check_pull_request(errors: list[str]) -> None:
    event_path = os.environ.get("GITHUB_EVENT_PATH")
    if not event_path or not Path(event_path).is_file():
        return
    event = json.loads(Path(event_path).read_text(encoding="utf-8"))
    pull_request = event.get("pull_request")
    if not pull_request:
        return
    body = pull_request.get("body") or ""
    if re.search(r"^- \[ \]", body, flags=re.MULTILINE):
        errors.append("pull request checklist contains unchecked items")
    changed = changed_paths(event)
    sensitive = [path for path in changed if path.startswith(GOVERNANCE_PATHS)]
    labels = {item["name"] for item in pull_request.get("labels", [])}
    if sensitive and "governance-change" not in labels:
        errors.append("governance-sensitive paths changed without the governance-change label: " + ", ".join(sensitive))


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []
    try:
        bundle = {name: load_yaml(path) for name, path in FILES.items()}
        schema = json.loads((ROOT / "schemas" / "context.schema.json").read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        for error in sorted(validator.iter_errors(bundle), key=lambda item: list(item.absolute_path)):
            location = ".".join(str(part) for part in error.absolute_path) or "registry"
            errors.append(f"{location}: {error.message}")
        if not errors:
            check_references(bundle, errors)
            check_review_dates(bundle, errors, warnings)
        check_for_secrets(bundle, errors)
        check_pull_request(errors)
    except (OSError, ValueError, yaml.YAMLError, subprocess.SubprocessError) as exc:
        errors.append(str(exc))

    for warning in warnings:
        print(f"WARNING: {warning}")
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    if errors:
        print(f"Validation failed with {len(errors)} error(s).", file=sys.stderr)
        return 1
    print("Company Context validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
