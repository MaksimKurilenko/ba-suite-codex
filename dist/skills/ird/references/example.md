# Interface Requirements Document — Worked Example (reference only)

````markdown
# Interface Requirements Document — Claims Portal ↔ Guidewire ClaimCenter Sync

## 1. Metadata
| Field | Value |
|---|---|
| Document ID | IRD-0032 |
| Version | 0.4 |
| Status | In review |
| Date issued | 2026-04-22 |
| Interface name | Claims Portal ClaimCenter Sync |
| Provider system | Guidewire ClaimCenter (Claims Platform team) |
| Consumer system(s) | Claims Portal (Digital Channels team) |
| Integration type | Sync API + Async webhook |
| Protocol | REST-HTTPS + HMAC-signed webhook |
| Provider owner | R. Chen (Eng Lead, Claims Platform) |
| Consumer owner | M. Iqbal (Tech Lead, Digital Channels) |
| Linked artifacts | FRS-0077, BRD-0042, DD-2026-02, Pact repo `claims-portal-cc-pact`, ADR-0114 |

## 2. Interface Purpose and Scope
- **Business purpose:** Allow the Claims Portal to submit new FNOL claims and read claim status from ClaimCenter, and let ClaimCenter push status changes back to the portal.
- **Triggering business process:** FNOL submission and claim status viewing (see FRS-0077 FR-004, FR-005).
- **In scope operations / events:** Submit FNOL, Fetch claim status, Receive claim-status-changed webhook.
- **Out of scope:** Payment instructions, subrogation workflows, broker-initiated claims.
- **Assumptions and dependencies:** Provider runs ClaimCenter 11.x; shared enterprise IdP issues service tokens; claim numbering owned by ClaimCenter.

## 3. Interface Operations / Events
| ID | Operation / event | Direction | Trigger | Request payload ref | Response / ack payload ref | Idempotency key | Criticality |
|---|---|---|---|---|---|---|---|
| OP-01 | POST /claims (submit FNOL) | Consumer → Provider | User submits FNOL in portal | SCH-01 | SCH-02 | `clientRequestId` | Critical |
| OP-02 | GET /claims/{claimNumber} | Consumer → Provider | User opens *My claims* | n/a | SCH-03 | n/a | High |
| OP-03 | `claim.status.changed` webhook | Provider → Consumer | ClaimCenter state transition | SCH-04 | 200 + SCH-05 ack | `eventId` | High |

## 4. Data Contract and Schemas
| ID | Schema name | Format | Owner | Fields (key set) | Validation rules | Sensitivity |
|---|---|---|---|---|---|---|
| SCH-01 | SubmitFnolRequest v1 | JSON | M. Iqbal | policyNumber:string (req), incidentDate:date (req), incidentType:enum (req), description:string (req), attachments[]:AttachmentRef, clientRequestId:uuid (req) | incidentDate ≤ today; enum ∈ {AUTO, PROPERTY, LIABILITY, OTHER} | PII |
| SCH-02 | SubmitFnolResponse v1 | JSON | R. Chen | claimNumber:string, status:enum, createdAt:iso8601 | status ∈ {RECEIVED, DUPLICATE} | None |
| SCH-03 | ClaimStatusResponse v1 | JSON | R. Chen | claimNumber, status, reserveAmount?, nextActionDate?, handler:string | status ∈ CC state machine | PII |
| SCH-04 | ClaimStatusChangedEvent v1 | JSON | R. Chen | eventId:uuid, claimNumber, oldStatus, newStatus, occurredAt:iso8601 | HMAC-SHA256 signed | None |
| SCH-05 | WebhookAck v1 | JSON | M. Iqbal | eventId, receivedAt | — | None |

## 5. Authentication, Authorization, and Security
| ID | Control | Mechanism | Applies to | Failure behavior | Evidence / audit |
|---|---|---|---|---|---|
| SEC-01 | Authentication | OAuth2 client-credentials via enterprise IdP | OP-01, OP-02 | 401 + E-7001 | IdP token audit |
| SEC-02 | Authorization | Scope `claims.write` for OP-01, `claims.read` for OP-02 | OP-01, OP-02 | 403 + E-7002 | SIEM |
| SEC-03 | Webhook auth | HMAC-SHA256 signature in `X-CC-Signature` + shared secret rotated 90d | OP-03 | 401 + drop event | SIEM |
| SEC-04 | Transport | TLS 1.2+ enforced, mTLS optional for OP-03 | All | Reject connection | TLS scan evidence |
| SEC-05 | PII handling | Field-level encryption for description and attachment metadata at rest | SCH-01, SCH-03 | n/a | DLP scan + Privacy review |

## 6. Operational Behavior and SLAs
| Metric | Target | Measurement source | Breach action | Owner |
|---|---|---|---|---|
| Availability (ClaimCenter) | 99.9% monthly | Enterprise status page | Incident + post-mortem | R. Chen |
| OP-01 latency p95 | 800 ms | APM dashboard `portal-cc` | PagerDuty alert | R. Chen |
| OP-02 latency p95 | 300 ms | APM dashboard `portal-cc` | Alert + cache extension | R. Chen |
| Throughput | 50 submissions/min sustained, 300 peak | Metrics | Queue backpressure | R. Chen |
| Retry policy (OP-01) | 3 attempts, exponential backoff base 2s, max 30s | Portal client config | Move to async submit queue, surface ERR-05 | M. Iqbal |
| Webhook delivery retry (OP-03) | 5 attempts over 30 min | ClaimCenter config | DLQ + ops alert | R. Chen |
| Timeout (OP-01, OP-02) | 3 s | Portal client config | Fail-fast + ERR-05 / ERR-07 | M. Iqbal |

## 7. Error Catalog and Failure Modes
| ID | Error code | HTTP / status | Meaning | Raised by | Consumer action | Retryable? |
|---|---|---|---|---|---|---|
| ERR-01 | E-7001 | 401 | Invalid or expired token | OP-01, OP-02 | Refresh token, retry once | Yes |
| ERR-02 | E-7002 | 403 | Missing scope | OP-01, OP-02 | Escalate to provider owner | No |
| ERR-03 | E-7101 | 409 | Duplicate `clientRequestId` | OP-01 | Treat as success, reuse claimNumber | No |
| ERR-04 | E-7102 | 422 | Schema validation failed | OP-01 | Surface as ERR-06 to user | No |
| ERR-05 | E-7201 | 503 | Downstream unavailable | OP-01, OP-02 | Retry w/ backoff, then ERR-05 user message | Yes |
| ERR-06 | E-7301 | 401 (webhook) | Bad HMAC signature | OP-03 | Drop event, alert SecOps | No |

## 8. Versioning, Change Control, and Deprecation
| Field | Value |
|---|---|
| Versioning scheme | SemVer on schema (v1, v1.1, v2) + URL path versioning |
| Current version | 1.0.0 (planned GA 2026-07-01) |
| Backward compatibility window | 6 months per major version |
| Deprecation policy | 90-day notice via ADR + enterprise API catalog; sunset email 30 days before |
| Breaking change process | ADR + Architecture Review Board + Pact contract test gate in CI |
| Active consumers | Claims Portal (MVP), planned: Broker Portal (phase 2) |

## 9. Validation and Contract Test Plan
| ID | Test type | Scope | Tool / framework | Owner | Environment | Gate / cadence |
|---|---|---|---|---|---|---|
| TST-01 | Consumer-driven contract test | OP-01, OP-02, SCH-01/02/03 | Pact | M. Iqbal | CI (portal repo) | Every PR + nightly provider verify |
| TST-02 | Webhook contract test | OP-03, SCH-04/05 | Pact message contract | R. Chen | CI (CC repo) | Every PR |
| TST-03 | End-to-end FNOL submit | Full FR-004 flow | Playwright + API harness | QA Lead | Staging | Nightly + pre-release |
| TST-04 | Performance | OP-01 @ 300 RPS peak | k6 | Perf team | Perf env | Pre-release + quarterly |
| TST-05 | Security | SEC-01 through SEC-05 | OWASP ZAP + manual review | SecOps | Staging | Pre-release + annual |

## 10. Open Items and Approval
| Type | ID | Description | Owner | Due date |
|---|---|---|---|---|
| Open question | OQ-01 | Is OP-02 response cache of 60s acceptable given regulator status-reporting requirements? | N. Abade | 2026-05-02 |
| Open question | OQ-02 | Should webhook signing secret rotation be automated via vault? | SecOps | 2026-05-09 |
| Risk | R-01 | ClaimCenter 11.x upgrade planned Q4 may break SCH-03 — confirm contract test coverage | R. Chen | 2026-09-30 |
| Approval | — | M. Iqbal (Consumer owner) — Approved | M. Iqbal | 2026-04-22 |
| Approval | — | R. Chen (Provider owner) — Approved with conditions (OQ-01 resolution) | R. Chen | 2026-04-22 |
| Approval | — | SecOps — Pending | TBC — SecOps review 2026-05-06 | 2026-05-06 |
````
