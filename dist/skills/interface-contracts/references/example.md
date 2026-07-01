# Interface Contract — Worked Example (reference only)

````markdown
# Interface Contract — Quote API v2

## 1. Metadata
| Field | Value |
|---|---|
| Interface name | Quote API |
| Contract version | 2.1.0 |
| Provider | Quote Platform (R. Chen) |
| Consumers | BrokerPortal-Web, PartnerGateway, InternalCRM |
| Interaction style | sync REST |
| Transport | HTTPS 1.1 + TLS 1.3 |
| Auth scheme | OAuth2 Client Credentials (scope `quote.write`) |
| Discovery / catalog location | https://api-catalog.acme.com/quote/v2 |
| Status | Active |
| Effective date | 2026-04-22 |
| Sunset date | — |

## 2. Endpoints / Operations
| EP ID | Method | Path | Summary | Idempotent | Safe | Timeout | Rate limit |
|---|---|---|---|---|---|---|---|
| EP-01 | POST | `/v2/quotes` | Create a policy quote | Y (via `Idempotency-Key`) | N | 5000 ms | 600 rpm / burst 100 |
| EP-02 | GET  | `/v2/quotes/{id}` | Retrieve a quote | Y | Y | 2000 ms | 1200 rpm |
| EP-03 | GET  | `/v2/quotes` | List quotes (paged) | Y | Y | 3000 ms | 600 rpm |

## 3. Payload Schemas
| Schema ID | EP ID | Direction | Media type | Schema URI | Size limit |
|---|---|---|---|---|---|
| SCH-01 | EP-01 | request | application/json | /schemas/quote/v2/PolicyQuoteRequest.schema.json | 256 KB |
| SCH-02 | EP-01, EP-02 | response | application/json | /schemas/quote/v2/PolicyQuoteResponse.schema.json | 512 KB |
| SCH-03 | all | error | application/json | /schemas/common/v1/ErrorEnvelope.schema.json | 8 KB |

```yaml
openapi: 3.1.0
info: { title: Quote API, version: 2.1.0 }
paths:
  /v2/quotes:
    post:
      summary: Create a policy quote
      parameters:
        - in: header
          name: Idempotency-Key
          required: true
          schema: { type: string, maxLength: 64 }
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: "#/components/schemas/PolicyQuoteRequest" }
      responses:
        "201": { $ref: "#/components/responses/QuoteCreated" }
        "400": { $ref: "#/components/responses/ValidationError" }
        "409": { $ref: "#/components/responses/DuplicateIdempotency" }
        "429": { $ref: "#/components/responses/Throttled" }
```

## 4. Behavioral Semantics
| Sem ID | EP ID | Precondition | Side effect | Ordering | Idempotency key | Retry-safe | Consistency window |
|---|---|---|---|---|---|---|---|
| SEM-01 | EP-01 | Broker authenticated with `quote.write`; request body valid | Persist quote; emit `quote.created.v1` event | per idempotency key | `Idempotency-Key` header | Y within 24h key TTL | read-after-write within 500 ms |
| SEM-02 | EP-02 | Quote exists and caller has scope | none | — | — | Y | strong |
| SEM-03 | EP-03 | Caller has scope | none | sorted by `created_at` desc | — | Y | eventual ≤ 2s |

## 5. Error Contract
| Err ID | EP ID | Status / code | Meaning | Transient? | Client action | Envelope field |
|---|---|---|---|---|---|---|
| ERR-01 | EP-01 | 400 E-VAL-001 | Body schema invalid | No | fix payload | `error.code`, `error.fields[]` |
| ERR-02 | EP-01..03 | 401 E-AUTH-001 | Invalid/expired token | No | refresh token | — |
| ERR-03 | EP-01..03 | 403 E-AUTHZ-001 | Missing scope | No | re-provision | — |
| ERR-04 | EP-01 | 409 E-IDEMP-001 | Idempotency key reused with different body | No | resolve client-side | `error.existingQuoteId` |
| ERR-05 | EP-01..03 | 429 E-RATE-001 | Throttled | Yes | honor `Retry-After` | — |
| ERR-06 | EP-01..03 | 503 E-DEP-001 | Rating engine unavailable | Yes | retry with backoff 2× + jitter | — |

## 6. NFRs & Observability
| NFR ID | Dimension | Target (p50/p95/p99) | Availability | Backpressure | Required headers | Correlation field |
|---|---|---|---|---|---|---|
| NFR-01 | Latency EP-01 | 120/350/900 ms | 99.9% monthly | 429 at > 600 rpm | `X-Correlation-Id`, `traceparent`, `Idempotency-Key` | `$.meta.correlationId` |
| NFR-02 | Latency EP-02 | 40/120/300 ms | 99.95% monthly | 429 at > 1200 rpm | `X-Correlation-Id`, `traceparent` | `$.meta.correlationId` |
| NFR-03 | Payload size | request ≤ 256 KB; response ≤ 512 KB | — | 413 on exceed | — | — |

## 7. Versioning & Deprecation
| Change type | Allowed | Versioning | Notice period | Rollout |
|---|---|---|---|---|
| Add optional field | Yes | minor (2.x → 2.(x+1)) | — | live |
| Add enum to `productCode` | Yes | minor | 30 days | live |
| Add required field | No | major (→ v3) | 90 days | dual-version via `/v3` |
| Remove endpoint | No | major | 180 days + `Sunset: <date>` header | dual-version → sunset |
| Tighten validation | No | major | 90 days | dual-version |

## 8. Contract Test Plan
| Test ID | Type | Location | Trigger | Pass criteria | Owner |
|---|---|---|---|---|---|
| CT-01 | OpenAPI schema lint + diff | repo quote-api | CI on PR | Spectral clean + no breaking diff via openapi-diff | Quote Platform |
| CT-02 | Consumer-driven (Pact) | repo quote-api-pacts | nightly + pre-release | 100% of BrokerPortal + Partner + CRM pacts pass | consumers |
| CT-03 | Conformance (Postman run) | repo quote-api/postman | pre-release gate | All SEM-/ERR- rows exercised, ≤1% flake | Quote Platform |
| CT-04 | Performance (k6) | repo quote-api/perf | weekly | Meets NFR-01/02 | SRE |

## 9. Sign-Off
| Role | Name | Decision | Date |
|---|---|---|---|
| Provider owner | R. Chen | Approved | 2026-04-22 |
| Consumer lead (BrokerPortal) | S. Weber | Approved | 2026-04-22 |
| Consumer lead (PartnerGateway) | T. Novak | Approved | 2026-04-22 |
| Security review | N. Abade | Approved | 2026-04-22 |
| API governance board | J. Patel | Approved | 2026-04-22 |
````
