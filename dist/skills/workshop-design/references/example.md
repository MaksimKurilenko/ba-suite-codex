# Workshop Design — Worked Example (reference only)

````markdown
# Workshop Design — To-Be Claims Triage Process Design Workshop

## 1. Workshop Metadata
| Field | Value |
|---|---|
| Workshop title | To-Be Claims Triage Process Design Workshop |
| Primary objective | Agree the to-be triage process steps and ownership boundaries between Claims Ops and the new portal automation layer |
| Decision(s) to close | (1) Which triage steps are automated vs. human-handled; (2) Escalation path and SLA for edge cases; (3) Ownership of the triage decision log |
| Date / time | 2026-07-08 09:00–12:30, GMT+2 |
| Duration | 210 min (incl. 30 min buffer) |
| Location / platform | Miro (virtual) + MS Teams — link: teams.microsoft.com/meet/claims-workshop-jul8 |
| Facilitator | M. Kurilenko (Lead BA) — facilitates the live session and manages in-session dynamics |
| Version | 1.0.0 |

## 2. Participants and Roles
| Name | Organization / Team | Role in Session | Notes |
|---|---|---|---|
| M. Kurilenko | BA Practice | Facilitator | Human BA — runs the session |
| S. Weber | Claims Portal, Product | Scribe | Captures decisions, action items, parking lot |
| H. Santos | Claims Division | Decision-maker | SVP authority to close automation boundary disputes |
| L. Ortiz | Claims Operations | SME — ops process | Must attend; informal gatekeeper for ops team view |
| R. Chen | Engineering | SME — portal automation | Advises on technical feasibility in real time |
| N. Abade | Compliance | SME — regulatory constraints | Available 09:00–10:30 only; must cover regulatory agenda items first |
| K. Moraes | Broker Relations | Observer | Represents external broker perspective; no vote |

## 3. Agenda
| # | Time | Duration (min) | Topic | Activity Type | Facilitation Questions | Expected Output |
|---|---|---|---|---|---|---|
| 1 | 09:00–09:15 | 15 | Welcome, objectives, ground rules | Facilitator presentation | N/A | Shared understanding of workshop objective; ground rules agreed |
| 2 | 09:15–09:45 | 30 | AS-IS triage process walk-through | Structured walkthrough (L. Ortiz leads, BA facilitates) | "Which steps add clear value?" / "Where do handoffs break down today?" / "What exceptions never fit the standard path?" | Annotated AS-IS process map with pain points and exceptions highlighted |
| 3 | 09:45–10:30 | 45 | Automation boundary design | Silent brainstorm → affinity mapping on Miro | "Which triage decisions need human judgment and why?" / "What data would the portal need to automate this step reliably?" / "What is the risk of a false automation here?" | Draft automation boundary: list of steps marked Automate / Human / Hybrid with rationale |
| 4 | 10:30–10:45 | 15 | Compliance and regulatory constraints | Structured Q&A (N. Abade, must close by 10:30) | "Which triage outcomes trigger a regulatory reporting obligation?" / "Does automating this step create an audit gap?" | Compliance constraint list; N. Abade sign-off on automation boundary for regulated flows |
| 5 | 10:45–11:00 | 15 | Break + facilitator consolidation | — | — | — |
| 6 | 11:00–11:45 | 45 | Escalation path and SLA design | Whiteboard mapping + dot-vote | "What triggers an escalation out of standard triage?" / "Who owns the escalation decision?" / "What SLA is realistic given ops capacity?" | Agreed escalation trigger list; draft SLA targets; ownership named |
| 7 | 11:45–12:00 | 15 | Triage decision log ownership | Facilitated discussion + force decision | "Who is accountable for the accuracy of the decision log?" / "How long must it be retained?" | Named decision log owner; retention policy agreed |
| 8 | 12:00–12:20 | 20 | Decision capture and close | Facilitator-led review of Miro decision board | "Are we committing to these decisions today?" / "What remains open — who owns it and by when?" | Signed-off decision log with 3 closed decisions; open items list with owners and dates |
| — | 12:20–12:30 | 10 | Buffer / overrun | — | — | — |

## 4. Materials Checklist
| # | Item | Format | Owner | Ready by |
|---|---|---|---|---|
| 1 | AS-IS claims triage process map (pre-read) | Miro board (view link shared) | L. Ortiz | 2026-07-04 |
| 2 | Open assumptions and questions log | Confluence page — link in Teams invite | M. Kurilenko | 2026-07-04 |
| 3 | Regulatory triage obligations summary | PDF — 2 pages | N. Abade | 2026-07-04 |
| 4 | Blank workshop decision log template | Google Doc in shared drive | S. Weber (Scribe) | 2026-07-08 09:00 |
| 5 | Miro automation boundary board (pre-built template) | Miro — facilitator sets up | M. Kurilenko | 2026-07-07 |
| 6 | Dot-vote stickers (Miro native) | Virtual — Miro | M. Kurilenko | 2026-07-08 09:00 |
| 7 | Teams meeting with breakout rooms enabled | Teams — IT to confirm | M. Kurilenko | 2026-07-07 |

## 5. Post-Workshop Handoff
| Deliverable | Description | Owner | Deadline | Feeds into |
|---|---|---|---|---|
| Workshop summary & decision log | Cleaned decision log with 3 decisions confirmed, open items list, and parking lot | S. Weber | 2026-07-09 EOD | BRD section 4 (process requirements), RTM |
| Scenario seeds | Draft scenario inputs derived from edge cases and exceptions surfaced in item 3 | M. Kurilenko | 2026-07-11 | A7 scenario analysis (chain C28) |
| Updated to-be triage process map | Miro board updated to reflect automation boundary decisions | L. Ortiz (ops review) + R. Chen (tech review) | 2026-07-14 | A5 process model, chain C29 |
| Compliance constraint register | Structured list of regulatory triage obligations with automation flags | N. Abade | 2026-07-10 | NFR section (compliance), A11 |

**Handoff note:** Immediately after the session, M. Kurilenko circulates the draft decision log to all participants within 24 hours for a 48-hour silent review. Any objections must be raised in writing. Unresolved objections are escalated to H. Santos (decision-maker) by 2026-07-11. The scribe (S. Weber) retains the raw Miro board as the audit trail; the cleaned summary is the official record filed in Confluence under Claims Portal Phase-2 / Elicitation.
````
