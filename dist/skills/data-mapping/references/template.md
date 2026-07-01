# Data Mapping Specification — Output Template (customize per project)

Every data mapping must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Data Mapping Specification — <Source> → <Target>

## 1. Metadata
| Field | Value |
|---|---|
| Mapping name | <e.g., CRM-to-DWH-Customer-Mapping> |
| Purpose | <integration / migration / sync / reconciliation / reporting feed> |
| Source system | <system + schema + version> |
| Target system | <system + schema + version> |
| Direction | <one-way / bi-directional> |
| Load pattern | <initial / delta / full-refresh / CDC> |
| Cadence | <real-time / hourly / nightly / on-demand> |
| Volume (records) | <approx count, as-of date> |
| Mapping owner | <name, role> |
| Version | <semver> |
| Effective date | <YYYY-MM-DD> |

## 2. Source & Target Entities
| Entity ID | Source entity | Target entity | Cardinality | Granularity | Business process |
|---|---|---|---|---|---|
| ENT-01 | <system.table> | <system.table> | <1:1 / 1:N / N:1 / N:M> | <row / aggregate> | <process name> |

## 3. Field-Level Mapping
| MAP ID | Source field | Source type | Target field | Target type | Required | Transformation type | Transformation rule | Default | Lookup reference | Sensitivity | Trace |
|---|---|---|---|---|---|---|---|---|---|---|---|
| MAP-01 | <sys.tbl.col> | <type> | <sys.tbl.col> | <type> | <Y/N> | <Copy/Convert/Lookup/Derive/Default/Split/Concat/Aggregate> | <explicit rule or formula> | <value or —> | <ref table or —> | <PII/PHI/None> | <FLD-XX / REQ-XX> |

## 4. Transformation Rules
| Rule ID | Rule type | Logic | Applies to MAP ID | Loss risk | Reversible |
|---|---|---|---|---|---|
| TR-01 | <Unit / Enum / Date / Format / Cleanse / Tokenize> | <precise rule, including rounding and timezone> | MAP-01 | <None / Precision / Information> | <Y/N> |

## 5. Validation & Exception Handling
| Check ID | Scope | Check | Action on failure | Destination | Owner |
|---|---|---|---|---|---|
| VAL-01 | <field / record / batch> | … | <reject / quarantine / default / alert> | <DLQ / exception queue / log> | <name> |

## 6. Reconciliation
| Recon ID | Metric | Formula | Threshold | Cadence | Source-of-truth side |
|---|---|---|---|---|---|
| REC-01 | Row count parity | abs(src_rows − tgt_rows) / src_rows | ≤ 0.01% | per load | source |
| REC-02 | Sum reconciliation | abs(sum(src.amt) − sum(tgt.amt)) | = 0.00 | daily | source |
| REC-03 | Key coverage | tgt_keys ⊇ src_keys with status=ACTIVE | 100% | per load | source |

## 7. Lineage & Ownership
| Lineage ID | Upstream | Transformation stage | Downstream | Stage owner |
|---|---|---|---|---|
| LN-01 | <sys.tbl.col> | <ETL step / view / stored proc> | <sys.tbl.col> | <team / name> |

## 8. Sign-Off & Change Log
| Version | Date | Author | Change summary | Impacted MAP IDs |
|---|---|---|---|---|
| 1.0.0 | <YYYY-MM-DD> | <name> | Initial publication | All |

| Role | Name | Decision | Date |
|---|---|---|---|
| Source data owner | <name> | <approved / conditional / rejected> | <YYYY-MM-DD> |
| Target data owner | <name> | <approved / conditional / rejected> | <YYYY-MM-DD> |
| Privacy/compliance | <name> | <approved / conditional / rejected> | <YYYY-MM-DD> |
````
