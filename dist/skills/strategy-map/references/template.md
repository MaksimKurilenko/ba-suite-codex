# Strategy Map — Output Template (customize per project)

Every strategy-map deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Strategy Map — <Strategy or Initiative>

## 1. Metadata
| Field | Value |
|---|---|
| Strategy / initiative | <name> |
| Horizon | <e.g., FY26-FY27> |
| Audience | <board / exec / program / delivery> |
| Prepared by | <name (role)> |
| Date | <YYYY-MM-DD> |
| Version | <vN.N> |
| Source material | <strategy doc / OKRs / prior map> |
| Confidentiality | <public / internal / restricted> |

## 2. Objectives by Perspective
| ID | Perspective | Objective | Measure / proxy | Target | Owner |
|---|---|---|---|---|---|
| F-01 | Financial | <objective> | <KPI> | <target> | <name> |
| C-01 | Customer | <objective> | <KPI> | <target> | <name> |
| P-01 | Internal Process | <objective> | <KPI> | <target> | <name> |
| L-01 | Learning & Growth | <objective> | <capability / readiness measure> | <target> | <name> |

## 3. Causal Links
| ID | From | To | Evidence strength | Rationale |
|---|---|---|---|---|
| K-01 | <ID> | <ID> | <evidenced / hypothesis / thin-ice> | <what operational change drives the downstream outcome> |

## 4. Initiative Attachment
| ID | Initiative | Drives objective(s) | Status | Owner |
|---|---|---|---|---|
| IN-01 | <initiative> | <objective IDs> | <active / planned / at risk> | <name> |

## 5. Diagram
```mermaid
flowchart TB
    subgraph FIN["Financial Perspective"]
        F1["<F-01 Objective>"]
        F2["<F-02 Objective>"]
    end
    subgraph CUS["Customer Perspective"]
        C1["<C-01 Objective>"]
        C2["<C-02 Objective>"]
    end
    subgraph PRO["Internal Process Perspective"]
        P1["<P-01 Objective>"]
        P2["<P-02 Objective>"]
    end
    subgraph LNG["Learning & Growth Perspective"]
        L1["<L-01 Objective>"]
        L2["<L-02 Objective>"]
    end

    L1 --> P1
    L2 --> P2
    P1 --> C1
    P2 --> C2
    C1 --> F1
    C2 --> F2
```

## 6. Sequencing and Dependencies
| ID | Prerequisite | Enables | Rationale |
|---|---|---|---|
| SQ-01 | <objective or initiative ID> | <objective or initiative ID> | <why prerequisite> |

## 7. Thin-Ice Links and Validation Plan
| ID | Link (K-ID) | Risk | Validation experiment | Owner | Due date |
|---|---|---|---|---|---|
| V-01 | K-XX | <what could be wrong> | <experiment / pilot / metric check> | <name> | <YYYY-MM-DD> |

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
