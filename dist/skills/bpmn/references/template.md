# BPMN Model — Output Template (customize per project)

Every BPMN deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. The diagram section must contain a valid fenced `mermaid` block. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# BPMN Model — <Process Name>

## 1. Metadata
| Field | Value |
|---|---|
| Process name | <name> |
| Scope | <start event → end event> |
| Model variant | <as-is / to-be / gap> |
| Abstraction level | <L1 value chain / L2 process / L3 activity> |
| Process owner | <name, role> |
| Modeler | <name> |
| Source evidence | <interviews / SOPs / system logs / observation> |
| Version | <vX.Y> |
| Status | <draft / reviewed / approved> |

## 2. Pools and Lanes
| ID | Pool / Lane | Participant type | Role | Responsibility |
|---|---|---|---|---|
| LANE-01 | <Pool or Lane name> | <internal / external / system> | <role> | <what they own> |

## 3. Activities, Events, and Gateways
| ID | Type | Name | Lane | Trigger / condition | Data / rule reference |
|---|---|---|---|---|---|
| NODE-01 | <start event / task / user task / service task / gateway / intermediate event / end event> | <label> | LANE-01 | <what activates or evaluates> | <DR-XX / form / payload> |

## 4. Message Flows and Exceptions
| ID | From node | To node | Type | Payload / signal | Exception path |
|---|---|---|---|---|---|
| MSG-01 | NODE-01 | NODE-02 | <message / signal / error / timer> | <content> | <NODE-XX or None> |

## 5. Derived Requirements, Controls, and Tests
| ID | Source node | Type | Statement | Owner |
|---|---|---|---|---|
| DR-01 | NODE-02 | <requirement / control / test> | <statement> | <name> |

## 6. Diagram
```mermaid
flowchart TD
    subgraph Pool_A[Pool: <Participant A>]
        direction TB
        subgraph Lane_A1[Lane: <Role A1>]
            S1((Start)) --> T1[Task NODE-01]
            T1 --> G1{Gateway NODE-02}
            G1 -->|Condition 1| T2[Task NODE-03]
            G1 -->|Condition 2| T3[Task NODE-04]
            T2 --> E1(((End)))
            T3 --> E1
        end
    end
    subgraph Pool_B[Pool: <Participant B>]
        direction TB
        T4[Service Task NODE-05]
    end
    T1 -. message MSG-01 .-> T4
    T4 -. message MSG-02 .-> T2
```

## 7. Automation Candidates and Open Questions
| ID | Node | Automation verdict | Rationale | Open question | Owner |
|---|---|---|---|---|---|
| AC-01 | NODE-03 | <candidate / manual / partial> | <reason> | <question or None> | <name> |

## 8. Review and Sign-off
- **Reviewers:** <name (role), …>
- **Validation evidence:** <walkthrough date, SME confirmation>
- **Sign-off status:** <pending / approved — date>
- **Change control:** <where the canonical model lives>
````
