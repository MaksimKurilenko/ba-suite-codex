# Value Stream Map — Output Template (customize per project)

Every value stream map deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. The diagram section must contain a valid fenced `mermaid` block. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Value Stream Map — <Stream Name>

## 1. Metadata
| Field | Value |
|---|---|
| Stream name | <name> |
| Scope | <trigger → delivery to customer> |
| Product / service family | <what flows through the stream> |
| Variant | <current-state / future-state / both> |
| Customer definition of value | <explicit value statement> |
| Time unit | <hours / days> |
| Stream owner | <name, role> |
| Analyst | <name> |
| Source evidence | <time study / system logs / interviews> |
| Version | <vX.Y> |
| Status | <draft / reviewed / approved> |

## 2. Process Boxes
| ID | Process step | Actor / team | Systems | Inputs | Outputs |
|---|---|---|---|---|---|
| PB-01 | <step label> | <team> | <system> | <data / item> | <data / item> |

## 3. Timing and Flow Metrics
| ID | Process step | Cycle time (CT) | Process time (PT) | Wait / queue time | %C/A (quality) | Notes |
|---|---|---|---|---|---|---|
| PB-01 | <step> | <value> | <value> | <value> | <%> | <assumption / confidence> |

## 4. Information Flows and Inventory
| ID | Type | From | To | Trigger / signal | Batch size / frequency |
|---|---|---|---|---|---|
| IF-01 | <information / material / inventory> | <PB-XX or external> | <PB-XX or external> | <manual / electronic / scheduled> | <size / cadence> |

## 5. Waste Classification
| ID | Step | Waste type | Description | Metric / proxy | Severity |
|---|---|---|---|---|---|
| W-01 | PB-02 | <delay / handoff / overprocessing / defect / coordination / motion / inventory / overproduction> | <description> | <data point> | <H / M / L> |

## 6. Diagram
```mermaid
flowchart LR
    CUST([Customer demand]) -.-> SUP([Supplier])
    SUP --> PB1[PB-01 Step label<br/>CT ##<br/>PT ##]
    PB1 --> INV1[/Inventory IF-02<br/>qty ##/]
    INV1 --> PB2[PB-02 Step label<br/>CT ##<br/>PT ##]
    PB2 --> INV2[/Inventory IF-03<br/>qty ##/]
    INV2 --> PB3[PB-03 Step label<br/>CT ##<br/>PT ##]
    PB3 --> DEL([Delivery to customer])
    CUST -. info IF-01 .-> PB1
    PB1 -. info .-> PB2
    PB2 -. info .-> PB3
```

## 7. Summary Metrics
| Metric | Current state | Future state | Target date |
|---|---|---|---|
| Total lead time | <value> | <value> | <YYYY-MM-DD> |
| Total process time | <value> | <value> | <YYYY-MM-DD> |
| Process cycle efficiency (PT/LT) | <%> | <%> | <YYYY-MM-DD> |
| First-pass yield | <%> | <%> | <YYYY-MM-DD> |

## 8. Improvement Backlog and Measurement Plan
| ID | Linked waste IDs | Improvement hypothesis | Intervention type | Expected metric delta | Owner | Review cadence |
|---|---|---|---|---|---|---|
| IMP-01 | W-01, W-02 | <if we X, then Y measured by Z> | <automate / simplify / eliminate / rebalance / policy> | <from → to by date> | <name> | <weekly / monthly> |

## 9. Review and Sign-off
- **Reviewers:** <name (role), …>
- **Validation evidence:** <time study / walkthrough date>
- **Sign-off status:** <pending / approved — date>
- **Change control:** <repository path>
````
