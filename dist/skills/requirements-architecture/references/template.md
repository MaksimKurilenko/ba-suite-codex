# Requirements Architecture — Output Template (customize per project)

Every requirements architecture document must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Requirements Architecture — <Initiative / System Name>

## 1. Metadata
| Field | Value |
|---|---|
| Document ID | RA-<NNNN> |
| Version | <x.y> |
| Status | <Draft / In review / Approved / Baselined / Superseded> |
| Date issued | <YYYY-MM-DD> |
| Initiative / system | <name> |
| Author | <name, role> |
| Reviewers | <name (role), …> |
| Approvers | <name (role), …> |
| Linked artifacts | <BRD, FRS, NFR register, backlog, RTM, process models, data models> |

## 2. Architecture Overview
- **Initiative summary:** <1-2 sentences describing the problem domain and initiative scope>
- **Purpose of this architecture:** <why this document exists and what decisions it governs>
- **Scope of requirement set:** <which systems, processes, or domains are covered>
- **Key constraints affecting structure:** <regulatory, architectural, or organisational constraints>

## 3. Requirement Levels and Relationships
| ID | Requirement level | BABOK type | Description | Depends on | Feeds into |
|---|---|---|---|---|---|
| RL-01 | Business Requirements | Business Requirements | <goals, outcomes, measurements> | — | RL-02, RL-03 |
| RL-02 | Stakeholder Requirements | Stakeholder Requirements | <needs of stakeholder groups> | RL-01 | RL-03, RL-04 |
| RL-03 | Solution Requirements — Functional | Solution Requirements (Functional) | <system behaviours and functions> | RL-01, RL-02 | RL-05 |
| RL-04 | Solution Requirements — Non-Functional | Solution Requirements (Non-Functional) | <quality attributes and constraints> | RL-01, RL-02 | RL-05 |
| RL-05 | Transition Requirements | Transition Requirements | <what is needed to move from current to future state> | RL-03, RL-04 | — |

## 4. Model Inventory
| ID | Viewpoint | Model / artifact | Owner agent / team | Artifact ID / location | Coverage status | Notes |
|---|---|---|---|---|---|---|
| MI-01 | Business Requirements | <e.g. BRD, Business Model Canvas> | <owner> | <artifact ID or path> | <Full / Partial / Planned / Gap> | <notes or gaps> |
| MI-02 | Stakeholder Requirements | <e.g. Stakeholder Register, Personas> | <owner> | <artifact ID or path> | <Full / Partial / Planned / Gap> | <notes or gaps> |
| MI-03 | Solution Requirements — Functional | <e.g. FRS, User Stories, Use Cases> | <owner> | <artifact ID or path> | <Full / Partial / Planned / Gap> | <notes or gaps> |
| MI-04 | Solution Requirements — Non-Functional | <e.g. NFR Register, SLA Spec> | <owner> | <artifact ID or path> | <Full / Partial / Planned / Gap> | <notes or gaps> |
| MI-05 | Transition Requirements | <e.g. Migration Plan, Training Plan> | <owner> | <artifact ID or path> | <Full / Partial / Planned / Gap> | <notes or gaps> |

## 5. Structure and Grouping Scheme
- **Selected scheme:** <capability / feature / business journey / process area>
- **Justification:** <why this scheme was chosen over alternatives>
- **Alternatives considered and rejected:**
  - <scheme 1>: <reason rejected>
  - <scheme 2>: <reason rejected>
- **Grouping structure:**
  - <Group 1 — name>: <which requirements and models belong here>
  - <Group 2 — name>: <which requirements and models belong here>
  - <Group N — name>: <which requirements and models belong here>

## 6. Traceability Backbone
| ID | From (level / artifact) | To (level / artifact) | Link type | Status | Notes |
|---|---|---|---|---|---|
| TB-01 | Business Requirements (RL-01) | Stakeholder Requirements (RL-02) | Decomposition | <Confirmed / Partial / Broken / Planned> | <notes> |
| TB-02 | Stakeholder Requirements (RL-02) | Solution Requirements — Functional (RL-03) | Realisation | <Confirmed / Partial / Broken / Planned> | <notes> |
| TB-03 | Stakeholder Requirements (RL-02) | Solution Requirements — Non-Functional (RL-04) | Realisation | <Confirmed / Partial / Broken / Planned> | <notes> |
| TB-04 | Solution Requirements — Functional (RL-03) | Transition Requirements (RL-05) | Dependency | <Confirmed / Partial / Broken / Planned> | <notes> |
| TB-05 | Solution Requirements (RL-03, RL-04) | Test Evidence | Validation | <Confirmed / Partial / Broken / Planned> | <RTM-NNNN or TBC — <owner>> |

## 7. Gaps and Overlaps
| ID | Type | Viewpoint affected | Description | Risk | Recommended action | Owner | Target date |
|---|---|---|---|---|---|---|---|
| GAP-01 | <Gap / Overlap / Chain break> | <viewpoint> | <what is missing or conflicting> | <High / Medium / Low> | <recommended action> | <owner> | <YYYY-MM-DD or TBC> |

## 8. Coverage Summary for RTM Handoff
- **Ready for RTM construction:** <Yes / Partial / No>
- **Viewpoints with full coverage:** <list>
- **Viewpoints with partial coverage:** <list with notes>
- **Viewpoints with gaps (not ready):** <list with recommended actions>
- **Handoff conditions:** <what must be resolved before RTM can be baselined>

## 9. Open Questions and Change Log
| Type | ID | Description | Owner | Due date / version introduced |
|---|---|---|---|---|
| Open question | OQ-01 | … | <name> | <YYYY-MM-DD> |
| Change | CH-01 | <what changed in this version> | <author> | v<x.y> |

## 10. Approval and Sign-off
| Approver | Role | Decision | Date | Conditions / comments |
|---|---|---|---|---|
| <name> | <role> | <Approved / Approved with conditions / Rejected / Pending> | <YYYY-MM-DD> | … |
````
