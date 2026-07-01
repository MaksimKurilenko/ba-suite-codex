# Interoperability & Mapping Specification — Worked Example (reference only)

````markdown
# Interoperability & Mapping Specification — PolicyAdmin-PAS ↔ Claims-Portal Policy Sync

## 1. Metadata
| Field | Value |
|---|---|
| Integration name | PAS → ClaimsPortal policy.* event sync |
| Exchange pattern | Event (Kafka) |
| Direction | PAS → ClaimsPortal (one-way) |
| Trigger | Event on policy lifecycle change in PAS |
| Business process | FNOL eligibility + claim decisioning |
| Transport | Kafka (mTLS, Avro + Schema Registry) |
| Contract version (provider) | policy.updated.v2 (2.1.0) |
| Contract version (consumer) | ClaimsPortal consumer group `claims-portal-policy-sync` v2 |
| Effective date | 2026-04-22 |
| Integration owner | R. Chen (Integration Platform) |

## 2. Semantic Alignment
| Sem ID | Source concept | Target concept | Match | Notes |
|---|---|---|---|---|
| SEM-01 | pas.Policy.Number | ClaimsPortal.policy.policy_no | exact | stable across lifecycle |
| SEM-02 | pas.Policy.Status (enum) | ClaimsPortal.policy.status (enum) | partial | mapping via REF-01 |
| SEM-03 | pas.Policy.EffectiveDate (timestamp, Zurich tz) | ClaimsPortal.policy.effective_at (UTC) | aligned | MM-01 timezone conversion |
| SEM-04 | pas.Policy.Coverages[] | ClaimsPortal.policy.coverages[] | aligned | cardinality 1:N preserved |
| SEM-05 | pas.Policy.HolderId (int) | ClaimsPortal.policy.customer_sk (string 18) | divergent | customer identity resolved via MAP-05 + PAS→CRM bridge |

## 3. Field-Level Mapping
| MAP ID | Source field | Type | Target field | Type | Req | Cardinality | Transformation | Default | Reference | Sensitivity |
|---|---|---|---|---|---|---|---|---|---|---|
| MAP-01 | pas.Policy.Number | string(15) | policy.policy_no | string(15) | Y | 1:1 | Copy | — | — | None |
| MAP-02 | pas.Policy.Status | string | policy.status | enum(ACTIVE/LAPSED/CANCELLED) | Y | 1:1 | Lookup | — | REF-01 | None |
| MAP-03 | pas.Policy.EffectiveDate | datetime (Europe/Zurich) | policy.effective_at | timestamp (UTC) | Y | 1:1 | Convert | — | — | None |
| MAP-04 | pas.Policy.PremiumAnnual (CHF) | decimal(12,2) | policy.premium_annual | decimal(12,2) | Y | 1:1 | Copy | — | — | None |
| MAP-05 | pas.Policy.HolderId | integer | policy.customer_sk | string(18) | Y | N:1 (via CRM) | Derive (lookup CRM by pas_holder_id) | — | REF-03 | None |
| MAP-06 | pas.Policy.DocumentRefs[] | array<string> | policy.document_refs[] | array<string> | N | 1:N | Copy | `[]` | — | None |

## 4. Reference / Enum Cross-walks
| REF ID | Field | Source value | Target value | Valid from | Retired on |
|---|---|---|---|---|---|
| REF-01 | status | `Active` | `ACTIVE` | 2026-01-01 | — |
| REF-01 | status | `OnHold` | `LAPSED` | 2026-01-01 | — |
| REF-01 | status | `Terminated` | `CANCELLED` | 2026-01-01 | — |
| REF-03 | customer_id bridge | `<pas_holder_id>` | `<sfdc_customer_sk>` | 2026-01-01 | — |

## 5. Semantic Mismatch Handling
| MM ID | Mismatch type | Source | Target | Handling rule |
|---|---|---|---|---|
| MM-01 | Timezone | Europe/Zurich naive | UTC | convert using java.time.ZoneId("Europe/Zurich"); attach `originalTimestamp` in envelope |
| MM-02 | Identifier type | int | string(18) | resolved through CRM lookup (REF-03); unresolved → DLQ `unmapped_customer` |
| MM-03 | Enum | Mixed-case | UPPERCASE | REF-01 cross-walk; unmapped → DLQ `unknown_status` |
| MM-04 | Currency | CHF assumed (no explicit field) | explicit currency field required | target emits `"currency": "CHF"` as constant; any non-CHF policy → DLQ |
| MM-05 | Cardinality | DocumentRefs can be empty or missing | always array | default `[]` if null |

## 6. Validation & Exception Handling
| VAL ID | Scope | Check | Action | Destination | Owner |
|---|---|---|---|---|---|
| VAL-01 | record | policy.policy_no matches `^[A-Z0-9]{8,15}$` | reject | DLQ `dlq.policy.invalid_key` | R. Chen |
| VAL-02 | record | policy.customer_sk resolvable in CRM within 5 min | quarantine (retry-queue 3x) | `retry.policy.customer` | L. Ortiz |
| VAL-03 | field | status mapped via REF-01 | reject | DLQ `dlq.policy.unknown_status` | L. Ortiz |
| VAL-04 | batch | schema version ≤ current registry version | halt consumer | ops alert | R. Chen |

## 7. Reconciliation & Completeness
| REC ID | Metric | Formula | Threshold | Cadence | Evidence |
|---|---|---|---|---|---|
| REC-01 | Event count parity | `|pas.emitted − portal.committed|/pas.emitted` | ≤ 0.01% per 24h | daily 08:00 UTC | recon dashboard |
| REC-02 | Dedup | `distinct (policy_no, version) = total` | 100% | per batch | consumer log |
| REC-03 | Freshness | `now() − policy.last_synced_at` | ≤ 5 min | continuous | SRE monitor |
| REC-04 | Unmapped customers | DLQ `unmapped_customer` depth | ≤ 10 items | hourly | DLQ alerting |

## 8. Versioning, Deprecation & Rollout
| Change type | Allowed | Versioning | Notice | Rollout |
|---|---|---|---|---|
| Add optional field to event | Yes | minor (v2.y) | — | live |
| Add enum value to status | Yes | minor | 30 days | update REF-01, deploy consumer first |
| Remove field | No | major (v3) | 180 days | publish v3 + dual-emit v2/v3, sunset v2 after consumer migration |
| Rename field | No | major | 180 days | dual-emit both names; drop old after cutover |
| Tighten validation (e.g., shorter policy_no) | No | major | 90 days | migrate source records first |

## 9. Sign-Off
| Role | Name | Decision | Date |
|---|---|---|---|
| Provider owner (PAS) | T. Novak | Approved | 2026-04-22 |
| Consumer owner (ClaimsPortal) | S. Weber | Approved | 2026-04-22 |
| Integration architect | R. Chen | Approved | 2026-04-22 |
| Privacy / compliance | N. Abade | Approved | 2026-04-22 |
````
