# Data Dictionary — Worked Example (reference only)

````markdown
# Data Dictionary — Customer Master (Claims Portal)

## 1. Metadata
| Field | Value |
|---|---|
| Subject area | Customer Master |
| Scope | Integration (Claims Portal ↔ CRM ↔ DWH) |
| Version | 1.2.0 |
| Effective date | 2026-04-22 |
| Data steward | L. Ortiz (Claims Ops) |
| Data owner | S. Weber (Customer Domain) |
| Source systems | CRM-Salesforce, Policy-Admin-PAS |
| Consumers | Claims Portal, DWH-Customer-Mart, Compliance Register |
| Authoritative glossary | Confluence / BA-Glossary / customer |
| Confidentiality | Restricted (contains PII) |

## 2. Entities
| Entity ID | Entity name | Business definition | Source of truth | Primary key | Record volume | Lifecycle state |
|---|---|---|---|---|---|---|
| ENT-01 | Customer | Natural or legal person holding at least one active policy. | CRM-Salesforce | customer_id | 1.4M as of 2026-04-01 | Active |
| ENT-02 | CustomerAddress | Postal address associated with a customer; one primary + N secondary. | CRM-Salesforce | address_id | 2.1M as of 2026-04-01 | Active |

## 3. Field Definitions
| Field ID | Entity ID | Field name | Business definition | Data type | Format / pattern | Cardinality | Required | Allowed values / domain | Default | Derivation | Source field | Sensitivity | Owner |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FLD-01 | ENT-01 | customer_id | Enterprise-unique identifier of a customer record. | string(18) | `^[A-Z0-9]{18}$` | 1..1 | Y | CRM-generated | — | Copy | sfdc.Account.Id | None | S. Weber |
| FLD-02 | ENT-01 | legal_name | Full legal name as registered on issued ID. | string(200) | UTF-8, no leading/trailing spaces | 1..1 | Y | Free text | — | Copy | sfdc.Account.Name | PII | S. Weber |
| FLD-03 | ENT-01 | date_of_birth | Date of birth from a verified identity document. | date | ISO 8601 `YYYY-MM-DD` | 0..1 | Y for natural persons | 1900-01-01 ≤ DOB ≤ today-18y | — | Copy | sfdc.Account.DOB__c | PII | L. Ortiz |
| FLD-04 | ENT-01 | national_id_hash | SHA-256 hash of normalized national ID; raw value never stored. | string(64) | `^[a-f0-9]{64}$` | 0..1 | Y for KYC-required regions | hex lowercase | — | Derived (SHA-256) | pas.Person.NatId (raw, tokenized at ingest) | PII (hashed) | N. Abade |
| FLD-05 | ENT-01 | customer_status | Commercial relationship state. | enum | — | 1..1 | Y | `ACTIVE`, `SUSPENDED`, `CLOSED` | ACTIVE | Lookup | sfdc.Account.Status__c | None | S. Weber |
| FLD-06 | ENT-02 | postal_code | Postal code of the address line. | string(12) | ISO country-specific | 1..1 | Y | Per country rule set | — | Copy | sfdc.Address.PostalCode | PII | L. Ortiz |

## 4. Validation Rules
| Rule ID | Field ID | Rule statement | Error code | Severity | Action on failure |
|---|---|---|---|---|---|
| VR-01 | FLD-01 | customer_id must match `^[A-Z0-9]{18}$` and exist in CRM | E-CUST-001 | error | reject record |
| VR-02 | FLD-03 | date_of_birth ≥ 1900-01-01 and ≤ today − 18 years for natural persons | E-CUST-014 | error | quarantine for review |
| VR-03 | FLD-05 | customer_status must be one of ACTIVE/SUSPENDED/CLOSED | E-CUST-007 | error | default to ACTIVE + alert |
| VR-04 | FLD-04 | national_id_hash required where region ∈ {EU, UK, US-NY} | W-CUST-022 | warn | flag for KYC follow-up |

## 5. Lineage & Trace Links
| Link ID | Field ID | Upstream source | Downstream consumer | Transformation reference | Linked artifact |
|---|---|---|---|---|---|
| LN-01 | FLD-01 | sfdc.Account.Id | dwh.dim_customer.customer_sk | MAP-CUST-01 | REQ-INT-012, TC-INT-044 |
| LN-02 | FLD-04 | pas.Person.NatId | dwh.dim_customer.natid_hash | MAP-CUST-07 (SHA-256) | REQ-PRV-003, TC-PRV-009 |
| LN-03 | FLD-05 | sfdc.Account.Status__c | ClaimsPortal.customer.status | MAP-CUST-03 | REQ-UX-021 |

## 6. Data Quality KPIs
| KPI ID | Field ID | Dimension | Metric | Threshold | Measurement cadence | Owner |
|---|---|---|---|---|---|---|
| DQ-01 | FLD-01 | Uniqueness | count(distinct customer_id)/count(*) | = 100% | Daily | L. Ortiz |
| DQ-02 | FLD-02 | Completeness | nonnull(legal_name)/count(*) | ≥ 99.8% | Daily | L. Ortiz |
| DQ-03 | FLD-04 | Validity | matches(hash_regex)/count(non-null) | = 100% | Daily | N. Abade |

## 7. Privacy, Retention & Access
| Policy ID | Field ID | Classification | Retention period | Masking rule | Access role | Legal basis |
|---|---|---|---|---|---|---|
| PR-01 | FLD-02 | PII | 7 years after policy closure | Truncate to first letter in non-prod | claims-agent, dpo | GDPR Art. 6(1)(b) |
| PR-02 | FLD-03 | PII | 7 years after policy closure | Mask to YYYY-01-01 in non-prod | claims-agent, dpo | GDPR Art. 6(1)(b) |
| PR-03 | FLD-04 | PII (hashed) | 10 years | Never display raw; hash only | dpo, compliance-analyst | AML Directive 2015/849 |

## 8. Change Log
| Version | Date | Author | Change summary | Impacted fields |
|---|---|---|---|---|
| 1.0.0 | 2025-11-10 | M. Kurilenko | Initial publication | All |
| 1.1.0 | 2026-02-15 | M. Kurilenko | Added national_id_hash for KYC regions | FLD-04 |
| 1.2.0 | 2026-04-22 | M. Kurilenko | Tightened DOB validation and added DQ-03 | FLD-03, FLD-04 |

## 9. Sign-Off
| Role | Name | Decision | Date |
|---|---|---|---|
| Data owner | S. Weber | Approved | 2026-04-22 |
| Data steward | L. Ortiz | Approved | 2026-04-22 |
| Privacy/compliance | N. Abade | Conditional (pending DPIA refresh) | 2026-04-22 |
````
