# Process Narrative — Output Template (customize per project)

Every process narrative deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. The diagram section must contain a valid fenced `mermaid` block. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Process Narrative — <Process Name>

## 1. Metadata
| Field | Value |
|---|---|
| Process name | <name> |
| Audience purpose | <training / governance / operations / requirements derivation> |
| Scope | <trigger → end> |
| Linked process model | <BPMN / flowchart / EPC reference> |
| Process owner | <name, role> |
| Author | <name> |
| Source evidence | <SOPs / interviews / policy docs> |
| Version | <vX.Y> |
| Status | <draft / reviewed / approved> |

## 2. Roles and Responsibilities
| ID | Role | Type | Responsibility in this process | Accountability |
|---|---|---|---|---|
| R-01 | <role name> | <internal / external / system> | <what they do> | <what they answer for> |

## 3. Diagram
```mermaid
flowchart TD
    S1([Start NODE-01]) --> T1[Step NODE-02]
    T1 --> D1{Decision NODE-03}
    D1 -->|Path A| T2[Step NODE-04]
    D1 -->|Path B| T3[Step NODE-05]
    T2 --> T4[Step NODE-06]
    T3 --> T4
    T4 --> E1([End NODE-07])
```

## 4. Numbered Narrative
| Step ID | Narrative | Actor | Inputs | Outputs | Control / rule | Exception path |
|---|---|---|---|---|---|---|
| NODE-01 | <plain-language description of what happens> | R-XX | <form / data> | <artifact / state> | <CTRL-XX or rule ref> | <EX-XX or None> |

## 5. Controls, Exceptions, and Evidence Points
| ID | Linked step | Type | Description | Evidence retained | Retention | Owner |
|---|---|---|---|---|---|---|
| CTRL-01 | NODE-03 | <control / exception / evidence> | <description> | <artifact / log> | <duration> | <name> |

## 6. Terminology and Canonical References
| Term | Definition | Canonical source |
|---|---|---|
| <term> | <definition> | <glossary / policy / system> |

## 7. Derived Requirement or Control Updates
| ID | Source step | Type | Statement | Destination artifact | Owner |
|---|---|---|---|---|---|
| DR-01 | NODE-04 | <requirement / control / policy update> | <statement> | <backlog / policy doc> | <name> |

## 8. Review and Sign-off
- **Reviewers:** <name (role), …>
- **Validation evidence:** <walkthrough / executability test date>
- **Sign-off status:** <pending / approved — date>
- **Change control:** <repository path; version bump rule>
````
