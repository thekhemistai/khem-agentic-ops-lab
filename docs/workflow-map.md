# Lead Triage Workflow Map

**Related:** [[../README.md]] · [[openclaw-khem-case-study.md]] · [[../data/sample_leads.json]]

---

## Purpose

This workflow demonstrates a small AiBusinessCopilot-style pattern: turn messy incoming business inquiries into clear next actions without letting AI make customer-facing decisions on its own.

## Flow

```text
Incoming message
  -> Normalize fields
  -> Score urgency
  -> Classify request type
  -> Recommend next action
  -> Draft response
  -> Human reviews and edits
  -> Owner sends or schedules follow-up
```

## Human Approval Boundary

The system can draft, summarize, and prioritize. It should not:

- promise pricing
- confirm appointments
- send customer messages automatically
- make safety-critical decisions
- override the business owner

## Inputs

- customer name
- channel
- message
- requested timeframe
- location

## Outputs

- urgency level
- request type
- recommended next action
- draft reply
- notes for human review

## Why This Is Useful

For small service businesses, the first leak is often not the service itself. It is missed follow-up, unclear notes, slow replies, or scattered messages across calls, texts, forms, and email. A small workflow like this can make the owner faster without pretending the AI should run the business.

---

## See Also

- [[../README.md|Khem Agentic Ops Lab]]
- [[openclaw-khem-case-study.md|OpenClaw / Khem case study]]
- [[../data/sample_leads.json|Sample lead data]]

