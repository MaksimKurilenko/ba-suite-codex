# Persona Set — Output Template (customize per project)

Every persona deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Persona Set — <Initiative / Product Scope>

## 1. Metadata
| Field | Value |
|---|---|
| Initiative | <name> |
| Persona set version | <semver> |
| Effective date | <YYYY-MM-DD> |
| Next review | <YYYY-MM-DD> |
| Owner | <name, role> |
| Purpose | <scoping / backlog framing / journey analysis / design / validation / adoption> |
| Evidence base | <research sessions, analytics, SME interviews, surveys — with counts> |
| Segmentation logic | <goals / behaviours / context / permissions / environment / operational constraints> |

## 2. Persona Index
| ID | Persona name | One-line identity | Primary role / context | Evidence level | Notes |
|---|---|---|---|---|---|
| PERS-01 | <archetype name> | <short description> | <role / environment> | <H / M / L> | <assumption-based? validation due date?> |

## 3. Persona Profiles
For each persona, render:

### <PERS-XX> — <Name>
| Attribute | Value |
|---|---|
| Role / context | <what they do, where, with what permissions> |
| Goals | <3–5 bullets, outcome-oriented> |
| Pain points | <3–5 bullets, specific frustrations> |
| Operational constraints | <time pressure, device, permissions, regulatory> |
| Incentives & drivers | <what motivates them beyond stated tasks> |
| Success indicators | <measurable signals of value delivered> |
| Non-goals / anti-patterns | <what this persona is not trying to do> |
| Evidence basis | <interviews, analytics, survey data, SME — with counts> |
| Assumptions to validate | <labelled assumption + planned validation> |

## 4. Persona-to-Scenario / Journey Mapping
| ID | Scenario or journey | Personas involved (PERS-XX) | Primary decision this drives | Linked backlog / BRD |
|---|---|---|---|---|
| SC-01 | <scenario name> | PERS-01, PERS-02 | <scope / AC focus / priority> | <epic / doc link> |

## 5. Conflict and Prioritization
| ID | Conflict | Personas involved | Trade-off | Decision principle | Decided by | Status |
|---|---|---|---|---|---|---|
| CF-01 | <PERS-01 wants speed vs PERS-02 wants audit trail> | PERS-01, PERS-02 | <workflow simplification vs compliance> | <regulated flows favour audit; non-regulated favour speed> | <PO> | <Agreed / Open> |

## 6. Evidence Gaps and Validation Plan
| ID | Persona (PERS-XX) | Gap | Validation method | Owner | Due date |
|---|---|---|---|---|---|
| EV-01 | PERS-03 | No observed workflow data | Shadowing session + analytics pull | <name> | <YYYY-MM-DD> |

## 7. Adoption and Success Measurement
| ID | Persona (PERS-XX) | Adoption signal | Target | Measurement source | Review cadence |
|---|---|---|---|---|---|
| AD-01 | PERS-01 | <weekly active users in segment> | <e.g., >= 60% of segment> | <analytics> | <monthly> |

## 8. Distribution and Maintenance
- **Distribution:** <who receives the set>
- **Refresh trigger:** <new research, major usage shift, >6 months since last update>
- **Refresh owner:** <name>
````
