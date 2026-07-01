# RACI Matrix — Output Template (customize per project)

Every RACI chart deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# RACI Matrix — <Scope>

## 1. Metadata
| Field | Value |
|---|---|
| Scope | <deliverables / decisions / process steps / governance checkpoints> |
| Version | <semver> |
| Effective date | <YYYY-MM-DD> |
| Next review | <YYYY-MM-DD> |
| Owner | <name, role> |
| Governance alignment | <board / body referenced> |
| Convention | R = Responsible (does the work); A = Accountable (single owner); C = Consulted (two-way input); I = Informed (one-way notify) |

## 2. Role Legend
| ID | Role label | Who this role is in practice | Named individual(s) | Backup |
|---|---|---|---|---|
| ROLE-01 | <Business Analyst> | <lead BA for stream> | <name> | <name / None> |
| ROLE-02 | <Product Owner> | <PO of product X> | <name> | <name> |

## 3. RACI Matrix
| Item ID | Activity / deliverable / decision | ROLE-01 | ROLE-02 | ROLE-03 | ROLE-04 | ROLE-05 |
|---|---|---|---|---|---|---|
| IT-01 | <BRD authoring> | R | A | C | I | I |
| IT-02 | <Scope change decision> | C | A | C | C | I |

## 4. Accountability Integrity Check
| Item ID | Issue type | Detail | Resolution |
|---|---|---|---|
| IC-01 | <No A / multiple A / R missing / C overpopulation / orphaned> | <description> | <agreed assignment> |

## 5. Consultation and Approval SLAs
| Item ID | Role | Response type | SLA | Escalation if missed |
|---|---|---|---|---|
| IT-02 | ROLE-04 (Compliance) | Consult | 3 business days | <named forum> |

## 6. Governance Mapping and Fast-Path Rules
| Area | Governance body | Required representation | Fast-path condition | Fast-path approver |
|---|---|---|---|---|
| <Architecture decisions> | <ARB> | <Eng Lead + Security> | <Urgency + reversibility criteria> | <Eng Lead with ARB notify> |

## 7. Overlap, Gap, and Overload Findings
| ID | Finding | Affected items | Evidence | Mitigation |
|---|---|---|---|---|
| F-01 | <Role A overloaded as Accountable on 12 items> | IT-03, IT-05, IT-09 | <count / retro> | <redistribute / appoint backup> |

## 8. Adoption and Embedding
| Instrument | Change required | Owner | Effective date |
|---|---|---|---|
| <Intake form / ceremony agenda / approval template / onboarding> | <what changes> | <name> | <YYYY-MM-DD> |
````
