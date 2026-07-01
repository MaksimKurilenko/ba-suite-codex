# Interoperability & Mapping Specification — Output Template (customize per project)

Every interoperability/mapping deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Interoperability & Mapping Specification — <System A ↔ System B>

## 1. Metadata
| Field | Value |
|---|---|
| Integration name | <e.g., PolicyAdmin ↔ ClaimsPortal Policy-Sync> |
| Exchange pattern | <request/response / event / batch file / CDC stream> |
| Direction | <A→B / B→A / bi-directional> |
| Trigger | <event / schedule / on-demand> |
| Business process | <process name supported> |
| Transport | <HTTPS REST / Kafka / SFTP / AS2> |
| Contract version (provider) | <semver + link> |
| Contract version (consumer) | <semver + link> |
| Effective date | <YYYY-MM-DD> |
| Integration owner | <name> |

## 2. Semantic Alignment
| Sem ID | Source concept | Target concept | Semantic match | Notes / divergence |
|---|---|---|---|---|
| SEM-01 | <A.entity.field> | <B.entity.field> | <exact / aligned / partial / divergent> | <timezone / enum / cardinality diff> |

## 3. Field-Level Mapping
| MAP ID | Source field | Type | Target field | Type | Req | Cardinality | Transformation | Default | Reference table | Sensitivity |
|---|---|---|---|---|---|---|---|---|---|---|
| MAP-01 | <A.table.col> | <type> | <B.table.col> | <type> | <Y/N> | <1:1 / 1:N> | <Copy/Convert/Lookup/Derive/Default/Split/Concat> | <value or —> | <REF-XX or —> | <PII/None> |

## 4. Reference / Enum Cross-walks
| REF ID | Field | Source value | Target value | Valid from | Retired on |
|---|---|---|---|---|---|
| REF-01 | status | `Active` | `ACTIVE` | 2026-01-01 | — |

## 5. Semantic Mismatch Handling
| MM ID | Mismatch type | Source convention | Target convention | Handling rule |
|---|---|---|---|---|
| MM-01 | Timezone | naive local (Europe/Zurich) | UTC | convert at boundary, attach `X-Source-TZ` |
| MM-02 | Unit | metric (kg) | imperial (lb) | convert to target, preserve source in `meta.originalValue` |
| MM-03 | Enum | `Ok` / `NotOk` | `APPROVED` / `DECLINED` | REF-02 cross-walk; unmapped → DLQ |
| MM-04 | Null | `""` empty string | `null` | empty string → null at target |
| MM-05 | Identifier lifecycle | source allows re-use of IDs | target requires global uniqueness | reject re-used IDs to exception queue |

## 6. Validation & Exception Handling
| VAL ID | Scope | Check | Action on failure | Destination | Owner |
|---|---|---|---|---|---|
| VAL-01 | record | … | reject / quarantine / default | DLQ / exception queue | <name> |

## 7. Reconciliation & Completeness
| REC ID | Metric | Formula | Threshold | Cadence | Evidence artifact |
|---|---|---|---|---|---|
| REC-01 | Count parity | `abs(src − tgt)/src` | ≤ 0.01% | per batch | daily report |
| REC-02 | Dedup | `distinct target_id = total target rows` | 100% | per batch | dedup log |

## 8. Versioning, Deprecation & Rollout
| Change type | Allowed | Versioning | Notice | Rollout approach |
|---|---|---|---|---|
| Additive optional field | Yes | minor | — | live |
| Breaking field removal | No | major | 180 days | dual-write / versioned endpoint |
| Enum value added | Yes | minor | 30 days | cross-walk update |
| Enum value removed | No | major | 90 days | migrate then drop |
| Schema rename | No | major | 180 days | dual-write |

## 9. Sign-Off
| Role | Name | Decision | Date |
|---|---|---|---|
| Provider owner (source) | <name> | <approved / conditional / rejected> | <YYYY-MM-DD> |
| Consumer owner (target) | <name> | <approved / conditional / rejected> | <YYYY-MM-DD> |
| Integration architect | <name> | <approved / conditional / rejected> | <YYYY-MM-DD> |
| Privacy / compliance | <name> | <approved / conditional / rejected> | <YYYY-MM-DD> |
````
