# As-Is / To-Be Analysis — Output Template (customize per project)

Every As-Is / To-Be deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. The diagram section must contain two valid fenced `mermaid` blocks (one AS-IS, one TO-BE). If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# As-Is / To-Be Analysis — <Subject>

## 1. Metadata
| Field | Value |
|---|---|
| Subject | <capability / process / journey> |
| Scope | <start → end boundaries> |
| Analysis lens | <process / capability / journey / mixed> |
| Decision this supports | <what decision the analysis will inform> |
| Business owner | <name, role> |
| Analyst | <name> |
| Source evidence | <interviews / metrics / SOPs / observation> |
| Version | <vX.Y> |
| Status | <draft / reviewed / approved> |

## 2. AS-IS Steps
| ID | Step | Actor | Input | Output | Issue / metric |
|---|---|---|---|---|---|
| AS-01 | <label> | <role / system> | <data> | <data> | <pain point with proxy> |

## 3. TO-BE Steps
| ID | Step | Actor | Input | Output | Outcome target |
|---|---|---|---|---|---|
| TB-01 | <label> | <role / system> | <data> | <data> | <measurable outcome> |

## 4. Diagram

### 4.1 AS-IS
```mermaid
flowchart TD
    A1([Start AS-01]) --> A2[Step AS-02]
    A2 --> A3{Decision AS-03}
    A3 -->|Yes| A4[Step AS-04]
    A3 -->|No| A5[Step AS-05]
    A4 --> A6([End AS-06])
    A5 --> A6
```

### 4.2 TO-BE
```mermaid
flowchart TD
    B1([Start TB-01]) --> B2[Step TB-02]
    B2 --> B3{Decision TB-03}
    B3 -->|Yes| B4[Step TB-04]
    B3 -->|No| B5[Step TB-05]
    B4 --> B6([End TB-06])
    B5 --> B6
```

## 5. Gap Delta
| ID | AS-IS ref | TO-BE ref | Gap type | Description | Severity | Dependencies | Recommended action | Owner |
|---|---|---|---|---|---|---|---|---|
| GAP-01 | AS-03 | TB-03 | <capability / process / data / policy / role / tooling / control> | <what is missing / changing> | <H / M / L + metric> | <GAP-XX or None> | <backlog / roadmap / policy / operating model> | <name> |

## 6. Phased Closure Plan
| Phase | Gaps | Rationale for sequencing | Target outcome | Governance checkpoint |
|---|---|---|---|---|
| Phase 1 | GAP-01, GAP-02 | <mandatory / foundational> | <measurable> | <forum + date> |

## 7. Review and Sign-off
- **Reviewers:** <name (role), …>
- **Validation evidence:** <walkthrough / evidence review>
- **Sign-off status:** <pending / approved — date>
- **Change control:** <repository path>
````
