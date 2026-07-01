# Data Mapping Specification — Worked Example (reference only)

````markdown
# Data Mapping Specification — CRM-Salesforce → DWH-CustomerMart

## 1. Metadata
| Field | Value |
|---|---|
| Mapping name | CRM-to-DWH-Customer-Mapping |
| Purpose | Integration feed for reporting |
| Source system | Salesforce (sfdc schema, Winter '26 release) |
| Target system | Snowflake DWH — dwh.customer_mart schema v3 |
| Direction | One-way (CRM → DWH) |
| Load pattern | CDC via Stream + Merge |
| Cadence | Every 15 minutes |
| Volume (records) | ~1.4M customers; ~2.1M addresses (as of 2026-04-01) |
| Mapping owner | R. Chen (Data Platform) |
| Version | 1.3.0 |
| Effective date | 2026-04-22 |

## 2. Source & Target Entities
| Entity ID | Source entity | Target entity | Cardinality | Granularity | Business process |
|---|---|---|---|---|---|
| ENT-01 | sfdc.Account | dwh.dim_customer | 1:1 | row | Customer reporting |
| ENT-02 | sfdc.Address | dwh.dim_customer_address | 1:N | row | Customer reporting |

## 3. Field-Level Mapping
| MAP ID | Source field | Source type | Target field | Target type | Required | Transformation type | Transformation rule | Default | Lookup reference | Sensitivity | Trace |
|---|---|---|---|---|---|---|---|---|---|---|---|
| MAP-01 | sfdc.Account.Id | string(18) | dwh.dim_customer.customer_sk | string(18) | Y | Copy | direct copy | — | — | None | FLD-01 |
| MAP-02 | sfdc.Account.Name | string(255) | dwh.dim_customer.legal_name | string(200) | Y | Convert | trim, truncate to 200 chars | — | — | PII | FLD-02 |
| MAP-03 | sfdc.Account.DOB__c | date | dwh.dim_customer.date_of_birth | date | Y for persons | Copy | copy as ISO date | — | — | PII | FLD-03 |
| MAP-04 | sfdc.Account.Status__c | string(20) | dwh.dim_customer.status_code | string(10) | Y | Lookup | map enum via ref table | ACTIVE | ref.status_xref | None | FLD-05 |
| MAP-05 | sfdc.Account.CreatedDate | datetime (UTC) | dwh.dim_customer.created_at | timestamp_tz | Y | Convert | ensure UTC, ISO 8601 | — | — | None | FLD-10 |
| MAP-06 | sfdc.Address.PostalCode + CountryCode | string+string | dwh.dim_customer_address.postal_key | string(20) | Y | Concat | format `CC-PPPPP` | — | — | PII | FLD-06 |
| MAP-07 | (derived from sfdc.Account.NatId__c) | string(50) | dwh.dim_customer.natid_hash | string(64) | Y in KYC regions | Derive | SHA-256(normalize(NatId)) | — | — | PII (hashed) | FLD-04 |

## 4. Transformation Rules
| Rule ID | Rule type | Logic | Applies to MAP ID | Loss risk | Reversible |
|---|---|---|---|---|---|
| TR-01 | Format | Trim whitespace; collapse internal double spaces; truncate to 200 | MAP-02 | Information (names > 200 chars) | N |
| TR-02 | Enum | ref.status_xref: `Active→ACTIVE`, `OnHold→SUSPENDED`, `Closed→CLOSED`; else → `ACTIVE` + alert | MAP-04 | None if alerted | Y |
| TR-03 | Date/TZ | All timestamps converted to UTC; source is already UTC (verified) | MAP-05 | None | Y |
| TR-04 | Cleanse | Uppercase country code; strip spaces from postal code | MAP-06 | None | Y |
| TR-05 | Tokenize | Lowercase, strip non-alphanumeric, SHA-256 hex | MAP-07 | Information (one-way) | N |

## 5. Validation & Exception Handling
| Check ID | Scope | Check | Action on failure | Destination | Owner |
|---|---|---|---|---|---|
| VAL-01 | field (MAP-01) | customer_sk matches `^[A-Z0-9]{18}$` | reject | dwh.exceptions.customer_dlq | L. Ortiz |
| VAL-02 | record (ENT-01) | legal_name non-null | quarantine | dwh.exceptions.customer_quar | L. Ortiz |
| VAL-03 | field (MAP-04) | target status ∈ {ACTIVE, SUSPENDED, CLOSED} | default to ACTIVE + alert | alert #data-ops | L. Ortiz |
| VAL-04 | batch | batch size ≤ 200k rows | reject batch, retry smaller | ETL orchestrator | R. Chen |

## 6. Reconciliation
| Recon ID | Metric | Formula | Threshold | Cadence | Source-of-truth side |
|---|---|---|---|---|---|
| REC-01 | Row count parity | abs(sfdc.Account_rows − dwh.dim_customer_rows_active) / sfdc_rows | ≤ 0.01% | per load | source |
| REC-02 | Status distribution | max(|sfdc_status_pct − dwh_status_pct|) | ≤ 0.5pp | daily | source |
| REC-03 | Key coverage | all sfdc.Id where IsDeleted=false exist in dwh.dim_customer | 100% | per load | source |
| REC-04 | Freshness | max(now() − dwh.dim_customer.last_loaded_at) | ≤ 20 min | continuous | target |

## 7. Lineage & Ownership
| Lineage ID | Upstream | Transformation stage | Downstream | Stage owner |
|---|---|---|---|---|
| LN-01 | sfdc.Account | stream sf_account_stream → dbt model stg_customer | dwh.stg.customer | Data Platform |
| LN-02 | dwh.stg.customer | dbt model dim_customer (SCD-2) | dwh.dim_customer | Data Platform |
| LN-03 | dwh.dim_customer | Tableau dataset `Customer 360` | Customer 360 dashboard | Analytics |

## 8. Sign-Off & Change Log
| Version | Date | Author | Change summary | Impacted MAP IDs |
|---|---|---|---|---|
| 1.0.0 | 2025-10-01 | R. Chen | Initial publication | All |
| 1.2.0 | 2026-02-15 | R. Chen | Added natid_hash derivation | MAP-07, TR-05 |
| 1.3.0 | 2026-04-22 | R. Chen | Tightened batch size; added REC-04 freshness | VAL-04, REC-04 |

| Role | Name | Decision | Date |
|---|---|---|---|
| Source data owner | S. Weber | Approved | 2026-04-22 |
| Target data owner | R. Chen | Approved | 2026-04-22 |
| Privacy/compliance | N. Abade | Approved | 2026-04-22 |
````
