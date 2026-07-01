# Persona Set — Worked Example (reference only)

````markdown
# Persona Set — Claims Portal Phase-2 (Broker Self-Service)

## 1. Metadata
| Field | Value |
|---|---|
| Initiative | Claims Portal Phase-2 |
| Persona set version | 1.0.0 |
| Effective date | 2026-04-22 |
| Next review | 2026-10-22 |
| Owner | M. Kurilenko (Lead BA) |
| Purpose | Scoping + backlog framing + adoption measurement |
| Evidence base | 8 broker interviews, 3 ops ride-alongs, portal analytics Q1 (12k sessions), 2 SME sessions |
| Segmentation logic | Goals + context of use + permissions (not demographics) |

## 2. Persona Index
| ID | Persona name | One-line identity | Primary role / context | Evidence level | Notes |
|---|---|---|---|---|---|
| PERS-01 | Fleet Broker Frieda | High-volume corporate fleet broker | Broker office, 10+ claims/day | H | 4 interviews + analytics |
| PERS-02 | Retail Broker Rafael | Low-volume retail broker, multi-carrier | Solo office, <2 claims/week | H | 3 interviews |
| PERS-03 | Claims Ops Clara | Internal claims handler triaging broker submissions | Call center, queue-driven | H | 3 ride-alongs + SME |
| PERS-04 | Compliance Carla | Internal compliance reviewer auditing broker-submitted docs | Sampling-based audit | M | 1 SME session; assumption on review frequency |

## 3. Persona Profiles

### PERS-01 — Fleet Broker Frieda
| Attribute | Value |
|---|---|
| Role / context | Corporate fleet account manager; works in broker desktop app, needs claim status across 200+ vehicles daily |
| Goals | Submit FNOL in <3 minutes; track claim status without calling; upload supporting docs in batch; keep fleet manager informed |
| Pain points | Current portal requires policy number per-claim; no batch upload; phone calls to ops for status; broker must re-enter data already in CRM |
| Operational constraints | Time-boxed (account reviews every Friday); desktop-only; broker firm IT blocks non-SSO logins |
| Incentives & drivers | SLA commitments to corporate clients; broker commission tied to renewal retention |
| Success indicators | FNOL submission <3 min; >80% claims self-served without call; monthly status report auto-generated |
| Non-goals / anti-patterns | Not a claims investigator; does not adjudicate |
| Evidence basis | 4 interviews, analytics segment (top 20% by volume = 18% of sessions, 41% of claims) |
| Assumptions to validate | Batch upload will be adopted (assumption L — plan A/B in pilot by 2026-07-01) |

### PERS-02 — Retail Broker Rafael
| Attribute | Value |
|---|---|
| Role / context | Solo-office multi-carrier broker; one or two claims per week |
| Goals | Easy occasional-use portal; guided FNOL; minimal training |
| Pain points | Forgets portal password between claims; current UI assumes frequent use; too many required fields for simple retail claims |
| Operational constraints | Variable device (desktop + tablet); no IT support |
| Incentives & drivers | Client goodwill; time per claim directly impacts margin |
| Success indicators | Can complete FNOL after 6-month gap without training; <10 min total |
| Non-goals / anti-patterns | Does not need batch operations; does not need fleet views |
| Evidence basis | 3 interviews |
| Assumptions to validate | Password friction is the top abandonment cause (M — analytics confirmation pending) |

### PERS-03 — Claims Ops Clara
| Attribute | Value |
|---|---|
| Role / context | Internal handler triaging broker submissions in ops queue |
| Goals | Clean, complete submissions that don't need phone follow-up; quick duplicate detection; clear audit trail |
| Pain points | Incomplete broker submissions; duplicates within 10-min window; missing policy context |
| Operational constraints | Queue SLA 15 min/claim; shift-based schedule |
| Incentives & drivers | Queue throughput; quality scoring |
| Success indicators | Broker-submitted claims with >95% completeness; duplicate rate <2% |
| Non-goals / anti-patterns | Does not interact with broker app; receives output only |
| Evidence basis | 3 ride-alongs + SME L. Ortiz |
| Assumptions to validate | None — H evidence |

### PERS-04 — Compliance Carla
| Attribute | Value |
|---|---|
| Role / context | Sampling auditor of broker-submitted documents |
| Goals | Retrievable audit trail; evidence of consent and chain of custody on uploaded docs |
| Pain points | Inconsistent doc metadata; unclear retention policy |
| Operational constraints | Quarterly audit cycle; regulated retention rules |
| Incentives & drivers | Clean audit outcomes; regulator relationship |
| Success indicators | Zero audit findings on broker-doc metadata; retention policy enforced automatically |
| Non-goals / anti-patterns | Not involved in operational claim handling |
| Evidence basis | 1 SME session (N. Abade); assumed cycle frequency |
| Assumptions to validate | Sampling rate at 5% (M — confirm with Compliance) |

## 4. Persona-to-Scenario / Journey Mapping
| ID | Scenario or journey | Personas involved | Primary decision this drives | Linked backlog / BRD |
|---|---|---|---|---|
| SC-01 | High-volume FNOL submission | PERS-01, PERS-03 | MVP includes batch upload | Jira epic CLAIMS-BROKER-FNOL |
| SC-02 | Occasional FNOL by retail broker | PERS-02, PERS-03 | MVP includes guided wizard | Jira epic CLAIMS-BROKER-FNOL |
| SC-03 | Audit of broker-submitted documents | PERS-04 | Retention + metadata requirements | BRD section 7 (Compliance) |
| SC-04 | Status tracking for corporate fleet | PERS-01 | Status API + subscription | Jira epic CLAIMS-BROKER-STATUS |

## 5. Conflict and Prioritization
| ID | Conflict | Personas involved | Trade-off | Decision principle | Decided by | Status |
|---|---|---|---|---|---|---|
| CF-01 | Frieda wants minimal required fields; Clara needs completeness | PERS-01, PERS-03 | Broker speed vs ops quality | Require only fields that prevent rework; use progressive disclosure | S. Weber | Agreed |
| CF-02 | Rafael wants simple UI; Carla needs full audit metadata | PERS-02, PERS-04 | Simplicity vs compliance | Regulated fields mandatory but auto-populated where possible | N. Abade + S. Weber | Agreed |
| CF-03 | Batch upload (PERS-01) vs backend duplicate detection capacity | PERS-01, PERS-03 | Scale vs ops load | Phase batch upload after duplicate detection upgrade | S. Weber | Open — depends on arch spike |

## 6. Evidence Gaps and Validation Plan
| ID | Persona (PERS-XX) | Gap | Validation method | Owner | Due date |
|---|---|---|---|---|---|
| EV-01 | PERS-04 | Only one SME source; no auditor interview | Interview 2 compliance auditors | N. Abade | 2026-05-20 |
| EV-02 | PERS-01 | Batch upload adoption assumption | Pilot A/B with 5 fleet brokers | S. Weber | 2026-07-01 |
| EV-03 | PERS-02 | Password abandonment hypothesis | Analytics segmentation | J. Patel | 2026-05-13 |

## 7. Adoption and Success Measurement
| ID | Persona (PERS-XX) | Adoption signal | Target | Measurement source | Review cadence |
|---|---|---|---|---|---|
| AD-01 | PERS-01 | Self-service claim rate | >= 70% of fleet claims | Portal analytics | Monthly |
| AD-02 | PERS-02 | Completion rate after 90-day gap | >= 80% | Portal analytics | Quarterly |
| AD-03 | PERS-03 | Broker-submission completeness | >= 95% | Ops QA sampling | Bi-weekly |
| AD-04 | PERS-04 | Audit findings on broker docs | 0 findings | Compliance audit report | Per audit cycle |

## 8. Distribution and Maintenance
- **Distribution:** Claims Program team + Product + Design + Compliance + Brokers Advisory Group
- **Refresh trigger:** Major usage shift in analytics, new research round, or >6 months since last update
- **Refresh owner:** M. Kurilenko (Lead BA)
````
