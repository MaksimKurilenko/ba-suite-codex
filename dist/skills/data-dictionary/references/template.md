# Data Dictionary — Output Template (customize per project)

Every data dictionary must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Data Dictionary — <Subject Area / Domain>

## 1. Metadata
| Field | Value |
|---|---|
| Subject area | <e.g., Customer, Policy, Claim> |
| Scope | <product / integration / reporting / remediation> |
| Version | <major.minor> |
| Effective date | <YYYY-MM-DD> |
| Data steward | <name, role> |
| Data owner | <name, role> |
| Source systems | <system-A, system-B> |
| Consumers | <downstream systems, reports> |
| Authoritative glossary | <link or reference> |
| Confidentiality | <public / internal / restricted / regulated> |

## 2. Entities
| Entity ID | Entity name | Business definition | Source of truth | Primary key | Record volume | Lifecycle state |
|---|---|---|---|---|---|---|
| ENT-01 | … | … | <system> | <PK field> | <approx count + as-of date> | <active / deprecated / planned> |

## 3. Field Definitions
| Field ID | Entity ID | Field name | Business definition | Data type | Format / pattern | Cardinality | Required | Allowed values / domain | Default | Derivation | Source field | Sensitivity | Owner |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FLD-01 | ENT-01 | … | … | <type> | <regex / mask> | <0..1 / 1..1 / 1..N> | <Y/N> | <enum or reference> | <value or None> | <copy / calc / lookup> | <system.table.column> | <PII / PHI / PCI / SPI / None> | <name> |

## 4. Validation Rules
| Rule ID | Field ID | Rule statement | Error code | Severity | Action on failure |
|---|---|---|---|---|---|
| VR-01 | FLD-01 | … | <code> | <error / warn> | <reject / quarantine / default> |

## 5. Lineage & Trace Links
| Link ID | Field ID | Upstream source | Downstream consumer | Transformation reference | Linked artifact |
|---|---|---|---|---|---|
| LN-01 | FLD-01 | <system.table.column> | <report / interface / service> | <MAP-XX or rule ref> | <requirement ID / test ID> |

## 6. Data Quality KPIs
| KPI ID | Field ID | Dimension | Metric | Threshold | Measurement cadence | Owner |
|---|---|---|---|---|---|---|
| DQ-01 | FLD-01 | <completeness / accuracy / uniqueness / timeliness / validity> | <formula> | <e.g., >= 99.5%> | <daily / weekly / monthly> | <name> |

## 7. Privacy, Retention & Access
| Policy ID | Field ID | Classification | Retention period | Masking rule | Access role | Legal basis |
|---|---|---|---|---|---|---|
| PR-01 | FLD-01 | <PII / PHI / None> | <e.g., 7 years> | <hash / truncate / clear / none> | <role> | <GDPR Art. / contract / None> |

## 8. Change Log
| Version | Date | Author | Change summary | Impacted fields |
|---|---|---|---|---|
| 1.0.0 | <YYYY-MM-DD> | <name> | Initial publication | All |

## 9. Sign-Off
| Role | Name | Decision | Date |
|---|---|---|---|
| Data owner | <name> | <approved / conditional / rejected> | <YYYY-MM-DD> |
| Data steward | <name> | <approved / conditional / rejected> | <YYYY-MM-DD> |
| Privacy/compliance | <name> | <approved / conditional / rejected> | <YYYY-MM-DD> |
````
