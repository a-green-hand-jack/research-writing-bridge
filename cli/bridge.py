"""Domain-neutral reference checks for Bridge contracts."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
MATRIX = ROOT / "compatibility" / "matrix.json"


def canonical_json(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode("utf-8")


def payload_checksum(payload: Any) -> str:
    return "sha256:" + hashlib.sha256(canonical_json(payload)).hexdigest()


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def result(ok: bool, code: str, summary: str, **extra: Any) -> int:
    print(json.dumps({"ok": ok, "code": code, "summary": summary, **extra}, indent=2, sort_keys=True))
    return 0 if ok else 1


def require_fields(data: dict[str, Any], fields: list[str]) -> list[str]:
    return [field for field in fields if field not in data]


def validate_snapshot(path: Path) -> int:
    data = load_json(path)
    required = [
        "protocol_version",
        "snapshot_id",
        "source_repo",
        "source_commit",
        "source_dirty",
        "created_at",
        "producer",
        "serialization",
        "checksum",
        "payload",
    ]
    missing = require_fields(data, required)
    errors: list[str] = [f"missing:{field}" for field in missing]
    if data.get("protocol_version") != "evidence_snapshot/v1":
        errors.append("protocol_version")
    if data.get("source_dirty") is not False:
        errors.append("source_dirty_must_be_false")
    if "source_commit" in data and not str(data["source_commit"]):
        errors.append("source_commit_empty")

    payload = data.get("payload")
    if isinstance(payload, dict):
        for field in ["claims", "evidence", "results", "artifacts"]:
            if field not in payload:
                errors.append(f"payload_missing:{field}")
        expected = payload_checksum(payload)
        if data.get("checksum") != expected:
            errors.append("checksum_mismatch")
        errors.extend(check_references(payload))
    else:
        errors.append("payload_not_object")

    return result(not errors, "snapshot.validate", "snapshot validation complete", path=str(path), errors=errors)


def check_references(payload: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    claim_ids = {item.get("id") for item in payload.get("claims", []) if isinstance(item, dict)}
    evidence_ids = {item.get("id") for item in payload.get("evidence", []) if isinstance(item, dict)}
    result_ids = {item.get("id") for item in payload.get("results", []) if isinstance(item, dict)}

    for evidence in payload.get("evidence", []):
        for claim_id in evidence.get("claim_ids", []):
            if claim_id not in claim_ids:
                errors.append(f"dangling_evidence_claim:{evidence.get('id')}:{claim_id}")
    for result in payload.get("results", []):
        for evidence_id in result.get("evidence_ids", []):
            if evidence_id not in evidence_ids:
                errors.append(f"dangling_result_evidence:{result.get('id')}:{evidence_id}")
        if result.get("state") == "planned" and result.get("verification_state") == "verified":
            errors.append(f"planned_result_marked_verified:{result.get('id')}")
    for artifact in payload.get("artifacts", []):
        for result_id in artifact.get("result_ids", []):
            if result_id not in result_ids:
                errors.append(f"dangling_artifact_result:{artifact.get('id')}:{result_id}")
    return errors


def validate_message(path: Path) -> int:
    data = load_json(path)
    version = data.get("protocol_version")
    if version == "evidence_request/v1":
        required = [
            "request_id",
            "source_writing_repo",
            "source_writing_commit",
            "target_research_repo",
            "paper_context",
            "request_type",
            "question",
            "acceptance_criteria",
            "status",
        ]
        allowed_status = {
            "draft",
            "submitted",
            "accepted",
            "rejected",
            "needs-clarification",
            "resolved",
            "cancelled",
        }
        errors = [f"missing:{field}" for field in require_fields(data, required)]
        if data.get("status") not in allowed_status:
            errors.append("status")
        if not data.get("acceptance_criteria"):
            errors.append("acceptance_criteria_empty")
        return result(not errors, "message.validate", "evidence_request validation complete", path=str(path), errors=errors)

    if version == "publication_receipt/v1":
        required = [
            "receipt_id",
            "writing_repo",
            "writing_commit",
            "snapshot_id",
            "research_source_commit",
            "consumed_ids",
            "paper_surface",
            "wording_strength",
            "display_policy",
            "status",
        ]
        errors = [f"missing:{field}" for field in require_fields(data, required)]
        if not data.get("consumed_ids"):
            errors.append("consumed_ids_empty")
        return result(not errors, "message.validate", "publication_receipt validation complete", path=str(path), errors=errors)

    return result(False, "message.validate", "unknown message protocol", path=str(path), errors=["protocol_version"])


def diff_snapshot(old_path: Path, new_path: Path) -> int:
    old = load_json(old_path)["payload"]
    new = load_json(new_path)["payload"]
    changes: dict[str, Any] = {}
    for collection in ["claims", "evidence", "results", "artifacts"]:
        old_items = {item["id"]: item for item in old.get(collection, [])}
        new_items = {item["id"]: item for item in new.get(collection, [])}
        changes[collection] = {
            "added": sorted(set(new_items) - set(old_items)),
            "removed": sorted(set(old_items) - set(new_items)),
            "changed": sorted(key for key in set(old_items) & set(new_items) if old_items[key] != new_items[key]),
        }
    return result(True, "snapshot.diff", "snapshot semantic diff complete", changes=changes)


def compatibility_check(pins: list[str]) -> int:
    requested = dict(pin.split("=", 1) for pin in pins)
    matrix = load_json(MATRIX)
    for entry in matrix["entries"]:
        if all(str(entry.get(key)) == value for key, value in requested.items()):
            ok = entry["status"] == "supported"
            return result(ok, "compatibility.check", f"compatibility is {entry['status']}", entry=entry)
    return result(False, "compatibility.check", "no compatibility entry found", requested=requested)


def fixture_runner() -> int:
    checks = [
        validate_snapshot(ROOT / "fixtures/protocol/evidence_snapshot/v1/minimal-valid.json"),
        validate_message(ROOT / "fixtures/protocol/evidence_request/v1/valid-request.json"),
        validate_message(ROOT / "fixtures/protocol/publication_receipt/v1/valid-receipt.json"),
    ]
    invalid = validate_snapshot(ROOT / "fixtures/protocol/evidence_snapshot/v1/invalid-checksum.json")
    ok = all(code == 0 for code in checks) and invalid == 1
    return result(ok, "fixture-runner", "fixture run complete", valid_exit_codes=checks, invalid_checksum_exit_code=invalid)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="bridge")
    sub = parser.add_subparsers(dest="command", required=True)

    validate = sub.add_parser("validate")
    validate_sub = validate.add_subparsers(dest="kind", required=True)
    snapshot = validate_sub.add_parser("snapshot")
    snapshot.add_argument("path", type=Path)
    message = validate_sub.add_parser("message")
    message.add_argument("path", type=Path)

    diff = sub.add_parser("diff")
    diff_sub = diff.add_subparsers(dest="kind", required=True)
    diff_snapshot_cmd = diff_sub.add_parser("snapshot")
    diff_snapshot_cmd.add_argument("old", type=Path)
    diff_snapshot_cmd.add_argument("new", type=Path)

    compatibility = sub.add_parser("compatibility")
    compatibility_sub = compatibility.add_subparsers(dest="kind", required=True)
    compatibility_cmd = compatibility_sub.add_parser("check")
    compatibility_cmd.add_argument("pins", nargs="+")

    sub.add_parser("fixture-runner")

    args = parser.parse_args(argv)
    if args.command == "validate" and args.kind == "snapshot":
        return validate_snapshot(args.path)
    if args.command == "validate" and args.kind == "message":
        return validate_message(args.path)
    if args.command == "diff" and args.kind == "snapshot":
        return diff_snapshot(args.old, args.new)
    if args.command == "compatibility" and args.kind == "check":
        return compatibility_check(args.pins)
    if args.command == "fixture-runner":
        return fixture_runner()
    return 2


if __name__ == "__main__":
    sys.exit(main())
