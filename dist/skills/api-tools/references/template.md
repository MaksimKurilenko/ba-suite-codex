# API Documentation & Tooling Plan — Output Template (customize per project)

Every API-tools deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# API Documentation & Tooling Plan — <API Name>

## 1. Metadata
| Field | Value |
|---|---|
| API name | <e.g., Quote API v2> |
| Artefact types produced | <OpenAPI spec / Postman collection / Swagger UI / AsyncAPI> |
| Primary tool | <Swagger/OpenAPI 3.1 / Postman / Stoplight / Redocly> |
| Audience | <internal devs / partners / QA / BA reviewers> |
| Owner | <name, role> |
| Version | <semver> |
| Effective date | <YYYY-MM-DD> |
| Source-of-truth location | <repo path / registry> |

## 2. Coverage Checklist
| Cov ID | Coverage area | Status | Notes |
|---|---|---|---|
| COV-01 | Endpoints documented | <complete / partial / missing> | <list or count> |
| COV-02 | Request schemas | … | … |
| COV-03 | Response schemas (2xx + errors) | … | … |
| COV-04 | Authentication flows | … | … |
| COV-05 | Request/response examples (happy + edge + error) | … | … |
| COV-06 | Environments (dev/stage/prod + sandbox) | … | … |
| COV-07 | Negative test scenarios | … | … |
| COV-08 | Rate-limit & pagination behavior | … | … |
| COV-09 | Deprecation / sunset markers | … | … |

## 3. OpenAPI Specification Plan
| Spec ID | Section | Tool directive | Expected output |
|---|---|---|---|
| SPEC-01 | `info` | Title, version, contact, license | metadata block |
| SPEC-02 | `servers` | dev, stage, prod, sandbox | 4 entries with env vars |
| SPEC-03 | `security` | schemes + default | OAuth2-CC / API-Key definitions |
| SPEC-04 | `paths` | Per endpoint summary, params, body, responses | complete |
| SPEC-05 | `components/schemas` | DTOs reused across paths | shared schemas |
| SPEC-06 | `components/responses` | Standard error envelopes | reusable |
| SPEC-07 | `x-` extensions | Ownership, SLA, rate-limit annotations | team metadata |

## 4. Postman Collection Plan
| Coll ID | Folder / request | Environment variables | Pre-request script | Tests | Purpose |
|---|---|---|---|---|---|
| PM-01 | `/auth/token` | `{{client_id}}`, `{{client_secret}}`, `{{tokenUrl}}` | — | capture `access_token` | bootstrap |
| PM-02 | `POST /v2/quotes` (happy) | — | inject `Idempotency-Key` UUID | status=201, JSON schema match | main flow |
| PM-03 | `POST /v2/quotes` (validation 422) | — | — | status=422, error.code=E-VAL-* | negative |

## 5. Example Payload Blocks
```yaml
# OpenAPI fragment
paths:
  /v2/quotes:
    post:
      summary: Create a policy quote
      security:
        - oauth2CC: [quote.write]
      parameters:
        - in: header
          name: Idempotency-Key
          required: true
          schema: { type: string, maxLength: 64 }
      requestBody:
        required: true
        content:
          application/json:
            schema: { $ref: '#/components/schemas/PolicyQuoteRequest' }
            examples:
              happy: { $ref: '#/components/examples/QuoteRequestHappy' }
              edge:  { $ref: '#/components/examples/QuoteRequestEdge' }
      responses:
        '201': { $ref: '#/components/responses/QuoteCreated' }
        '422': { $ref: '#/components/responses/ValidationError' }
        '429': { $ref: '#/components/responses/Throttled' }
```

```json
// Postman request example (happy path)
{
  "name": "POST /v2/quotes (happy)",
  "request": {
    "method": "POST",
    "header": [
      { "key": "Authorization", "value": "Bearer {{access_token}}" },
      { "key": "Idempotency-Key", "value": "{{$guid}}" },
      { "key": "Content-Type", "value": "application/json" }
    ],
    "url": "{{baseUrl}}/v2/quotes",
    "body": { "mode": "raw", "raw": "{ ... }" }
  }
}
```

## 6. Validation & CI Integration
| CI ID | Gate | Tool | Trigger | Pass criteria |
|---|---|---|---|---|
| CI-01 | Spec lint | Spectral + ruleset `acme-openapi` | PR | 0 errors, ≤5 warnings |
| CI-02 | Breaking-change diff | openapi-diff | PR vs main | no breaking changes without major bump |
| CI-03 | Postman collection run | Newman | nightly + pre-release | 100% pass across 3 envs |
| CI-04 | Example ↔ schema match | `json-schema-ref-parser` + Spectral | PR | all examples validate |
| CI-05 | Docs publish | Redocly build | merge to main | Swagger UI updated + URL pingable |

## 7. Maintenance & Ownership
| Role | Name | Responsibility | Cadence |
|---|---|---|---|
| Spec owner | <name> | Approve schema changes, maintain versioning | per PR |
| Docs steward | <name> | Keep examples, errors, and notes current | weekly |
| Collection steward | <name> | Keep Postman envs + tests aligned with spec | per release |
| Security reviewer | <name> | Sign off exposed operations + sample data | per major release |

## 8. Sign-Off
| Role | Name | Decision | Date |
|---|---|---|---|
| API owner | <name> | <approved / conditional / rejected> | <YYYY-MM-DD> |
| QA lead | <name> | <approved / conditional / rejected> | <YYYY-MM-DD> |
| Security | <name> | <approved / conditional / rejected> | <YYYY-MM-DD> |
| Developer relations (if public) | <name> | <approved / conditional / rejected> | <YYYY-MM-DD> |
````
