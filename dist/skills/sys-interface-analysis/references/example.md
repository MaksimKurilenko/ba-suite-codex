# System Interface Analysis — Worked Example (reference only)

````markdown
# System Interface Analysis — Claims Portal MVP Integration Landscape

## 1. Metadata
| Field | Value |
|---|---|
| Scope | ClaimsPortal ↔ PAS, ↔ CRM-Salesforce, ↔ DocumentStore, ↔ IdP |
| Purpose | Discover + validate for MVP scope freeze |
| Decision driver | Q3 build kickoff; ARB SSO ratification |
| Analyst | M. Kurilenko (BA) |
| Date | 2026-04-22 |
| Evidence window | 2026-03-10 through 2026-04-21 |
| Confidentiality | Internal |
| Version | 0.9.0 (pre-ARB) |

## 2. Systems in Scope
| Sys ID | System | Role | Owner (team) | Tech contact | Criticality |
|---|---|---|---|---|---|
| SYS-01 | ClaimsPortal | Consumer (new) | Claims (S. Weber) | R. Chen | Critical |
| SYS-02 | PAS (PolicyAdmin) | Source | Policy Platform | T. Novak | Critical |
| SYS-03 | CRM-Salesforce | Source | Customer Domain | S. Weber | Critical |
| SYS-04 | DocumentStore (S3+Vault) | Source | Platform | R. Chen | High |
| SYS-05 | IdP (OIDC) | Broker | Security | N. Abade | Critical |

## 3. Interface Inventory
| IF ID | Source | Target | Direction | Protocol | Pattern | Classification | Volume/day | Peak TPS | Known issues |
|---|---|---|---|---|---|---|---|---|---|
| IF-01 | SYS-02 | SYS-01 | one-way | Kafka (Avro) | async event | Restricted | ~40k events | 80 | Schema drift in staging 2026-03-12 |
| IF-02 | SYS-03 | SYS-01 | one-way | REST GET | sync | Restricted (PII) | ~8k calls | 12 | No rate-limit contract published |
| IF-03 | SYS-04 | SYS-01 | one-way | pre-signed URL | on-demand | Restricted | variable | — | Token lifetime unclear |
| IF-04 | SYS-05 | SYS-01 | bi-directional | OIDC (HTTPS) | sync | Internal | ~5k logins | 30 | Token lifetime to be spiked (A-01 from 2026-04-22 meeting) |

## 4. Data Contract Findings
| DC ID | IF ID | Evidence | Confidence | Current state | Gap / risk | Implication |
|---|---|---|---|---|---|---|
| DC-01 | IF-01 | Avro schema v2.1 in registry; Confluence page outdated | H | Schema registered; docs stale | Consumer relying on docs may miss fields | Add contract test CT-02; update Confluence |
| DC-02 | IF-02 | Postman collection from 2025-11; no OpenAPI | M | Endpoint exists; no formal spec | No schema lint/diff possible | Require OpenAPI 3.1 published before MVP |
| DC-03 | IF-03 | Interview with R. Chen 2026-04-15 | M | Pre-signed URLs generated ad hoc | TTL not documented; no revocation path | Define TTL ≤ 15 min; add revocation NFR |
| DC-04 | IF-04 | ARB minutes 2026-04-22 (A-01 spike) | L | Token lifetime unknown | Potential re-auth inside flows | Outcome of spike drives design |

## 5. Ownership Findings
| OW ID | IF ID | Provider | Consumer | Contract owner | Authority | Gap |
|---|---|---|---|---|---|---|
| OW-01 | IF-01 | T. Novak | R. Chen | T. Novak | Confirmed | None |
| OW-02 | IF-02 | S. Weber | R. Chen | S. Weber | Provisional | No named contract steward |
| OW-03 | IF-03 | R. Chen | R. Chen | R. Chen | Confirmed | Self-owned; needs 2nd reviewer |
| OW-04 | IF-04 | N. Abade | R. Chen | N. Abade | Provisional — ARB 2026-05-06 | SSO ratification pending |

## 6. Failure Modes
| FM ID | IF ID | Failure class | Detection | Handling | Residual | Required action |
|---|---|---|---|---|---|---|
| FM-01 | IF-01 | Poison event | Schema-registry deserialization error | Send to DLQ `dlq.policy.v2` | M | Alerting + weekly DLQ review (L. Ortiz, weekly) |
| FM-02 | IF-02 | Timeout | 5s timeout in ClaimsPortal | Retry 2x w/ backoff | M | Define NFR: CRM p95 ≤ 400 ms |
| FM-03 | IF-03 | URL expiry during upload | Client-side error | Re-request URL | L | Document in UX flow |
| FM-04 | IF-04 | Token mid-flow expiry | 401 from downstream | Prompt re-login | H | Pending A-01 spike outcome |
| FM-05 | IF-01 | Ordering skew | Missing event | — (no reorder today) | M | Kafka partition-key by policy_no; document ordering guarantee |

## 7. Security Obligations
| SEC ID | IF ID | Obligation | Control in place | Gap | Owner |
|---|---|---|---|---|---|
| SEC-01 | IF-01 | mTLS to Kafka | Yes (corporate CA) | None | R. Chen |
| SEC-02 | IF-02 | OAuth2 scope `customer.read` | Partially (wildcard scope in use) | Reduce to least privilege | S. Weber |
| SEC-03 | IF-03 | Document access audit log | No | Add audit event on URL issuance | R. Chen |
| SEC-04 | IF-04 | Token signature verification (RS256) | Yes | None | N. Abade |
| SEC-05 | All | PII minimization in logs | Partial (legal_name in some logs) | Hash/truncate in logs | Platform |

## 8. SLAs & SLOs
| SLA ID | IF ID | Dimension | Target | Source | Current | Breach |
|---|---|---|---|---|---|---|
| SLA-01 | IF-01 | Freshness | ≤ 5 min p95 | Monte Carlo | 2.8 min (2026-04-18) | Consumer backlog alarm |
| SLA-02 | IF-02 | Latency | p95 ≤ 400 ms | APM | 620 ms (2026-04-18) — breach | Escalate to S. Weber |
| SLA-03 | IF-03 | URL TTL | ≤ 15 min | Platform config | 60 min default — gap | Tighten config |
| SLA-04 | IF-04 | Availability | 99.95% monthly | IdP status page | 99.97% Mar 2026 | Page SRE if < 99.9% |

## 9. Findings Ledger
| Finding ID | Summary | Evidence | Implication | Decision | Owner | Target | Status |
|---|---|---|---|---|---|---|---|
| F-01 | CRM API exceeds latency target | DC-02, SLA-02 | NFR breach risk to FNOL flow | Tune CRM query + caching | S. Weber | 2026-05-15 | Open |
| F-02 | Pre-signed URL TTL too long | DC-03, SLA-03, SEC-03 | Security & compliance gap | Reduce TTL to 15 min + audit event | R. Chen | 2026-05-01 | Decided |
| F-03 | Schema docs stale | DC-01 | Onboarding risk for new consumers | Add CI contract test + auto-doc | R. Chen | 2026-05-08 | Open |
| F-04 | SSO token lifetime unknown | DC-04, FM-04 | MVP design risk | Pending A-01 spike | R. Chen | 2026-04-29 | Open |

## 10. Open Questions & Next Actions
| Ref ID | Type | Description | Owner | Due | Routing |
|---|---|---|---|---|---|
| Q-01 | open question | Does PAS guarantee ordering per policy_no, or only per partition? | T. Novak | 2026-04-29 | Integration forum |
| Q-02 | open question | Is regulated document retention in scope for MVP? | N. Abade | 2026-05-02 | Compliance review sync |
| A-01 | action | Spike IdP token lifetime & refresh behavior | R. Chen | 2026-04-29 | Arch Decision Log |
| A-02 | action | Publish OpenAPI 3.1 for CRM customer endpoint | S. Weber | 2026-05-08 | API catalog |
| A-03 | action | Reduce pre-signed URL TTL to 15 min + audit event | R. Chen | 2026-05-01 | Platform backlog |

## 11. Sign-Off
| Role | Name | Decision | Date |
|---|---|---|---|
| Integration architect | T. Novak | Conditional (post A-01) | 2026-04-22 |
| Provider owner PAS | T. Novak | Approved | 2026-04-22 |
| Provider owner CRM | S. Weber | Conditional (pending F-01) | 2026-04-22 |
| Consumer owner ClaimsPortal | R. Chen | Approved | 2026-04-22 |
| Security | N. Abade | Conditional (ARB 2026-05-06) | 2026-04-22 |
````
