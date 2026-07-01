# Process Flowchart — Output Template (customize per project)

Every process flowchart deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. The diagram section must contain a valid fenced `mermaid` block. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Process Flowchart — <Process Name>

## 1. Metadata
| Field | Value |
|---|---|
| Process name | <name> |
| Scope | <trigger → end condition> |
| Variant | <as-is / to-be / gap> |
| Detail level | <L1 high / L2 mid / L3 detailed> |
| Process owner | <name, role> |
| Modeler | <name> |
| Source evidence | <interviews / SOPs / system logs / observation> |
| Version | <vX.Y> |
| Status | <draft / reviewed / approved> |

## 2. Actors and Handoffs
| ID | Actor / role | Type | Responsibilities | Handoff to |
|---|---|---|---|---|
| ACT-01 | <role name> | <internal / external / system> | <what they do in this flow> | <ACT-XX or None> |

## 3. Steps and Decisions
| ID | Type | Label | Actor | Input | Output | Rule / reference |
|---|---|---|---|---|---|---|
| STEP-01 | <start / task / decision / end / wait> | <label> | ACT-01 | <data / trigger> | <data / state> | <BR-XX / SOP §> |

## 4. Exceptions and Loops
| ID | Triggered at | Exception / loop description | Re-entry step | Owner |
|---|---|---|---|---|
| EX-01 | STEP-04 | <what goes wrong> | STEP-02 | <name> |

## 5. Business Rules and Derived Requirements
| ID | Source step | Type | Statement |
|---|---|---|---|
| DR-01 | STEP-03 | <rule / requirement / AC / control> | <statement> |

## 6. Diagram
```mermaid
flowchart TD
    S1([Start STEP-01]) --> T1[Task STEP-02]
    T1 --> D1{Decision STEP-03}
    D1 -->|Yes| T2[Task STEP-04]
    D1 -->|No| T3[Task STEP-05]
    T2 --> W1[/Wait STEP-06/]
    W1 --> T4[Task STEP-07]
    T3 --> T4
    T4 --> E1([End STEP-08])
    T2 -.->|Exception EX-01| T1
```

## 7. Pain Points and Control Observations
| ID | Step | Observation | Metric / proxy | Recommendation | Owner |
|---|---|---|---|---|---|
| PP-01 | STEP-04 | <what hurts> | <data point> | <eliminate / simplify / automate / flag> | <name> |

## 8. Review and Sign-off
- **Reviewers:** <name (role), …>
- **Validation evidence:** <walkthrough date, SME confirmation>
- **Sign-off status:** <pending / approved — date>
- **Change control:** <repository path>
````
