# Log Model Specification — Worked Example (reference only)

````markdown
# Log Model Specification — Claims Portal Core API

## 1. Metadata
| Field | Value |
|---|---|
| Service in scope | Claims Portal Core API (POST /claims, GET /claims/{id}, POST /auth/token) |
| Log format | JSON lines, schema `claims-log-v3.1` |
| Ingestion pipeline | Fluent Bit -> Kafka -> OpenSearch (hot) + S3 (warm) + S3 Glacier (cold) |
| Primary consumers | SRE on-call, Security SOC, Compliance, Product analytics (redacted copy) |
| Regulatory anchor | GDPR Art. 5 + 32; DORA ICT Risk; internal policy LOG-2026-01 |
| Owner | R. Chen, Service Owner |
| Reviewed on | 2026-04-22 |

## 2. Log Level Policy
| Level | When used | Target rate (events/s at p95 load) | Sample rate | Alertable by default |
|---|---|---|---|---|
| ERROR | Request failed, integrity breach, unrecoverable exception | <= 3 events/s | 100% | yes |
| WARN | Degraded path, retryable failure, circuit open | <= 15 events/s | 100% | no (aggregated alert) |
| INFO | Successful business event or state transition | <= 2,000 events/s | 100% | no |
| DEBUG | Verbose diagnostics (request/response snippets, timings) | <= 300 events/s | 5% in prod, 100% non-prod | no |
| TRACE | Deep diagnostics (method-level) | 0 in prod | 0% prod | no |

## 3. Event Catalog (critical flows)
| EVT ID | Flow | Moment | Level | Event name (stable) | Mandatory fields | Emit point |
|---|---|---|---|---|---|---|
| EVT-01 | Claim submission | start | INFO | `claim.submit.start` | correlation_id, trace_id, tenant_id, user_id_hash, route | Controller entry |
| EVT-02 | Claim submission | success | INFO | `claim.submit.success` | correlation_id, claim_id, duration_ms, result_code, db_time_ms | Controller exit |
| EVT-03 | Claim submission | failure | ERROR | `claim.submit.failure` | correlation_id, error_code, exception_class, duration_ms, retryable | Exception handler |
| EVT-04 | Claim submission | retry | WARN | `claim.submit.retry` | correlation_id, attempt, backoff_ms | Retry interceptor |
| EVT-05 | Authentication | success | INFO | `auth.token.issued` | correlation_id, tenant_id, user_id_hash, token_ttl_s | Auth service |
| EVT-06 | Authentication | failure | WARN | `auth.token.denied` | correlation_id, reason_code | Auth service |
| EVT-07 | Dependency call | scoring start | DEBUG | `dep.scoring.start` | correlation_id, claim_id | Client SDK |
| EVT-08 | Dependency call | scoring fail | WARN | `dep.scoring.fail` | correlation_id, claim_id, status, duration_ms | Client SDK |
| EVT-09 | State transition | `submitted -> enriched` | INFO | `claim.state.transition` | claim_id, from_state, to_state, actor | Enrichment worker |
| EVT-10 | Security-sensitive | token revoked | ERROR | `auth.token.revoked` | user_id_hash, reason_code, actor | Auth service |

## 4. Field Dictionary
| FLD ID | Field | Type | Required | Max length | PII class | Notes |
|---|---|---|---|---|---|---|
| FLD-01 | correlation_id | string (UUID v4) | yes | 36 | none | Propagated via `x-correlation-id` |
| FLD-02 | trace_id | string (W3C 32 hex) | yes | 32 | none | From `traceparent` |
| FLD-03 | span_id | string (W3C 16 hex) | yes | 16 | none | |
| FLD-04 | tenant_id | string | yes | 32 | none | |
| FLD-05 | user_id_hash | string (SHA-256 hex) | yes | 64 | pseudonymous | Salted per-environment; never raw |
| FLD-06 | claim_id | string (ULID) | conditional | 26 | none | Required after EVT-02 |
| FLD-07 | duration_ms | integer | yes | n/a | none | Wall-clock ms; non-negative |
| FLD-08 | result_code | string | yes | 32 | none | e.g., `OK`, `VALIDATION_FAILED` |
| FLD-09 | error_code | string | conditional | 64 | none | Required on ERROR |
| FLD-10 | exception_class | string | conditional | 256 | none | Required on ERROR |
| FLD-11 | email | string | no | 254 | PII | Masked per REDACT-01 |
| FLD-12 | ip_address | string | no | 45 | PII | Truncated /24 IPv4 or /48 IPv6 |

## 5. Redaction, Masking, and Access Rules
| RDC ID | Data class | Rule | Applied where |
|---|---|---|---|
| REDACT-01 | Email address | Mask as `a***@domain.tld`; never raw | Ingestion stage (Fluent Bit filter) |
| REDACT-02 | Credit-card PAN (PCI DSS) | Drop entire event; alert SOC | Ingestion regex `\b(?:\d[ -]*?){13,19}\b` |
| REDACT-03 | Health data (GDPR Art. 9) | Do not log at all; blocked by library | Application logger |
| REDACT-04 | IP addresses | Truncate IPv4 to /24, IPv6 to /48 | Ingestion stage |
| REDACT-05 | Free-text fields (notes, comments) | Drop by default; allow only via explicit allowlist | Application logger |
| ACL-01 | Raw logs (prod, hot) | SRE on-call + Security SOC only | IAM role `log-reader-prod` |
| ACL-02 | Redacted analytics extract | Product + Analytics | Role `log-analytics` |
| ACL-03 | Audit cold store (Glacier) | Compliance officer only, 4-eye retrieval | Role `log-auditor` + approval |

## 6. Retention and Storage Tiers
| RET ID | Tier | Storage | Retention period | Data class | Rationale |
|---|---|---|---|---|---|
| RET-01 | Hot (searchable) | OpenSearch (eu-central-1) | 30 days | All redacted logs | Incident triage; p95 search < 5 s |
| RET-02 | Warm (archived searchable) | S3 + Athena | 180 days | All redacted logs | Quarterly trend investigation |
| RET-03 | Cold (compliance) | S3 Glacier Deep Archive with Object Lock | 7 years | Audit events only (EVT-05, EVT-06, EVT-09, EVT-10) | DORA + internal policy |
| RET-04 | Security (SIEM) | Splunk | 12 months | Security-tagged events | SOC investigations |
| RET-05 | Debug | Ephemeral (OpenSearch) | 7 days | DEBUG-level only | Cost control |

## 7. Correlation, Sampling, and Operability
| ID | Control | Value / rule | Owner |
|---|---|---|---|
| COR-01 | Trace propagation | W3C `traceparent` + `tracestate` headers, inbound and outbound | Platform team |
| COR-02 | Log-trace join | Every log event carries `trace_id` + `span_id`; OpenSearch field mapping required | Service team |
| COR-03 | Correlation ID propagation | `x-correlation-id` header end-to-end; generated at edge if absent | Platform team |
| SMP-01 | DEBUG sampling | 5% by `correlation_id` hash in prod; 100% sticky when sampled | Platform team |
| SMP-02 | ERROR force-include | Any request with an ERROR event promotes its full trace to 100% retention | Platform team |
| OPS-01 | DoD gate for critical flows | Event catalog entry + integration test `it-log-coverage` | Service Owner |
| OPS-02 | Log-to-alert pipeline | Kafka topic `alert.logs` with rules on EVT-03, EVT-10 | SRE |
| OPS-03 | Runbook links | Every ERROR event name maps to a runbook ID in wiki | Service team |

## 8. Validation and Evidence
| VAL ID | Check | Frequency | Pass criteria |
|---|---|---|---|
| VAL-01 | Incident-simulation triage drill | quarterly | On-call reconstructs incident timeline within 10 min using logs only; no additional tooling |
| VAL-02 | PII leak scan (regex + ML) | weekly | 0 raw email / PAN / health-data records detected |
| VAL-03 | Retention compliance audit | annual | Hot 30 d / Warm 180 d / Cold 7 y all confirmed; deletion lag < 24 h |
| VAL-04 | Correlation coverage | monthly | >= 99.5% of ERROR events join to a trace; >= 99% of INFO business events carry claim_id when applicable |
| VAL-05 | Event catalog coverage | per release | Every new critical flow adds EVT-xx before release (DoD gate) |
| VAL-06 | Sampling honesty | monthly | Actual DEBUG sample rate within 4-6% (±1 pp of target) |
````
