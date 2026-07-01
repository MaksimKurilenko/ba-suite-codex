# UML Diagram — Output Template (customize per project)

Every UML deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them. The template below uses `classDiagram` as default; for interactional scenarios substitute `sequenceDiagram`, and for state-heavy scenarios substitute `stateDiagram-v2` inside the diagram block.

````markdown
# UML Diagram — <Scenario or Structure>

## 1. Metadata
| Field | Value |
|---|---|
| Diagram type | <class / sequence / activity / state> |
| Scenario or structure | <one-sentence scope> |
| Decision being supported | <what ambiguity this resolves> |
| Prepared by | <name (role)> |
| Date | <YYYY-MM-DD> |
| Version | <vN.N> |
| Source material | <requirements / interview / prior model> |
| Confidentiality | <public / internal / restricted> |

## 2. Participants and Elements
| ID | Element | Kind | Responsibility |
|---|---|---|---|
| P-01 | <name> | <class / actor / service / component / state> | <what it is accountable for> |

## 3. Interactions or Transitions
| ID | From | To | Message / transition | Trigger | Outcome |
|---|---|---|---|---|---|
| I-01 | <P-ID> | <P-ID> | <signature or event> | <what causes it> | <observable result> |

## 4. Exceptions and Alternatives
| ID | Branch | Condition | Behavior | Testable outcome |
|---|---|---|---|---|
| X-01 | <name> | <precondition> | <what happens> | <how to verify> |

## 5. Diagram
```mermaid
classDiagram
    class ClassA {
        +string id
        +operationA() bool
    }
    class ClassB {
        +string id
        +operationB() void
    }
    class ClassC {
        +string id
    }

    ClassA --> ClassB : uses (I-01)
    ClassB --> ClassC : delegates (I-02)
```

> For interactional scenarios replace the block above with `sequenceDiagram`; for lifecycle scenarios use `stateDiagram-v2`.

## 6. Requirements and AC Updates
| ID | Element triggering change | Requirement / AC delta | Owner |
|---|---|---|---|
| RA-01 | <I-ID / X-ID> | <what changes in the backlog or spec> | <name> |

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
