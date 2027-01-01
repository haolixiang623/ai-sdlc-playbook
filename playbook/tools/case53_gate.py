#!/usr/bin/env python3
"""Case 53 gate: turn alert-only findings into an idempotent task event.

Input is a JSON object on stdin. The gate is intentionally strict: incomplete
proof or a frozen dispatch state blocks creation. A successful result contains
one deterministic task payload that a dispatcher can create exactly once using
``idempotency_key``.
"""

import hashlib
import json
import sys
from datetime import datetime, timezone

REQUIRED_PROOF = (
    "checkpoint",
    "stale_pending",
    "heartbeat_same_stop",
    "dual_circuit_breaker",
    "no_idle_slot",
)


def fail(reason, details=None):
    result = {"status": "BLOCKED", "reason": reason}
    if details:
        result["details"] = details
    return result


def stable_key(finding):
    raw = json.dumps(
        {
            "source": finding["source"],
            "subject": finding["subject"],
            "category": finding["category"],
        },
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return "case53:" + hashlib.sha256(raw).hexdigest()[:24]


def evaluate(payload, now=None):
    if not isinstance(payload, dict):
        return fail("invalid_input", "payload must be an object")
    finding = payload.get("finding")
    if not isinstance(finding, dict):
        return fail("invalid_input", "finding must be an object")
    missing = [key for key in REQUIRED_PROOF if finding.get(key) is not True]
    if missing:
        return fail("incomplete_evidence", missing)
    if finding.get("dispatch_frozen") is True:
        return fail("dispatch_frozen")
    if finding.get("severity") not in {"high", "critical"}:
        return fail("not_actionable", "severity must be high or critical")
    for key in ("source", "subject", "category"):
        if not isinstance(finding.get(key), str) or not finding[key].strip():
            return fail("invalid_input", f"finding.{key} must be non-empty")

    key = stable_key(finding)
    return {
        "status": "CREATE_TASK",
        "idempotency_key": key,
        "task": {
            "title": f"Case 53 follow-up: {finding['subject']}",
            "category": finding["category"],
            "severity": finding["severity"],
            "source": finding["source"],
            "evidence": {name: True for name in REQUIRED_PROOF},
            "created_at": (now or datetime.now(timezone.utc)).isoformat(),
        },
    }


def self_test():
    base = {
        "source": "watchdog",
        "subject": "task-123",
        "category": "stale-pending",
        "severity": "high",
        "checkpoint": True,
        "stale_pending": True,
        "heartbeat_same_stop": True,
        "dual_circuit_breaker": True,
        "no_idle_slot": True,
        "dispatch_frozen": False,
    }
    cases = [
        ("complete evidence creates task", {"finding": base}, "CREATE_TASK"),
        ("missing evidence blocks", {"finding": {**base, "checkpoint": False}}, "BLOCKED"),
        ("freeze blocks", {"finding": {**base, "dispatch_frozen": True}}, "BLOCKED"),
        ("low severity blocks", {"finding": {**base, "severity": "low"}}, "BLOCKED"),
    ]
    for name, payload, expected in cases:
        actual = evaluate(payload, now=datetime(2027, 1, 1, tzinfo=timezone.utc))["status"]
        if actual != expected:
            raise AssertionError(f"{name}: expected {expected}, got {actual}")
    first = evaluate({"finding": base}, now=datetime(2027, 1, 1, tzinfo=timezone.utc))
    second = evaluate({"finding": {**base}}, now=datetime(2027, 1, 2, tzinfo=timezone.utc))
    if first["idempotency_key"] != second["idempotency_key"]:
        raise AssertionError("idempotency key changed for the same finding")
    print("case53 gate self-test passed: 4 decisions + idempotency")


def main(argv=None):
    if argv == ["--self-test"]:
        self_test()
        return 0
    try:
        payload = json.load(sys.stdin)
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        result = fail("invalid_input", str(exc))
    else:
        result = evaluate(payload)
    json.dump(result, sys.stdout, ensure_ascii=False, sort_keys=True)
    sys.stdout.write("\n")
    return 0 if result["status"] == "CREATE_TASK" else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
