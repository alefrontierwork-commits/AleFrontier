"""Gated review pipeline: Phi -> Codex -> Claude -> user -> Claude -> Phi."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
import re
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen


class Status(str, Enum):
    PHI_ANALYZED = "PHI_ANALYZED"
    CODEX_REVIEWED = "CODEX_REVIEWED"
    RESULTS_INTEGRATED = "RESULTS_INTEGRATED"
    CLAUDE_REVIEWED = "CLAUDE_REVIEWED"
    USER_APPROVED = "USER_APPROVED"
    CLAUDE_VERIFIED = "CLAUDE_VERIFIED"
    SANITIZED = "SANITIZED"
    PHI_LEARNING_READY = "PHI_LEARNING_READY"
    NEEDS_REVISION = "NEEDS_REVISION"
    CODEX_BLOCKED = "CODEX_BLOCKED"


@dataclass
class ReviewCase:
    case_id: str
    input_data: dict
    phi_result: dict | None = None
    codex_review: dict | None = None
    integrated_result: dict | None = None
    claude_review: dict | None = None
    user_approval: dict | None = None
    claude_verification: dict | None = None
    learning_data: dict | None = None
    status: Status = Status.PHI_ANALYZED
    history: list[dict] = field(default_factory=list)

    def _move(self, status: Status, detail: dict | None = None):
        self.status = status
        self.history.append({"at": datetime.now(timezone.utc).isoformat(), "status": status.value, "detail": detail or {}})

    def add_codex_review(self, review: dict):
        self._require(Status.PHI_ANALYZED)
        validate_codex_review(review)
        self.codex_review = review
        blocked = any(item.get("severity") in {"HIGH", "CRITICAL"} for item in review.get("findings", []))
        self._move(Status.CODEX_BLOCKED if blocked else Status.CODEX_REVIEWED, review)

    def integrate(self, result: dict):
        self._require(Status.CODEX_REVIEWED)
        self.integrated_result = result
        self._move(Status.RESULTS_INTEGRATED, result)

    def add_claude_review(self, review: dict):
        self._require(Status.RESULTS_INTEGRATED)
        self.claude_review = review
        self._move(Status.CLAUDE_REVIEWED, review)

    def approve(self, approved: bool, note: str = ""):
        self._require(Status.CLAUDE_REVIEWED)
        self.user_approval = {"approved": approved, "note": note}
        self._move(Status.USER_APPROVED if approved else Status.NEEDS_REVISION, self.user_approval)

    def defer(self, note: str = ""):
        self._require(Status.CLAUDE_REVIEWED)
        self.user_approval = {"approved": False, "decision": "DEFERRED", "note": note}
        self._move(Status.NEEDS_REVISION, self.user_approval)

    def complete(self, note: str = ""):
        self._require(Status.PHI_LEARNING_READY)
        self.history.append({"at": datetime.now(timezone.utc).isoformat(), "status": "COMPLETED", "detail": {"note": note}})

    def verify_with_claude(self, verification: dict):
        self._require(Status.USER_APPROVED)
        self.claude_verification = verification
        self._move(Status.CLAUDE_VERIFIED if verification.get("passed") is True else Status.NEEDS_REVISION, verification)

    def sanitize_for_phi(self):
        self._require(Status.CLAUDE_VERIFIED)
        self.learning_data = sanitize(self.integrated_result or {})
        self._move(Status.SANITIZED)

    def mark_phi_learning_ready(self):
        self._require(Status.SANITIZED)
        self._move(Status.PHI_LEARNING_READY)
        return self.learning_data

    def _require(self, expected: Status):
        if self.status != expected:
            raise RuntimeError(f"Invalid transition: {self.status.value} -> expected {expected.value}")

    def to_dict(self) -> dict:
        return {"case_id": self.case_id, "input_data": self.input_data, "phi_result": self.phi_result, "codex_review": self.codex_review, "integrated_result": self.integrated_result, "claude_review": self.claude_review, "user_approval": self.user_approval, "claude_verification": self.claude_verification, "learning_data": self.learning_data, "status": self.status.value, "history": self.history}

    @classmethod
    def from_dict(cls, data: dict):
        case = cls(data["case_id"], data.get("input_data", {}), data.get("phi_result"), status=Status(data.get("status", Status.PHI_ANALYZED)))
        for key in ("codex_review", "integrated_result", "claude_review", "user_approval", "claude_verification", "learning_data", "history"):
            if key in data: setattr(case, key, data[key])
        return case


def gateway_status() -> dict:
    return {"codex_configured": bool(os.getenv("CODEX_REVIEW_URL")), "claude_configured": bool(os.getenv("CLAUDE_REVIEW_URL")), "fail_closed": True}


def sanitize(value):
    if isinstance(value, dict):
        return {key: sanitize(item) for key, item in value.items() if key.lower() not in {"email", "phone", "phone_number", "api_key", "token", "password", "secret"}}
    if isinstance(value, list):
        return [sanitize(item) for item in value]
    if isinstance(value, str):
        value = re.sub(r"\b\d{6}[- ]?\d{7}\b", "[NATIONAL_ID]", value)
        value = re.sub(r"\b\d{3}-\d{2}-\d{4}\b", "[TAX_ID]", value)
        value = re.sub(r"(?:api[_ -]?key|token|password|secret)\s*[:=]\s*\S+", "[SECRET]", value, flags=re.I)
        value = re.sub(r"[\w.+-]+@[\w-]+\.[\w.-]+", "[EMAIL]", value)
        # Keep ISO 8601 timestamps intact.  The phone pattern below otherwise
        # mistakes the time component (for example, ``12:34:56``) for a phone
        # number when it follows a date.
        timestamp_pattern = re.compile(
            r"\b\d{4}-\d{2}-\d{2}[Tt ]\d{2}:\d{2}:\d{2}"
            r"(?:\.\d+)?(?:[Zz]|[+-]\d{2}:?\d{2})?\b"
        )
        timestamps = []
        dates = []
        hashes = []
        opaque_hex_segments = []

        def preserve_timestamp(match):
            timestamps.append(match.group(0))
            return f"__TIMESTAMP_{len(timestamps) - 1}__"

        value = timestamp_pattern.sub(preserve_timestamp, value)
        # Product evidence can legitimately contain an ISO date in a filename,
        # for example ISSUE_AUDIT_2026-09-05.log.  Protect it before the phone
        # pattern, which would otherwise treat the numeric date as a number.
        def preserve_date(match):
            dates.append(match.group(0))
            return f"__DATE_{len(dates) - 1}__"

        value = re.sub(r"(?<!\d)\d{4}-\d{2}-\d{2}(?!\d)", preserve_date, value)
        # Evidence digests are identifiers, not phone numbers. Preserve them so
        # an independent reviewer can compare the exact recorded input hashes.
        def preserve_hash(match):
            hashes.append(match.group(0))
            return f"__SHA256_{len(hashes) - 1}__"

        value = re.sub(r"\b[a-fA-F0-9]{64}\b", preserve_hash, value)
        # Evidence paths include opaque hexadecimal run identifiers.  A run such
        # as ``319f86f31cb448249901eb68d67fd003`` can contain a nine-digit
        # sequence that resembles a phone number, even though it is part of the
        # identifier.  Preserve complete hexadecimal path components before
        # applying phone-number masking so review packets remain traceable.
        def preserve_opaque_hex_segment(match):
            opaque_hex_segments.append(match.group(0))
            return f"__HEXSEGMENT_{len(opaque_hex_segments) - 1}__"

        value = re.sub(r"(?<![A-Za-z0-9])[a-fA-F0-9]{8,}(?![A-Za-z0-9])",
                       preserve_opaque_hex_segment, value)
        value = re.sub(r"(?<![A-Za-z0-9])(?:\+?\d[\d ()-]{7,}\d)(?![A-Za-z0-9])", "[PHONE]", value)
        for index, timestamp in enumerate(timestamps):
            value = value.replace(f"__TIMESTAMP_{index}__", timestamp)
        for index, date in enumerate(dates):
            value = value.replace(f"__DATE_{index}__", date)
        for index, digest in enumerate(hashes):
            value = value.replace(f"__SHA256_{index}__", digest)
        for index, segment in enumerate(opaque_hex_segments):
            value = value.replace(f"__HEXSEGMENT_{index}__", segment)
        return value
    return value


def save_phi_learning_case(case: ReviewCase, path: str | None = None) -> str:
    """Persist only a case that passed every gate, as JSONL."""
    if case.status != Status.PHI_LEARNING_READY:
        raise RuntimeError("Phi learning data is not ready")
    target = Path(path or os.getenv("PHI_LEARNING_FILE", str(Path.home() / "AleFrontier" / "phi_learning.jsonl")))
    target.parent.mkdir(parents=True, exist_ok=True)
    record = {"schema_version": 1, "case_id": case.case_id, "status": case.status.value, "created_at": datetime.now(timezone.utc).isoformat(), "data": case.learning_data}
    existing = load_phi_learning_cases(str(target))
    if not any(item.get("case_id") == case.case_id for item in existing):
        with target.open("a", encoding="utf-8") as stream:
            stream.write(json.dumps(record, ensure_ascii=False) + "\n")
    return str(target)


def load_phi_learning_cases(path: str | None = None) -> list[dict]:
    target = Path(path or os.getenv("PHI_LEARNING_FILE", str(Path.home() / "AleFrontier" / "phi_learning.jsonl")))
    if not target.exists(): return []
    return [json.loads(line) for line in target.read_text(encoding="utf-8").splitlines() if line.strip()]


def save_review_case(case: ReviewCase, path: str | None = None) -> str:
    target = Path(path or (Path.home() / "AleFrontier" / "review_cases.json")); target.parent.mkdir(parents=True, exist_ok=True)
    cases = json.loads(target.read_text(encoding="utf-8")) if target.exists() else {}
    cases[case.case_id] = case.to_dict()
    target.write_text(json.dumps(cases, ensure_ascii=False, indent=2), encoding="utf-8")
    return str(target)


def load_review_case(case_id: str, path: str | None = None) -> ReviewCase | None:
    target = Path(path or (Path.home() / "AleFrontier" / "review_cases.json"))
    if not target.exists(): return None
    data = json.loads(target.read_text(encoding="utf-8"))
    return ReviewCase.from_dict(data[case_id]) if case_id in data else None


def validate_codex_review(review: dict) -> None:
    if not isinstance(review, dict) or review.get("status") != "REVIEWED":
        raise ValueError("Codex review must have status REVIEWED")
    if not isinstance(review.get("findings", []), list):
        raise ValueError("Codex findings must be a list")
    allowed = {"LOW", "MEDIUM", "HIGH", "CRITICAL"}
    if any(not isinstance(item, dict) or item.get("severity") not in allowed for item in review.get("findings", [])):
        raise ValueError("Codex finding severity is invalid")


def request_codex_review(case: ReviewCase) -> dict:
    """Call only an explicitly configured Codex review gateway."""
    url = os.getenv("CODEX_REVIEW_URL")
    if not url:
        return {"status": "CODEX_REVIEW_PENDING", "reason": "CODEX_REVIEW_URL_NOT_CONFIGURED"}
    payload = json.dumps({"case_id": case.case_id, "input": sanitize(case.input_data), "phi_result": sanitize(case.phi_result or {})}).encode()
    request = Request(url, data=payload, headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urlopen(request, timeout=120) as response:
            result = json.loads(response.read().decode())
        return result if isinstance(result, dict) else {"status": "CODEX_INVALID_RESPONSE"}
    except Exception as exc:
        return {"status": "CODEX_REVIEW_FAILED", "error": type(exc).__name__}


def request_claude_review(case: ReviewCase) -> dict:
    """Review only the Codex-integrated result; never the raw input."""
    if case.status != Status.RESULTS_INTEGRATED:
        return {"status": "CLAUDE_REVIEW_BLOCKED", "reason": "INTEGRATION_REQUIRED"}
    url = os.getenv("CLAUDE_REVIEW_URL")
    if not url:
        return {"status": "CLAUDE_REVIEW_PENDING", "reason": "CLAUDE_REVIEW_URL_NOT_CONFIGURED"}
    payload = json.dumps({"case_id": case.case_id, "integrated_result": sanitize(case.integrated_result or {})}).encode()
    request = Request(url, data=payload, headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urlopen(request, timeout=120) as response:
            result = json.loads(response.read().decode())
        return result if isinstance(result, dict) else {"status": "CLAUDE_INVALID_RESPONSE"}
    except Exception as exc:
        return {"status": "CLAUDE_REVIEW_FAILED", "error": type(exc).__name__}


def request_claude_verification(case: ReviewCase) -> dict:
    """Run the final Claude integrity check only after user approval."""
    if case.status != Status.USER_APPROVED:
        return {"status": "CLAUDE_VERIFICATION_BLOCKED", "reason": "USER_APPROVAL_REQUIRED"}
    url = os.getenv("CLAUDE_REVIEW_URL")
    if not url:
        return {"status": "CLAUDE_VERIFICATION_PENDING", "reason": "CLAUDE_REVIEW_URL_NOT_CONFIGURED"}
    payload = json.dumps({
        "case_id": case.case_id,
        "mode": "FINAL_INTEGRITY_CHECK",
        "integrated_result": sanitize(case.integrated_result or {}),
        "claude_review": sanitize(case.claude_review or {}),
        "user_approval": case.user_approval,
    }).encode()
    request = Request(url, data=payload, headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urlopen(request, timeout=120) as response:
            result = json.loads(response.read().decode())
        return result if isinstance(result, dict) else {"status": "CLAUDE_INVALID_RESPONSE"}
    except Exception as exc:
        return {"status": "CLAUDE_VERIFICATION_FAILED", "error": type(exc).__name__}
