"""Lead triage demo for small-service-business intake.

This is intentionally simple and public-safe. It shows the operating pattern:
classify messy input, recommend a next step, draft a response, and keep a
human approval gate before anything customer-facing is sent.
"""

from __future__ import annotations

import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


URGENT_TERMS = {
    "asap",
    "emergency",
    "locked out",
    "today",
    "now",
    "urgent",
    "same day",
}

ESTIMATE_TERMS = {
    "estimate",
    "quote",
    "price",
    "cost",
}

SCHEDULING_TERMS = {
    "schedule",
    "appointment",
    "this week",
    "tomorrow",
    "come out",
}

INSTALL_TERMS = {
    "install",
    "smart lock",
    "setup",
}


@dataclass(frozen=True)
class Lead:
    name: str
    channel: str
    location: str
    timeframe: str
    message: str


@dataclass(frozen=True)
class TriageResult:
    name: str
    urgency: str
    request_type: str
    next_action: str
    draft_reply: str
    review_note: str


def contains_any(text: str, terms: Iterable[str]) -> bool:
    lower_text = text.lower()
    return any(term in lower_text for term in terms)


def classify_urgency(lead: Lead) -> str:
    combined = f"{lead.timeframe} {lead.message}"
    if "not urgent" in combined.lower() or "no rush" in combined.lower():
        return "low"
    if contains_any(combined, URGENT_TERMS):
        return "high"
    if contains_any(combined, SCHEDULING_TERMS):
        return "medium"
    return "low"


def classify_request(lead: Lead) -> str:
    combined = f"{lead.timeframe} {lead.message}"
    if contains_any(combined, INSTALL_TERMS):
        return "install consultation"
    if contains_any(combined, ESTIMATE_TERMS):
        return "estimate request"
    if contains_any(combined, SCHEDULING_TERMS):
        return "scheduling request"
    return "general inquiry"


def recommend_action(urgency: str, request_type: str) -> str:
    if urgency == "high":
        return "Call or text back immediately and confirm availability before quoting."
    if request_type == "estimate request":
        return "Collect job details, confirm service area, and prepare an estimate range for review."
    if request_type == "install consultation":
        return "Ask for lock model, door type, photos if available, and desired install window."
    return "Reply with a short clarification question and offer the next available scheduling window."


def draft_reply(lead: Lead, urgency: str, request_type: str) -> str:
    greeting = f"Hi {lead.name}, thanks for reaching out."
    if urgency == "high":
        return (
            f"{greeting} I saw that this may need same-day help in {lead.location}. "
            "I am checking availability now. What is the best number to reach you, "
            "and are you safe where you are?"
        )
    if request_type == "estimate request":
        return (
            f"{greeting} I can help get this organized. To prepare a useful estimate "
            "for review, can you send the number of locks/doors, any photos, and your "
            "preferred timing?"
        )
    if request_type == "install consultation":
        return (
            f"{greeting} Smart lock installs depend on the lock model and door setup. "
            "Can you send the model you are considering, a photo of the current lock, "
            "and your ideal install window?"
        )
    return (
        f"{greeting} I can help route this. Can you share a little more detail about "
        "what you need and when you would like it handled?"
    )


def triage_lead(lead: Lead) -> TriageResult:
    urgency = classify_urgency(lead)
    request_type = classify_request(lead)
    return TriageResult(
        name=lead.name,
        urgency=urgency,
        request_type=request_type,
        next_action=recommend_action(urgency, request_type),
        draft_reply=draft_reply(lead, urgency, request_type),
        review_note="Human review required before sending. Verify availability, pricing, and safety details.",
    )


def load_leads(path: Path) -> list[Lead]:
    raw_items = json.loads(path.read_text(encoding="utf-8"))
    return [Lead(**item) for item in raw_items]


def render_result(result: TriageResult) -> str:
    return "\n".join(
        [
            f"## {result.name}",
            f"- Urgency: {result.urgency}",
            f"- Request type: {result.request_type}",
            f"- Next action: {result.next_action}",
            f"- Draft reply: {result.draft_reply}",
            f"- Review note: {result.review_note}",
        ]
    )


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    if len(args) != 1:
        print("Usage: python3 -m src.lead_triage data/sample_leads.json", file=sys.stderr)
        return 2

    leads = load_leads(Path(args[0]))
    results = [triage_lead(lead) for lead in leads]
    print("# Lead Triage Results\n")
    print("\n\n".join(render_result(result) for result in results))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
