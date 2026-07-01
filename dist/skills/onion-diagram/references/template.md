# Onion Diagram — Output Template (customize per project)

Every onion diagram deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Onion Diagram — <Initiative or Product>

## 1. Metadata
| Field | Value |
|---|---|
| Initiative / product | <name> |
| Core / nucleus | <team, product, or decision center at the center> |
| Purpose of layering | <operational proximity / influence distance / governance layers / access pathways> |
| Prepared by | <name (role)> |
| Date | <YYYY-MM-DD> |
| Version | <vN.N> |
| Source material | <stakeholder register / interviews / prior analysis> |
| Confidentiality | <public / internal / restricted> |

## 2. Layer Definitions
| Layer | Label | Definition | Engagement depth |
|---|---|---|---|
| L1 | Core delivery | <team at center of delivery> | <daily, high-detail> |
| L2 | Enterprise / adjacent | <adjacent teams and influencers> | <weekly, working-level detail> |
| L3 | Extended / governance | <governance bodies, functional owners> | <cadence, decision-focused> |
| L4 | External / environmental | <external bodies, regulators, vendors> | <formal, summarized> |

## 3. Stakeholders by Layer
| ID | Layer | Stakeholder | Role | Engagement owner | Notes |
|---|---|---|---|---|---|
| S-01 | L1 | <name / group> | <role> | <BA or PO> | <dual role? key constraint?> |

## 4. Gatekeepers, Approval Paths, and Bottleneck Risks
| ID | Layer boundary | Gatekeeper | Access friction | Impact | Primary route | Contingency / fast-path |
|---|---|---|---|---|---|---|
| G-01 | <L-X to L-Y> | <name / role> | <why friction> | <H/M/L + note> | <forum / ceremony> | <delegate, pre-brief, escalation> |

## 5. Diagram
```mermaid
flowchart TB
    subgraph L4["L4 — External / Environmental"]
        direction TB
        subgraph L3["L3 — Extended / Governance"]
            direction TB
            subgraph L2["L2 — Enterprise / Adjacent"]
                direction TB
                subgraph L1["L1 — Core Delivery"]
                    CORE(("<Core Team / Product>"))
                end
                A1["<Adjacent team 1>"]
                A2["<Adjacent team 2>"]
            end
            G1["<Governance body 1>"]
            G2["<Functional owner>"]
        end
        X1["<External body / regulator>"]
        X2["<Vendor / partner>"]
    end
```

## 6. Engagement Plan by Layer
| Layer | Cadence | Format | Information depth | Owner |
|---|---|---|---|---|
| L1 | <e.g., daily> | <standup, working session> | <full detail> | <name> |
| L2 | <e.g., weekly> | <working group> | <working-level> | <name> |
| L3 | <e.g., biweekly> | <steering / governance> | <decision-focused> | <name> |
| L4 | <as-needed> | <formal submission> | <summary> | <name> |

## 7. Open Questions and Follow-ups
| ID | Question or follow-up | Owner | Due date |
|---|---|---|---|
| Q-01 | <question> | <name> | <YYYY-MM-DD> |

## 8. Review and Sign-off
- **Reviewers:** <names and roles>
- **Review deadline:** <YYYY-MM-DD>
- **Sign-off status:** <draft / under review / approved>
- **Channel for corrections:** <email / tool / thread>
````
