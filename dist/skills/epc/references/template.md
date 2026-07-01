# EPC Model — Output Template (customize per project)

Every EPC deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. The diagram section must contain a valid fenced `mermaid` block. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# EPC Model — <Process Name>

## 1. Metadata
| Field | Value |
|---|---|
| Process name | <name> |
| Scope | <triggering event → terminating event> |
| Model variant | <as-is / to-be> |
| Related models | <BPMN ref / flowchart ref / narrative ref> |
| Process owner | <name, role> |
| Modeler | <name> |
| Source evidence | <interviews / SOPs / system logs> |
| Version | <vX.Y> |
| Status | <draft / reviewed / approved> |

## 2. Events
| ID | Event label | Type | Preceded by | Follows | Business meaning |
|---|---|---|---|---|---|
| EV-01 | <State or occurrence, past participle> | <start / intermediate / end> | <function ID or None> | <function ID or connector ID> | <why this event matters> |

## 3. Functions
| ID | Function label | Role / org unit | System / application | Input data | Output data |
|---|---|---|---|---|---|
| FN-01 | <verb + object> | <role> | <system> | <data object> | <data object> |

## 4. Connectors (Logical Operators)
| ID | Type | Position | Inputs | Outputs | Semantic |
|---|---|---|---|---|---|
| CN-01 | <AND / XOR / OR> | <split / join> | <EV-XX or FN-XX> | <EV-XX or FN-XX> | <what branching means> |

## 5. Derived Requirements, Controls, and Consistency Notes
| ID | Source element | Type | Statement | Cross-model reference |
|---|---|---|---|---|
| DR-01 | FN-02 | <requirement / control / test> | <statement> | <BPMN node ID or None> |

## 6. Diagram
```mermaid
flowchart TD
    EV1{{Start event EV-01}} --> FN1[Function FN-01]
    FN1 --> EV2{{Event EV-02}}
    EV2 --> CN1((X))
    CN1 -->|Branch 1| FN2[Function FN-02]
    CN1 -->|Branch 2| FN3[Function FN-03]
    FN2 --> EV3{{Event EV-03}}
    FN3 --> EV4{{Event EV-04}}
    EV3 --> CN2((V))
    EV4 --> CN2
    CN2 --> FN4[Function FN-04]
    FN4 --> EV5{{End event EV-05}}
```

## 7. Review and Sign-off
- **Reviewers:** <name (role), …>
- **Validation evidence:** <walkthrough date, SME confirmation>
- **Sign-off status:** <pending / approved — date>
- **Change control:** <repository path>
````
