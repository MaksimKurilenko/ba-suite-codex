# Log Model Specification — Output Template (customize per project)

Every log model specification must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Log Model Specification — <Service / Capability Name>

## 1. Metadata
| Field | Value |
|---|---|
| Service in scope | <service / capability> |
| Log format | <JSON / OTLP / syslog + schema version> |
| Ingestion pipeline | <e.g., Fluent Bit -> Kafka -> OpenSearch + S3 archive> |
| Primary consumers | <on-call / security / audit / analytics> |
| Regulatory anchor (if any) | <GDPR / DORA / SOC 2> |
| Owner | <name, role> |
| Reviewed on | <YYYY-MM-DD> |

## 2. Log Level Policy
| Level | When used | Target rate (events/s at p95 load) | Sample rate | Alertable by default |
|---|---|---|---|---|
| ERROR | request failed; integrity breach; unrecoverable | <N> | 100% | yes |
| WARN | degraded path; retryable failure | <N> | 100% | no |
| INFO | successful business event; state transition | <N> | 100% | no |
| DEBUG | verbose diagnostics | <N> | 5% (prod) / 100% (non-prod) | no |
| TRACE | deep diagnostics | 0 in prod | 0% prod | no |

## 3. Event Catalog (critical flows)
| EVT ID | Flow | Moment | Level | Event name (stable) | Mandatory fields | Emit point |
|---|---|---|---|---|---|---|
| EVT-01 | claim submission | start | INFO | `claim.submit.start` | correlation_id, tenant_id, user_id_hash | controller entry |
| EVT-02 | claim submission | success | INFO | `claim.submit.success` | correlation_id, claim_id, duration_ms, result_code | controller exit |
| EVT-03 | claim submission | failure | ERROR | `claim.submit.failure` | correlation_id, error_code, exception_class, duration_ms | exception handler |

## 4. Field Dictionary
| FLD ID | Field | Type | Required | Max length | PII class | Notes |
|---|---|---|---|---|---|---|
| FLD-01 | correlation_id | string (UUID v4) | yes | 36 | none | propagated via `traceparent` |
| FLD-02 | tenant_id | string | yes | 32 | none | |
| FLD-03 | user_id_hash | string (SHA-256 hex) | yes | 64 | pseudonymous | never raw user_id |
| FLD-04 | duration_ms | integer | yes | n/a | none | wall-clock ms |
| FLD-05 | email | string | no | 254 | PII | masked per REDACT-01 |

## 5. Redaction, Masking, and Access Rules
| RDC ID | Data class | Rule | Applied where |
|---|---|---|---|
| REDACT-01 | Email address | mask as `a***@domain.tld`; never raw | ingestion stage |
| REDACT-02 | Credit-card PAN | drop; alert on detection | ingestion stage (regex) |
| REDACT-03 | Health data | do not log; block at emit | application library |
| ACL-01 | Raw logs (prod) | access to SRE on-call + Security | IAM role `log-reader-prod` |
| ACL-02 | Redacted analytics extracts | access to Product + Analytics | role `log-analytics` |

## 6. Retention and Storage Tiers
| RET ID | Tier | Storage | Retention period | Data class | Rationale |
|---|---|---|---|---|---|
| RET-01 | Hot (searchable) | OpenSearch | 30 days | all logs redacted | incident triage |
| RET-02 | Warm (archived searchable) | S3 + Athena | 180 days | all logs redacted | historical triage |
| RET-03 | Cold (compliance) | S3 Glacier with object lock | 7 years | audit events only | regulatory |

## 7. Correlation, Sampling, and Operability
| ID | Control | Value / rule | Owner |
|---|---|---|---|
| COR-01 | Trace propagation | W3C `traceparent`, `tracestate` | Platform |
| COR-02 | Log-trace join | every log must carry `trace_id` and `span_id` | Service |
| SMP-01 | DEBUG sample rate (prod) | 5% per correlation_id | Platform |
| OPS-01 | DoD gate for critical flows | event catalog entry + integration test | Service Owner |

## 8. Validation and Evidence
| VAL ID | Check | Frequency | Pass criteria |
|---|---|---|---|
| VAL-01 | Incident-simulation triage drill | quarterly | on-call reconstructs timeline within 10 min using logs only |
| VAL-02 | PII leak scan | weekly | 0 raw email / PAN / health data detected |
| VAL-03 | Retention compliance audit | annual | hot 30 d / warm 180 d / cold 7 y confirmed |
````
