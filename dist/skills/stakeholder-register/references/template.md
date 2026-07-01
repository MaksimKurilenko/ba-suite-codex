# Stakeholder Register — Output Template (customize per project)

Every stakeholder register deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Stakeholder Register — <Initiative>

## 1. Metadata
| Field | Value |
|---|---|
| Initiative | <name> |
| Register version | <semver> |
| Last refreshed | <YYYY-MM-DD> |
| Next review | <YYYY-MM-DD> |
| Owner | <name, role> |
| Sponsor | <name, role> |
| Confidentiality | <public / internal / restricted> |
| Scope | <what organizational scope this register covers> |

## 2. Stakeholder Entries
| ID | Name | Role / title | Organization unit | Category | Initiative role | Decision right | Influence | Attitude | Availability | Engagement tag |
|---|---|---|---|---|---|---|---|---|---|---|
| STK-01 | <name or TBC> | <title> | <unit> | <decision maker / SME / end user / operational owner / control / delivery partner / external> | <what they do in this initiative> | <Approve / Advise / Contribute / Inform / Monitor> | <High / Med / Low — formal + informal> | <Champion / Supportive / Neutral / Skeptical / Opposed — evidence level H/M/L> | <available / gatekept / delegated> | <Approve / Consult / Contribute / Inform / Monitor> |

## 3. Coverage Gap Analysis
| ID | Missing / underrepresented category | Why it matters | Evidence of absence | Mitigation action | Owner | Due date |
|---|---|---|---|---|---|---|
| GAP-01 | <e.g., external auditor voice> | <risk of blindspot> | <no current contact> | <identify candidate + onboard> | <name> | <YYYY-MM-DD> |

## 4. Champions, Blockers, and Gatekeepers
| ID | Stakeholder (STK-XX) | Role | Evidence | Intervention | Owner | Review date |
|---|---|---|---|---|---|---|
| CB-01 | STK-03 | <Champion / Blocker / Gatekeeper> | <specific behaviour> | <strengthen support / reduce resistance / route around gatekeeper> | <name> | <YYYY-MM-DD> |

## 5. Access, Availability, and Single-Point-of-Failure Risks
| ID | Risk | Stakeholder (STK-XX) | Impact if unavailable | Backup / proxy | Owner | Mitigation |
|---|---|---|---|---|---|---|
| AV-01 | <single SME for regulated flow> | STK-04 | <blocks validation> | <name / None> | <name> | <train backup / document SOP> |

## 6. Engagement Plan Summary
| Engagement tag | Cadence | Channel | Expected response SLA | Owner |
|---|---|---|---|---|
| Approve | <per-milestone> | <email + decision log> | <3 business days> | <name> |
| Consult | <bi-weekly> | <interview / review session> | <5 business days> | <name> |
| Contribute | <sprint-aligned> | <backlog refinement> | <same sprint> | <name> |
| Inform | <monthly digest> | <newsletter> | <N/A> | <name> |
| Monitor | <quarterly> | <dashboard / digest> | <N/A> | <name> |

## 7. Register Maintenance and Refresh
- **Trigger events for update:** <e.g., org change, escalation, sponsor change, milestone completion>
- **Refresh owner:** <name>
- **Acknowledgement rule:** <who must confirm register accuracy each cycle>
- **Distribution:** <list>
````
