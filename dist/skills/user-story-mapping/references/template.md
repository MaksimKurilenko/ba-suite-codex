# User Story Map — Output Template (customize per project)

Every user story map deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# User Story Map — <Product or Journey>

## 1. Metadata
| Field | Value |
|---|---|
| Product / journey | <name> |
| Primary persona | <persona> |
| Outcome being optimized | <one-sentence outcome> |
| Prepared by | <name (role)> |
| Date | <YYYY-MM-DD> |
| Version | <vN.N> |
| Source material | <interviews / backlog / prior maps> |
| Confidentiality | <public / internal / restricted> |

## 2. Backbone (Epics → Activities → Stories)
| Epic ID | Epic | Activity ID | Activity (backbone step) | Story ID | Story title | Slice |
|---|---|---|---|---|---|---|
| E-01 | <epic> | AC-01 | <activity> | S-01 | <story title> | <MVP / R2 / R3 / Deferred> |

## 3. Release Slices
| Slice | Goal | Included story IDs | Deferred story IDs | Success measure |
|---|---|---|---|---|
| MVP | <what this slice must achieve> | <S-IDs> | <S-IDs> | <measurable outcome> |
| R2 | <…> | <S-IDs> | <S-IDs> | <…> |
| R3 | <…> | <S-IDs> | <S-IDs> | <…> |

## 4. Dependencies and Risk Heat
| ID | Story or activity | Dependency / risk | Type | Owner |
|---|---|---|---|---|
| H-01 | <S-ID or AC-ID> | <description> | <team / integration / NFR / policy> | <name> |

## 5. Diagram
```mermaid
flowchart LR
    A1["AC-01 <Activity 1>"] --> A2["AC-02 <Activity 2>"] --> A3["AC-03 <Activity 3>"] --> A4["AC-04 <Activity 4>"] --> A5["AC-05 <Activity 5>"]

    A1 -.-> S1["S-01 <MVP story>"]
    A2 -.-> S2["S-02 <MVP story>"]
    A3 -.-> S3["S-03 <MVP story>"]
    A4 -.-> S4["S-04 <MVP story>"]
    A5 -.-> S5["S-05 <MVP story>"]
```

## 6. Gaps and Follow-up Discovery
| ID | Gap or question | Owner | Due date |
|---|---|---|---|
| Q-01 | <gap> | <name> | <YYYY-MM-DD> |

## 7. Review and Sign-off
- **Reviewers:** <names and roles>
- **Review deadline:** <YYYY-MM-DD>
- **Sign-off status:** <draft / under review / approved>
- **Channel for corrections:** <email / tool / thread>
````
