# Scope Model — Output Template (customize per project)

Every scope model deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Scope Model — <Initiative or Release>

## 1. Metadata
| Field | Value |
|---|---|
| Initiative / release | <name and target horizon> |
| Primary objective | <one-sentence outcome the scope enables> |
| Target users | <user groups / personas> |
| Prepared by | <name (role)> |
| Date | <YYYY-MM-DD> |
| Version | <vN.N> |
| Source material | <business case / prior scope / interviews> |
| Baseline status | <draft / proposed / baselined> |

## 2. Scope Items by Dimension
| ID | Dimension | Item | Classification | Rationale |
|---|---|---|---|---|
| SC-01 | <business process / system / data / user group / integration / release / geography / channel> | <specific item> | <In scope / Out of scope / Future phase / Unresolved> | <why> |

## 3. Non-Goals (Explicit Exclusions)
| ID | Non-goal | Rationale | Risk if re-entered |
|---|---|---|---|
| NG-01 | <explicitly excluded outcome> | <why excluded> | <implication> |

## 4. Assumptions, Constraints, and Dependencies
| ID | Type | Statement | Owner | Impact if invalid |
|---|---|---|---|---|
| AC-01 | <assumption / constraint / dependency> | <clear statement> | <name> | <impact and route> |

## 5. Boundary Options (if scope is contested)
| Option | Description | Pros | Cons | Recommended? |
|---|---|---|---|---|
| O-A | Minimum viable | <…> | <…> | <Y / N> |
| O-B | Target | <…> | <…> | <Y / N> |
| O-C | Expanded | <…> | <…> | <Y / N> |

## 6. Diagram
```mermaid
flowchart TB
    subgraph IN["In Scope"]
        direction TB
        I1["<Item 1>"]
        I2["<Item 2>"]
        I3["<Item 3>"]
        I4["<Item 4>"]
    end

    subgraph FUT["Future Phase"]
        direction TB
        F1["<Deferred item 1>"]
        F2["<Deferred item 2>"]
    end

    subgraph OUT["Out of Scope"]
        direction TB
        O1["<Excluded item 1>"]
        O2["<Excluded item 2>"]
    end

    subgraph UNR["Unresolved"]
        direction TB
        U1["<Open item 1>"]
    end
```

## 7. Scope-Change Triggers
| ID | Trigger | Route | Owner |
|---|---|---|---|
| T-01 | <event that forces re-baseline> | <change-control forum> | <name> |

## 8. Open Questions and Follow-ups
| ID | Question or follow-up | Owner | Due date |
|---|---|---|---|
| Q-01 | <question> | <name> | <YYYY-MM-DD> |

## 9. Review and Sign-off
- **Reviewers:** <names and roles>
- **Review deadline:** <YYYY-MM-DD>
- **Sign-off status:** <draft / under review / approved>
- **Channel for corrections:** <email / tool / thread>
````
