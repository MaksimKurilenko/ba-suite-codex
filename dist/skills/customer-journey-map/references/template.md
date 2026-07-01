# Customer Journey Map — Output Template (customize per project)

Every customer journey map deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. The diagram section must contain a valid fenced `mermaid` `journey` block. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Customer Journey Map — <Persona, Scenario>

## 1. Metadata
| Field | Value |
|---|---|
| Persona | <primary segment> |
| Scenario / goal | <what the customer is trying to achieve> |
| Scope | <first trigger → outcome> |
| Channels in scope | <web / mobile / branch / call center / …> |
| Decision this supports | <what the map will inform> |
| Business owner | <name, role> |
| Analyst | <name> |
| Evidence sources | <analytics / interviews / CSAT / support tickets> |
| Version | <vX.Y> |
| Status | <draft / reviewed / approved> |

## 2. Stages and Touchpoints
| ID | Stage | Touchpoint | Channel | Owning team | System(s) |
|---|---|---|---|---|---|
| STG-01 | <stage name> | <touchpoint> | <channel> | <team> | <system> |

## 3. Customer Actions, Thoughts, and Emotions
| ID | Stage | Customer action | Thought / question | Emotion (1–5) | Evidence |
|---|---|---|---|---|---|
| ACT-01 | STG-01 | <what they do> | <what they wonder> | <score + label> | <source> |

## 4. Pain Points and Moments of Truth
| ID | Stage | Pain point / moment | Type | Metric / proxy | Impact on outcome |
|---|---|---|---|---|---|
| PP-01 | STG-02 | <description> | <friction / moment-of-truth / delight> | <KPI> | <conversion / retention / CSAT> |

## 5. Diagram
```mermaid
journey
    title <Scenario name>
    section <Stage STG-01 name>
      <Action ACT-01 short label>: <score 1-5>: <Actor>
      <Action ACT-02 short label>: <score 1-5>: <Actor>
    section <Stage STG-02 name>
      <Action ACT-03 short label>: <score 1-5>: <Actor>
    section <Stage STG-03 name>
      <Action ACT-04 short label>: <score 1-5>: <Actor>
```

## 6. Opportunity Themes and Improvements
| ID | Linked pain IDs | Theme | Intervention type | Hypothesis | Owner | Pilot or rollout |
|---|---|---|---|---|---|---|
| OPP-01 | PP-01, PP-02 | <theme> | <product / process / content / support / policy / coordination> | <if we X, then Y, measured by Z> | <name> | <pilot scope / phased> |

## 7. Measurement Plan
| Metric | Baseline | Target | Source | Review cadence | Owner |
|---|---|---|---|---|---|
| <KPI> | <value> | <value by date> | <system / report> | <weekly / monthly> | <name> |

## 8. Review and Sign-off
- **Reviewers:** <name (role), …>
- **Validation evidence:** <evidence triangulation notes>
- **Sign-off status:** <pending / approved — date>
- **Change control:** <repository path>
````
