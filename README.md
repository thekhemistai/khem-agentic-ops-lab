# Khem Agentic Ops Lab

**Related:** [[docs/openclaw-khem-case-study.md]] · [[docs/workflow-map.md]] · [[data/sample_leads.json]]

---

Small public proof-of-work repo for practical agentic operations: turning messy business inputs into structured next actions, draft outputs, and human-review checkpoints.

This repo is intentionally simple. The goal is not to pretend a tiny script is a full agent platform. The goal is to show the operator pattern behind AiBusinessCopilot and Khem/OpenClaw:

- read messy intake
- classify the situation
- recommend the next operational step
- draft a useful response
- keep a human approval gate before anything customer-facing goes out

## Demo

Run the lead triage example:

```bash
python3 -m src.lead_triage data/sample_leads.json
```

Run tests:

```bash
python3 -m unittest discover -s tests
```

## What It Shows

- Basic Python workflow automation using only the standard library
- A practical small-business use case: lead intake and follow-up
- Human-in-the-loop boundaries for customer communication
- Clear input, decision, output, and verification stages
- Public-safe documentation of the private Khem/OpenClaw operating lab

## Repo Map

| Path | Purpose |
|------|---------|
| `src/lead_triage.py` | CLI and scoring logic for messy lead intake |
| `data/sample_leads.json` | Public-safe sample inquiries |
| `tests/test_lead_triage.py` | Regression tests for the triage logic |
| `docs/openclaw-khem-case-study.md` | Public-safe case study for the private Khem/OpenClaw lab |
| `docs/workflow-map.md` | Simple workflow architecture and safety boundaries |

## Boundary

This is a portfolio/demo repo. It does not contain private OpenClaw code, client data, auth details, internal logs, or production credentials.

---

## See Also

- [[docs/openclaw-khem-case-study.md|OpenClaw / Khem case study]]
- [[docs/workflow-map.md|Lead triage workflow map]]
- [[data/sample_leads.json|Sample lead data]]

