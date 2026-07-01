# State Model — Output Template (customize per project)

Every output must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory where specified; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add, rename, or reorder sections.

````markdown
# State Model — <Entity Name>

## 1. Metadata
| Field | Value |
|---|---|
| Entity modelled | <name of the entity whose lifecycle is being modelled> |
| Scope / version | <which part of the lifecycle is in scope; model version> |
| Author | <name, role> |
| Date | <YYYY-MM-DD> |
| Requirements / use cases supported | <IDs or names of the requirements, user stories, or use cases this model supports> |
| Review date | <YYYY-MM-DD or TBC — <forum/date>> |

## 2. States
| ST-ID | State Name | Meaning | Start? | Terminal? |
|---|---|---|---|---|
| ST-01 | <state name> | <one-sentence description of what this status means for the entity> | Yes / — | Yes / — |

_Mark exactly one row Start = Yes. Mark all terminal states Terminal = Yes._

## 3. Transitions
| # | From | Event | Guard Condition | To |
|---|---|---|---|---|
| T-01 | <ST-ID: state name> | <what triggers this transition — user action, system event, time elapsed, etc.> | <business rule that must hold for the transition to fire; [NEEDS INPUT] if unknown> | <ST-ID: state name> |

_Any Guard Condition marked `[NEEDS INPUT]` means the triggering rule has not been confirmed — the agent has not guessed. See Section 5._

## 4. Illegal / Blocked Transitions
| From | To | Rule that prohibits it |
|---|---|---|
| <ST-ID: state name> | <ST-ID: state name> | <which business rule or policy explicitly forbids this direct transition> |

_If no explicitly blocked transitions are known: None recorded._

## 5. Assumptions & Unknowns
| Ref | Item | Impact if wrong | Owner to confirm |
|---|---|---|---|
| <T-ID or ST-ID> | <what is assumed or unknown about this state or transition> | <what changes in the model if the assumption is incorrect> | <name or role> |

_If no open items: None recorded._

## 6. Handoff to A7 — Requirements & Acceptance Criteria
- **Functional requirements to raise:** <list any FRs that follow directly from this state model — e.g., system must enforce guard conditions, must reject illegal transitions>
- **Acceptance criteria hints:** <key ACs derived from states and transitions — e.g., "Given PO in Submitted state, when approval is granted, then state transitions to Approved">
- **Open items before AC authoring:** <any `[NEEDS INPUT]` items that must be resolved before ACs can be written>
````
