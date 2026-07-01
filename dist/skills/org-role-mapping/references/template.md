# Org Role Mapping — Output Template (customize per project)

Every role-mapping deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Org Role Mapping — <Function or Initiative>

## 1. Metadata
| Field | Value |
|---|---|
| Function / initiative | <name> |
| Strategic outcome supported | <one-sentence outcome> |
| Prepared by | <name (role)> |
| Date | <YYYY-MM-DD> |
| Version | <vN.N> |
| Source material | <strategy doc / RACI audit / interviews> |
| Confidentiality | <public / internal / restricted> |

## 2. Role Charters
| ID | Role | Mission | Responsibilities | Decision rights | Artefact ownership | Backup coverage |
|---|---|---|---|---|---|---|
| R-01 | <role title> | <one sentence> | <bulleted responsibilities> | <what this role decides alone> | <docs / ceremonies / systems> | <backup role> |

## 3. Decision Rights (RACI-style)
| Decision | Driver (D) | Approver (A) | Consulted (C) | Informed (I) |
|---|---|---|---|---|
| <decision> | R-XX | R-XX | R-XX | R-XX |

## 4. Interaction Contracts
| ID | Interaction | Parties | Cadence | SLA / output | Escalation path |
|---|---|---|---|---|---|
| IX-01 | <handoff or ceremony> | R-IDs | <cadence> | <output / response time> | <who to escalate to> |

## 5. Diagram
```mermaid
flowchart TD
    LEAD["<Function Lead>"]
    LEAD --> R1["R-01 <Role>"]
    LEAD --> R2["R-02 <Role>"]
    LEAD --> R3["R-03 <Role>"]
    R1 --> R4["R-04 <Role>"]
    R2 --> R5["R-05 <Role>"]
    R3 --> R6["R-06 <Role>"]

    R1 -. interface .- R2
    R2 -. interface .- R3
    R4 -. backup .- R5
```

## 6. Gaps, Overlaps, and Coverage Risks
| ID | Type | Description | Owner | Remediation |
|---|---|---|---|---|
| G-01 | <gap / overlap / single-point-of-failure> | <description> | <name> | <action> |

## 7. Hiring, Onboarding, and Governance Implications
| ID | Area | Implication | Owner |
|---|---|---|---|
| IM-01 | <hiring / onboarding / governance / compensation> | <what must change> | <name> |

## 8. Success Measures for the Role Map
| ID | Measure | Target | Review cadence | Owner |
|---|---|---|---|---|
| M-01 | <decision latency / handoff defects / unresolved ownership / onboarding clarity> | <target> | <cadence> | <name> |

## 9. Open Questions and Follow-ups
| ID | Question or follow-up | Owner | Due date |
|---|---|---|---|
| Q-01 | <question> | <name> | <YYYY-MM-DD> |

## 10. Review and Sign-off
- **Reviewers:** <names and roles>
- **Review deadline:** <YYYY-MM-DD>
- **Sign-off status:** <draft / under review / approved>
- **Channel for corrections:** <email / tool / thread>
````
