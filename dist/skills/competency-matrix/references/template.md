# Competency Matrix — Output Template (customize per project)

Every competency matrix deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Competency Matrix — <Team / Role Scope>

## 1. Metadata
| Field | Value |
|---|---|
| Scope | <team / role / initiative> |
| Matrix owner | <name, role> |
| Roles covered | <role titles> |
| Assessment window | <YYYY-MM-DD to YYYY-MM-DD> |
| Level scale | L1 Novice / L2 Advanced Beginner / L3 Competent / L4 Proficient / L5 Expert |
| Calibration method | <peer review / manager calibration / artefact review> |
| Confidentiality | <individual / aggregate only> |
| Reassessment cadence | <quarterly / semi-annual> |

## 2. Competencies in Scope
| ID | Competency | Domain | Observable indicator | Evidence sources |
|---|---|---|---|---|
| COMP-01 | <name> | <Discovery / Analysis / Facilitation / Governance / Delivery / Technical> | <what "good" looks like> | <artefacts, feedback, outcomes> |

## 3. Role Expectations (Target Levels)
| ID | Role | Competency ID | Target level | Rationale |
|---|---|---|---|---|
| ROLE-01 | <role> | COMP-01 | L3 | <why> |

## 4. Individual Assessment
| Person ID | Role | COMP-01 | COMP-02 | COMP-03 | ... | Evidence references |
|---|---|---|---|---|---|---|
| P-01 | <role> | L3 | L2 | L4 | ... | <artefact / review IDs> |

## 5. Evidence Log
| ID | Person ID | Competency ID | Evidence artefact | Date | Rating impact | Rater |
|---|---|---|---|---|---|---|
| EV-01 | P-01 | COMP-01 | <artefact link / description> | <YYYY-MM-DD> | <supports L3> | <name> |

## 6. Gap Analysis
| ID | Person ID | Competency ID | Current | Target | Gap severity | Delivery impact | Time-to-close |
|---|---|---|---|---|---|---|---|
| GAP-01 | P-01 | COMP-02 | L2 | L3 | <Critical / High / Medium / Low> | <which delivery risk> | <weeks / months> |

## 7. Development Plan
| ID | Gap ID | Development action | Mode | Support / coach | Practice assignment | Review checkpoint | Success signal |
|---|---|---|---|---|---|---|---|
| DEV-01 | GAP-01 | <action> | <coaching / pairing / training / assignment / hire> | <name> | <real work task> | <YYYY-MM-DD> | <observable signal> |

## 8. Risk and Governance
| ID | Risk description | Competency / role affected | Impact | Mitigation | Owner |
|---|---|---|---|---|---|
| RISK-01 | <e.g., single-point-of-failure on COMP-05> | <scope> | <H/M/L + note> | <pairing / hire / redesign> | <name> |
````
