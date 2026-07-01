# Interface Contract — Output Template (customize per project)

Every interface-contract specification must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Interface Contract — <Interface Name>

## 1. Metadata
| Field | Value |
|---|---|
| Interface name | <e.g., Quote API v2> |
| Contract version | <semver> |
| Provider | <team / service> |
| Consumers | <team/service list> |
| Interaction style | <sync REST / SOAP / gRPC / async event / webhook / file> |
| Transport | <HTTPS / TLS mTLS / Kafka / SFTP> |
| Auth scheme | <OAuth2-CC / OAuth2-AC / API-Key / mTLS / JWT-bearer> |
| Discovery / catalog location | <URL / registry> |
| Status | <draft / active / deprecated / retired> |
| Effective date | <YYYY-MM-DD> |
| Sunset date | <YYYY-MM-DD or —> |

## 2. Endpoints / Operations
| EP ID | Method | Path / Topic / Operation | Summary | Idempotent | Safe | Timeout | Rate limit |
|---|---|---|---|---|---|---|---|
| EP-01 | <POST / GET / event> | <`/v2/quotes` or `quote.created.v1`> | … | <Y/N> | <Y/N> | <ms> | <rpm / burst> |

## 3. Payload Schemas
| Schema ID | EP ID | Direction | Media type | Schema URI / inline | Size limit |
|---|---|---|---|---|---|
| SCH-01 | EP-01 | request / response / event | <application/json> | <URL / see block below> | <e.g., 256 KB> |

```<json|yaml>
<representative schema fragment (JSON Schema / OpenAPI / AsyncAPI / XSD)>
```

## 4. Behavioral Semantics
| Sem ID | EP ID | Precondition | Side effect | Ordering | Idempotency key | Retry-safe | Consistency window |
|---|---|---|---|---|---|---|---|
| SEM-01 | EP-01 | … | … | <none / per-key / global> | `<header or field>` | <Y/N> | <strong / read-after-write / eventual + bound> |

## 5. Error Contract
| Err ID | EP ID | Status / code | Meaning | Transient? | Client action | Error envelope field |
|---|---|---|---|---|---|---|
| ERR-01 | EP-01 | 400 E-VAL-001 | Validation failure | No | fix payload | `error.code`, `error.field` |
| ERR-02 | EP-01 | 401 E-AUTH-001 | Auth failed | No | re-auth | — |
| ERR-03 | EP-01 | 409 E-CONFLICT-002 | Duplicate idempotency key | No | dedupe client-side | `error.existingId` |
| ERR-04 | EP-01 | 429 E-RATE-001 | Throttled | Yes | honor `Retry-After` | — |
| ERR-05 | EP-01 | 503 E-DEP-001 | Downstream unavailable | Yes | retry with backoff | — |

## 6. NFRs & Observability
| NFR ID | Dimension | Target (p50/p95/p99) | Availability | Backpressure | Required headers | Correlation field |
|---|---|---|---|---|---|---|
| NFR-01 | Latency | 80/250/800 ms | 99.9% monthly | 429 after quota | `X-Correlation-Id`, `X-Request-Id`, `traceparent` | `$.meta.correlationId` |

## 7. Versioning & Deprecation
| Change type | Allowed | Versioning rule | Notice period | Rollout approach |
|---|---|---|---|---|
| Add optional field | Yes | minor bump | — | live |
| Add required field | No | major bump | 90 days | dual-version |
| Remove field / endpoint | No | major bump | 180 days + `Deprecation`/`Sunset` headers | dual-version → sunset |
| Tighten validation | No | major bump | 90 days | dual-version |
| Change error code semantics | No | major bump | 90 days | dual-version |

## 8. Contract Test Plan
| Test ID | Type | Location (repo) | Trigger | Pass criteria | Owner |
|---|---|---|---|---|---|
| CT-01 | Schema (provider) | <repo/path> | CI on PR | schema ≤ current version + no breaking diff | provider |
| CT-02 | Consumer-driven (Pact) | <repo/path> | nightly + pre-release | all consumer expectations pass | consumer |
| CT-03 | Conformance (behavioral) | <repo/path> | pre-release gate | all SEM- and ERR- rows covered | provider |

## 9. Sign-Off
| Role | Name | Decision | Date |
|---|---|---|---|
| Provider owner | <name> | <approved / conditional / rejected> | <YYYY-MM-DD> |
| Consumer leads | <names> | <approved / conditional / rejected> | <YYYY-MM-DD> |
| Security review | <name> | <approved / conditional / rejected> | <YYYY-MM-DD> |
| API governance board | <name> | <approved / conditional / rejected> | <YYYY-MM-DD> |
````
