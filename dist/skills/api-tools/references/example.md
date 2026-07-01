# API Documentation & Tooling Plan — Worked Example (reference only)

````markdown
# API Documentation & Tooling Plan — Quote API v2

## 1. Metadata
| Field | Value |
|---|---|
| API name | Quote API v2 |
| Artefact types produced | OpenAPI 3.1 spec, Swagger UI, Postman collection, partner sandbox |
| Primary tool | OpenAPI 3.1 (source of truth) + Postman (validation + onboarding) |
| Audience | Internal devs, partner brokers, QA, BA reviewers |
| Owner | R. Chen (Quote Platform) |
| Version | 2.1.0 |
| Effective date | 2026-04-22 |
| Source-of-truth location | repo `quote-api` path `/specs/openapi.yaml`; published at https://api-catalog.acme.com/quote/v2 |

## 2. Coverage Checklist
| Cov ID | Area | Status | Notes |
|---|---|---|---|
| COV-01 | Endpoints documented | complete | 3 endpoints (POST, GET one, GET list) |
| COV-02 | Request schemas | complete | all referenced from components/schemas |
| COV-03 | Response schemas | complete | 201, 400, 401, 403, 409, 422, 429, 503 |
| COV-04 | Auth flows | complete | OAuth2-CC + client credential issuance via IdP |
| COV-05 | Examples | complete | 3 happy + 2 edge + 5 error |
| COV-06 | Environments | complete | dev, stage, prod, sandbox |
| COV-07 | Negative scenarios | partial | missing 413 payload-too-large test |
| COV-08 | Rate-limit & pagination | complete | documented with Retry-After + cursor |
| COV-09 | Deprecation markers | n/a | v2 active; v1 already retired |

## 3. OpenAPI Specification Plan
| Spec ID | Section | Directive | Output |
|---|---|---|---|
| SPEC-01 | info | title `Quote API`, version `2.1.0`, contact `quote-api@acme.com` | info block |
| SPEC-02 | servers | 4 servers: dev/stage/prod/sandbox | entries using `{env}` |
| SPEC-03 | security | `oauth2CC` scheme with scopes `quote.write`, `quote.read` | applied per endpoint |
| SPEC-04 | paths | `/v2/quotes`, `/v2/quotes/{id}`, `/v2/quotes` (GET) | complete |
| SPEC-05 | components/schemas | PolicyQuoteRequest, PolicyQuoteResponse, ErrorEnvelope, Coverage | reused |
| SPEC-06 | components/responses | QuoteCreated, ValidationError, DuplicateIdempotency, Throttled | reusable |
| SPEC-07 | x- extensions | `x-owner`, `x-sla`, `x-rate-limit`, `x-audience` | ownership/SLA meta |

## 4. Postman Collection Plan
| Coll ID | Folder / request | Env vars | Pre-request | Tests | Purpose |
|---|---|---|---|---|---|
| PM-01 | Auth / Get token | `{{clientId}}`, `{{clientSecret}}`, `{{tokenUrl}}` | — | capture `access_token` + 3500s expiry | bootstrap |
| PM-02 | Quotes / Create (happy) | — | inject `Idempotency-Key` via `{{$guid}}` | 201, Location header, schema match | main flow |
| PM-03 | Quotes / Create (DOB < 18) | — | — | 422 + `error.code = E-FMT-014` | negative |
| PM-04 | Quotes / Create (bad currency) | — | — | 422 + `error.fields[0] = currency` | negative |
| PM-05 | Quotes / Create (re-used key, different body) | — | reuse prior UUID | 409 + `error.existingQuoteId` | negative |
| PM-06 | Quotes / Get by id | `{{lastQuoteId}}` | — | 200 + schema match | sync read |
| PM-07 | Quotes / List (cursor) | — | — | 200 + `meta.cursor` present | pagination |
| PM-08 | Quotes / Throttled | — | replay fast in loop | 429 + `Retry-After` | backpressure |

## 5. Example Payload Blocks
```yaml
paths:
  /v2/quotes:
    post:
      summary: Create a policy quote
      x-owner: quote-platform
      x-sla: p95<=500ms; avail 99.9% monthly
      x-rate-limit: 600rpm; burst 100
      security: [ { oauth2CC: [quote.write] } ]
      parameters:
        - in: header
          name: Idempotency-Key
          required: true
          schema: { type: string, maxLength: 64 }
        - in: header
          name: X-Correlation-Id
          required: false
          schema: { type: string }
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: '#/components/schemas/PolicyQuoteRequest' }
            examples:
              happy: { $ref: '#/components/examples/QuoteRequestHappy' }
              edge:  { $ref: '#/components/examples/QuoteRequestMinimum' }
      responses:
        '201': { $ref: '#/components/responses/QuoteCreated' }
        '400': { $ref: '#/components/responses/MalformedJson' }
        '401': { $ref: '#/components/responses/AuthFailed' }
        '409': { $ref: '#/components/responses/DuplicateIdempotency' }
        '422': { $ref: '#/components/responses/ValidationError' }
        '429': { $ref: '#/components/responses/Throttled' }
```

```json
{
  "name": "POST /v2/quotes (happy)",
  "request": {
    "method": "POST",
    "header": [
      { "key": "Authorization", "value": "Bearer {{access_token}}" },
      { "key": "Idempotency-Key", "value": "{{$guid}}" },
      { "key": "Content-Type", "value": "application/json" },
      { "key": "X-Correlation-Id", "value": "pm-{{$timestamp}}" }
    ],
    "url": "{{baseUrl}}/v2/quotes",
    "body": {
      "mode": "raw",
      "raw": "{\"quoteId\":\"{{$guid}}\",\"broker\":{\"id\":\"001A00000XYZ12345Q\"},\"applicant\":{\"legalName\":\"Jane Doe\",\"dateOfBirth\":\"1985-07-12\"},\"coverage\":[{\"productCode\":\"LIFE-01\",\"sumInsured\":250000.00,\"currency\":\"EUR\"}]}"
    }
  },
  "event": [
    {
      "listen": "test",
      "script": {
        "exec": [
          "pm.test('status 201', () => pm.response.to.have.status(201));",
          "pm.test('Location header present', () => pm.expect(pm.response.headers.get('Location')).to.match(/\\/v2\\/quotes\\/[a-f0-9-]+/));",
          "const body = pm.response.json(); pm.environment.set('lastQuoteId', body.id);"
        ]
      }
    }
  ]
}
```

## 6. Validation & CI Integration
| CI ID | Gate | Tool | Trigger | Pass criteria |
|---|---|---|---|---|
| CI-01 | Spec lint | Spectral with `acme-openapi` ruleset | PR | 0 errors, ≤5 warnings |
| CI-02 | Breaking-change diff | `openapi-diff` | PR vs main | no breaking diff without major bump |
| CI-03 | Postman run | Newman on dev + stage | nightly + pre-release | 100% pass; ≤1% flake |
| CI-04 | Example ↔ schema | `json-schema-ref-parser` | PR | all examples validate |
| CI-05 | Docs publish | Redocly | merge to main | Swagger UI deployed to `/docs/quote/v2` |
| CI-06 | Partner sandbox smoke | Newman against sandbox | daily 06:00 UTC | all happy paths pass |

## 7. Maintenance & Ownership
| Role | Name | Responsibility | Cadence |
|---|---|---|---|
| Spec owner | R. Chen | Approve schema changes; own semver | per PR |
| Docs steward | M. Kurilenko | Update examples, errors, copy | weekly |
| Collection steward | T. Novak | Keep Postman envs + tests in sync | per release |
| Security reviewer | N. Abade | Approve payload samples, sandbox data | per major release |

## 8. Sign-Off
| Role | Name | Decision | Date |
|---|---|---|---|
| API owner | R. Chen | Approved | 2026-04-22 |
| QA lead | T. Novak | Approved | 2026-04-22 |
| Security | N. Abade | Approved | 2026-04-22 |
| Developer relations | L. Ortiz | Approved | 2026-04-22 |
````
