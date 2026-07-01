# Flowchart and Pseudocode — Output Template (customize per project)

Every flowchart + pseudocode deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. The diagram section must contain a valid fenced `mermaid` block and the logic section must contain a fenced pseudocode block. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Flowchart and Pseudocode — <Logic Name>

## 1. Metadata
| Field | Value |
|---|---|
| Logic name | <name> |
| Scope | <function / validation / routing / calculation> |
| Representation mode | <flowchart + pseudocode / flowchart only / pseudocode only> |
| Author | <name> |
| Source evidence | <requirement doc / policy / interview> |
| Version | <vX.Y> |
| Status | <draft / reviewed / approved> |

## 2. Inputs and Outputs
| ID | Name | Direction | Type | Source / sink | Preconditions |
|---|---|---|---|---|---|
| IO-01 | <name> | <input / output> | <scalar / object / list> | <system / caller> | <precondition> |

## 3. Decision Rules
| ID | Rule | Precedence | Fallback | Linked requirement |
|---|---|---|---|---|
| DR-01 | <statement> | <rank> | <what happens if rule fails> | <REQ-XX> |

## 4. Steps
| ID | Type | Label | Predecessor | Successors | Rule ref |
|---|---|---|---|---|---|
| NODE-01 | <start / action / decision / loop / end> | <label> | <NODE-XX or None> | <NODE-XX, NODE-XX> | <DR-XX or None> |

## 5. Diagram
```mermaid
flowchart TD
    S1([Start NODE-01]) --> A1[Action NODE-02]
    A1 --> D1{Decision NODE-03}
    D1 -->|Condition A| A2[Action NODE-04]
    D1 -->|Condition B| A3[Action NODE-05]
    A2 --> D2{Loop NODE-06}
    D2 -->|Continue| A2
    D2 -->|Exit| A4[Action NODE-07]
    A3 --> A4
    A4 --> E1([End NODE-08])
```

## 6. Pseudocode
```pseudocode
function <operationName>(<inputs>):
    # preconditions
    assert <precondition>

    # NODE-01 start
    <initialize state>

    # NODE-02 action
    <step>

    # NODE-03 decision DR-01
    if <condition A>:
        # NODE-04 action
        <step>
        # NODE-06 loop
        while <loop condition>:
            <body>
    else:
        # NODE-05 action
        <step>

    # NODE-07 action
    <step>

    # NODE-08 end
    return <output>
```

## 7. Derived Acceptance Criteria and Tests
| ID | Source node | Scenario | Given | When | Then |
|---|---|---|---|---|---|
| AC-01 | NODE-03 | <happy path> | <precondition> | <trigger> | <result> |

## 8. Assumptions and Open Questions
| ID | Statement | Type | Owner | Resolution forum |
|---|---|---|---|---|
| OQ-01 | <text> | <assumption / question> | <name> | <forum> |

## 9. Review and Sign-off
- **Reviewers:** <name (role), …>
- **Validation evidence:** <review date, technique>
- **Sign-off status:** <pending / approved — date>
- **Change control:** <repository path>
````
