# Glossary — Output Template (customize per project)

Every glossary deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Glossary — <Domain / Programme Name>

## 1. Metadata
| Field | Value |
|---|---|
| Document ID | GLS-<NNNN> |
| Version | <x.y> |
| Status | <Draft / In review / Approved / Baselined> |
| Date issued | <YYYY-MM-DD> |
| Domain / scope | <business domain> |
| Glossary owner | <name, role> |
| Contributing SMEs | <name (role), …> |
| Linked artifacts | <BRD, FRS, data dictionary, UI copy guide, process models> |

## 2. Terminology Governance
- **Canonical source hierarchy:** <e.g., 1. Regulation, 2. Data dictionary, 3. Business policy, 4. Product language>
- **Deprecation policy:** <how long a term stays visible after being marked Deprecated>
- **Review cadence:** <monthly / quarterly> owned by <name>
- **Adoption enforcement:** <lint / review gate / DoR item>

## 3. Term Entries
| ID | Canonical term | Category | Definition | Example / usage | Synonyms (accepted) | Anti-terms / deprecated | Boundary notes | Related terms | Source | Owner | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GLS-T-001 | <term> | <Business / Data / Process / System / Role> | <1-sentence non-circular definition> | <concrete example> | <alt terms still OK> | <terms that must not be used> | <"in context X, means Y; not to confuse with Z"> | GLS-T-<NNN> | <doc / regulation / SME> | <name> | <Active / Deprecated / Draft> |

## 4. Deprecated and Legacy Term Map
| Deprecated term | Last accepted in | Replaced by | Reason | Sunset date | Owner |
|---|---|---|---|---|---|
| <old term> | <artifact / date> | GLS-T-<NNN> | <ambiguity / regulatory change> | <YYYY-MM-DD> | <name> |

## 5. Cross-Artifact Alignment
| Term (GLS-T-<NNN>) | Data dictionary field | UI copy label | Process step name | Interface field | Alignment status |
|---|---|---|---|---|---|
| GLS-T-<NNN> | <entity.field> | <label> | <step name> | <schema field> | <Aligned / Drift / Missing> |

## 6. Open Questions and Disputes
| ID | Type | Description | Terms involved | Owner | Resolution forum | Due date |
|---|---|---|---|---|---|---|
| OQ-01 | <ambiguity / conflict / missing term> | … | GLS-T-<NNN> | <name> | <forum> | <YYYY-MM-DD> |

## 7. Adoption and Rollout
| ID | Action | Owner | Due date | Status |
|---|---|---|---|---|
| AD-01 | Publish glossary + lint check | <name> | <YYYY-MM-DD> | <Open / Done> |
| AD-02 | Update UI copy to canonical terms | <name> | <YYYY-MM-DD> | … |
| AD-03 | Add DoR item: "references GLS terms only" | <name> | <YYYY-MM-DD> | … |

## 8. Sign-off
| Reviewer | Role | Decision | Date | Conditions / comments |
|---|---|---|---|---|
| <name> | <role> | <Approved / Approved with conditions / Rejected / Pending> | <YYYY-MM-DD> | … |
````
