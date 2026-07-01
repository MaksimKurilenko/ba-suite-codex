# Interface Requirements Document — Output Template (customize per project)

Every IRD must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Interface Requirements Document — <Interface / Integration Name>

## 1. Metadata
| Field | Value |
|---|---|
| Document ID | IRD-<NNNN> |
| Version | <x.y> |
| Status | <Draft / In review / Approved / Baselined / Superseded / Deprecated> |
| Date issued | <YYYY-MM-DD> |
| Interface name | <business-friendly name> |
| Provider system | <system + team> |
| Consumer system(s) | <system + team> |
| Integration type | <Sync API / Async event / File transfer / Embed / Manual / Hybrid> |
| Protocol | <REST-HTTPS / gRPC / Kafka / SFTP / AMQP / …> |
| Provider owner | <name, role> |
| Consumer owner | <name, role> |
| Linked artifacts | <FRS, BRD, data dictionary, contract test repo, ADR> |

## 2. Interface Purpose and Scope
- **Business purpose:** <1-2 sentences>
- **Triggering business process:** <process / event name + ref>
- **In scope operations / events:** <bullet list>
- **Out of scope:** <bullet list>
- **Assumptions and dependencies:** <bullet list>

## 3. Interface Operations / Events
| ID | Operation / event | Direction | Trigger | Request payload ref | Response / ack payload ref | Idempotency key | Criticality |
|---|---|---|---|---|---|---|---|
| OP-01 | <verb + noun> | <Consumer → Provider / Provider → Consumer / Bi-dir> | <event / schedule / user action> | SCH-01 | SCH-02 | <field> | <Critical / High / Medium / Low> |

## 4. Data Contract and Schemas
| ID | Schema name | Format | Owner | Fields (key set) | Validation rules | Sensitivity |
|---|---|---|---|---|---|---|
| SCH-01 | <name> | <JSON / Avro / XML / CSV> | <name> | <field: type (required?)> | <rule refs> | <PII / PCI / PHI / None> |

## 5. Authentication, Authorization, and Security
| ID | Control | Mechanism | Applies to | Failure behavior | Evidence / audit |
|---|---|---|---|---|---|
| SEC-01 | Authentication | <OAuth2 / mTLS / API key / SAML> | OP-<NN> | <401 + code> | <audit log / SIEM> |
| SEC-02 | Authorization | <scope / role / ABAC rule> | OP-<NN> | <403 + code> | … |
| SEC-03 | Transport | TLS 1.2+ enforced | All | Reject connection | TLS scan evidence |
| SEC-04 | PII handling | <masking / encryption at rest> | SCH-<NN> | <n/a> | <DLP scan> |

## 6. Operational Behavior and SLAs
| Metric | Target | Measurement source | Breach action | Owner |
|---|---|---|---|---|
| Availability (provider) | <99.9% monthly> | <status page / monitor> | <incident + credit> | <name> |
| Latency p95 | <ms> | <APM dashboard> | <alert + runbook> | <name> |
| Throughput | <RPS / events per min> | <metrics> | <backpressure / queue> | <name> |
| Retry policy | <N attempts, exp backoff> | <client config> | <DLQ> | <consumer owner> |
| Timeout | <ms> | <client config> | <fail-fast / fallback> | <consumer owner> |

## 7. Error Catalog and Failure Modes
| ID | Error code | HTTP / status | Meaning | Raised by | Consumer action | Retryable? |
|---|---|---|---|---|---|---|
| ERR-01 | <E-NNNN> | <401/400/409/503/…> | … | <OP-NN / SCH-NN> | <retry / escalate / surface to user> | <Yes / No> |

## 8. Versioning, Change Control, and Deprecation
| Field | Value |
|---|---|
| Versioning scheme | <SemVer / date-based> |
| Current version | <x.y.z> |
| Backward compatibility window | <N months / releases> |
| Deprecation policy | <notice period, migration path> |
| Breaking change process | <CAB / ADR / contract-test gate> |
| Active consumers | <list of consuming systems + contact> |

## 9. Validation and Contract Test Plan
| ID | Test type | Scope | Tool / framework | Owner | Environment | Gate / cadence |
|---|---|---|---|---|---|---|
| TST-01 | Contract test | OP-<NN> | <Pact / Spring Cloud Contract> | <name> | <CI pipeline> | <every PR> |
| TST-02 | End-to-end | <flow> | <tool> | <name> | <staging> | <nightly> |
| TST-03 | Performance | <op / throughput> | <tool> | <name> | <perf env> | <pre-release> |

## 10. Open Items and Approval
| Type | ID | Description | Owner | Due date |
|---|---|---|---|---|
| Open question | OQ-01 | … | <name> | <YYYY-MM-DD> |
| Risk | R-01 | … | <name> | <YYYY-MM-DD> |
| Approval | — | <name (role) — Approved / Approved with conditions / Rejected / Pending> | <name> | <YYYY-MM-DD> |
````
