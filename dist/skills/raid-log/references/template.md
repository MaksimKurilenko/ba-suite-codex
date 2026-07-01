# RAID Log — Output Template (customize per project)

Every output must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory where specified; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add, rename, or reorder sections.

```markdown
# RAID Log — <Project Name>

## 1. Metadata
| Field | Value |
|---|---|
| Project | <project name> |
| Last updated | <YYYY-MM-DD> |
| Updated by | <name, role> |
| Register version | <v0.1 draft / v1.0 baseline / v1.x update> |

## 2. Risks
| R-ID | Description | Prob (1–5) | Impact (1–5) | Score (P×I) | Owner | Mitigation / next action | Status |
|---|---|---|---|---|---|---|---|
| R-01 | <description of potential future event and its consequence> | <1–5> | <1–5> | <P×I> | <name or role> | <mitigation action and target date> | <Open / Mitigating / Closed> |

## 3. Assumptions
| A-ID | Assumption | Impact-if-wrong | Validation action | Owner | Status |
|---|---|---|---|---|---|
| A-01 | <unverified belief the plan depends on> | <High / Medium / Low — describe consequence if assumption fails> | <how and when this assumption will be validated> | <name or role> | <Open / Mitigating / Closed> |

## 4. Issues
| I-ID | Issue | Severity (1–5) | Owner | Action / next step | Status |
|---|---|---|---|---|---|
| I-01 | <active problem already affecting delivery> | <1–5 (5 = delivery-blocking)> | <name or role> | <concrete next action and target date> | <Open / Mitigating / Closed> |

## 5. Dependencies
| D-ID | Depends on | Criticality | Due | Owner | Status |
|---|---|---|---|---|---|
| D-01 | <external deliverable, decision, or resource this engagement relies on> | <High / Medium / Low> | <YYYY-MM-DD or TBC> | <name or role> | <Open / Mitigating / Closed> |

## 6. Escalations / Cross-links
| Item ID | Type | Escalation or cross-link note | Routed to | Date flagged |
|---|---|---|---|---|
| <R-NN / A-NN / I-NN / D-NN> | <Risk / Assumption / Issue / Dependency> | <description of transition, conflict, or escalation trigger> | <A3 workflow 3.5 / A5 re-framing / A9 change-control / [NEEDS INPUT]> | <YYYY-MM-DD> |
```
