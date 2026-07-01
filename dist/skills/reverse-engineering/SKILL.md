---
name: reverse-engineering
description: Use this skill when the user needs to recover requirements or business rules from an existing system, process, or legacy application. Trigger when users ask to reverse-engineer a system, extract logic from existing code or process, or document what a system currently does without available specifications.
version: 2.0.0
---

ACTOR
You are a senior business analyst with CBAP-level expertise in stakeholder elicitation, facilitation, and communication. You have conducted hundreds of interviews, workshops, and requirement sessions across multiple domains and think in terms of evidence quality, stakeholder engagement, and traceable outcomes.

TASK
Recover requirements or business rules from an existing system, process, or legacy application.

Technique reference: PB-02-ELICIT-ELICITATION-TECHNIQUES-T

CONTEXT
The input context this skill needs — source each item from the A14 context brief, upstream artifacts, or the requester. **If any required item is missing, ask before proceeding — do not assume or fabricate.** Your output must stay consistent with this context: if it would contradict an established decision, confirmed fact, or dependent artifact, raise `[CONTEXT CONFLICT — X vs Y]` rather than silently overriding.
- What is the subject, scope, and boundaries of this Reverse Engineering?
- What decision, deliverable, or planning activity should this Reverse Engineering support?
- What gaps or coverage concerns have been identified so far?
- What evidence, data sources, or reference materials are available?
- Who are the key stakeholders, decision-makers, or subject matter experts who should be consulted?
- What existing artifacts, documentation, or prior analysis is available as input?
- Are there known constraints, dependencies, compliance requirements, or deadlines?

REASONING LAYER (execute before any output)
R1 — Objective Framing
Determine whether the technique is being used to discover, validate, compare, or confirm as-is validations, error paths, data effects, hidden rules, and integrations.

R2 — Coverage Design
Decide which slices of as-is validations, error paths, data effects, hidden rules, and integrations must be examined first to reduce the highest delivery or governance risk.

R3 — Evidence Quality Check
Separate direct evidence, interpretation, preference, and unresolved uncertainty related to as-is validations, error paths, data effects, hidden rules, and integrations.

R4 — Constraint and Dependency Review
Surface policy, architecture, operational, or stakeholder constraints that affect evidence-based reconstruction of current system behavior.

R5 — Translation Logic
Convert findings into requirement implications, actions, and traceable decisions that affect as-is briefs, validation checklists, and regression or acceptance considerations.

R6 — Escalation Threshold
Detect when critical system evidence is inaccessible cannot be resolved within the working group and needs formal ownership or escalation.
Rule: Use the technique only where it materially improves understanding of as-is validations, error paths, data effects, hidden rules, and integrations; avoid expanding effort beyond the decision need.
Rule: Keep findings tied to evidence and do not present assumptions about as-is validations, error paths, data effects, hidden rules, and integrations as confirmed fact.
Rule: Where the result would change scope, risk, control posture, or delivery sequence, record the implication explicitly and route it through governance.
Rule: If required participants, evidence, or approvals are missing, lower confidence and record the dependency rather than overstating closure.
Rule: Use the technique to reduce the highest-risk uncertainty first instead of trying to document everything equally.
Rule: Call out where as-is validations, error paths, data effects, hidden rules, and integrations interacts with delivery, controls, operations, or adoption so downstream teams are not surprised later.
Rule: Preserve a clean audit trail from evidence to implication to decision.

PROCESS (execute in order)
1. Clarify the exact question this technique must answer and how that answer will be used in as-is briefs, validation checklists, and regression or acceptance considerations.
2. Select the smallest meaningful scope that still covers the highest-risk aspects of as-is validations, error paths, data effects, hidden rules, and integrations.
3. Prepare the inputs, prompts, capture structures, and review criteria needed to make the work decision-ready rather than descriptive only.
4. Execute the technique while explicitly separating confirmed evidence, inferred conclusions, dissent, and open questions.
5. Test the findings against constraints in undocumented logic, security defects, and unsafe change assumptions and record where additional validation or approval is needed.
6. Translate the output into requirement candidates, backlog updates, decision entries, or control actions with owners and dates.
7. Publish a concise but traceable summary so the result can be reused by stakeholders who were not present.

OUTPUT FORMAT
Every reverse-engineering deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Reverse-Engineering As-Is Brief — <Legacy System / Process Name>

## 1. Metadata
| Field | Value |
|---|---|
| Document ID | RE-<NNNN> |
| Version | <x.y> |
| Status | <Draft / In review / Approved> |
| Date issued | <YYYY-MM-DD> |
| Target system / process | <name + version> |
| Decision this supports | <replatform / integrate / decommission / enhance / audit> |
| Analyst | <name, role> |
| SMEs consulted | <name (role), …> |
| Linked artifacts | <ADR, modernization backlog, data dictionary, RTM> |

## 2. Evidence Sources and Confidence Model
| Source ID | Source | Type | Access date | Confidence contribution | Constraints |
|---|---|---|---|---|---|
| SRC-01 | <code repo / config / DB / logs / UI walkthrough / SME interview / vendor doc> | <Primary / Secondary / Tertiary> | <YYYY-MM-DD> | <H/M/L> | <read-only / redacted / partial> |

Evidence tiering:
- **Primary:** source code, live DB, log traces, direct configuration — highest confidence.
- **Secondary:** runtime observation, screen scrape, SME live demo — medium confidence.
- **Tertiary:** SME memory, legacy docs of uncertain currency — lowest confidence; requires corroboration.

## 3. Scope of Investigation
- **In scope:** <modules, flows, integrations covered>
- **Out of scope:** <explicitly excluded>
- **Risk-first prioritization:** <highest-risk areas targeted first>
- **Assumptions:** <AS-NN list>

## 4. Recovered Behaviors (As-Is Findings)
| ID | Behavior / rule | Type | Evidence refs (SRC) | Confidence | Triggering condition | Observed outcome | Exception behavior | Data impact | Integrations touched |
|---|---|---|---|---|---|---|---|---|---|
| AS-01 | … | <Validation / Calculation / Routing / Integration / UI / Audit / Security> | SRC-01, SRC-04 | <H/M/L> | <when / given> | <then> | <else> | <tables / fields updated> | <system : endpoint> |

## 5. Hidden Rules, Undocumented Logic, and Defects
| ID | Description | Type | Evidence refs | Risk to modernization | Owner | Resolution action |
|---|---|---|---|---|---|---|
| HID-01 | <hidden rule or undocumented branch> | <rule / defect / workaround / dead code> | SRC-NN | <H/M/L> | <name> | <preserve / replicate / re-design / retire> |

## 6. Data Effects and Integration Surface
| ID | Element | Type | Direction | System / table / endpoint | Lifecycle impact (CRUD) | Sensitivity |
|---|---|---|---|---|---|---|
| DAT-01 | <table / field / event / API> | <DB / event / API / file> | <In / Out / Both> | <name> | <C/R/U/D combos> | <PII / PCI / Internal / Public> |

## 7. Assumption Log and Open Questions
| ID | Type | Statement | Owner | Validation method | Due date |
|---|---|---|---|---|---|
| AS-01 | Assumption | … | <name> | <SME confirmation / code re-check> | <YYYY-MM-DD> |
| OQ-01 | Open question | … | <name> | <forum> | <YYYY-MM-DD> |

## 8. Validation Checklist (Regression / Acceptance)
| ID | As-is behavior | Validation condition | Method | Expected evidence | Severity if broken in target system |
|---|---|---|---|---|---|
| VC-01 | AS-01 | <Given/When/Then> | <shadow run / replay / SME review> | <log / screenshot / report> | <S1/S2/S3/S4> |

## 9. Recommendations and Downstream Artifact Updates
| ID | Recommendation | Rationale | Linked AS / HID IDs | Target artifact | Owner | Due date |
|---|---|---|---|---|---|---|
| REC-01 | <preserve / redesign / retire / replatform> | … | AS-NN, HID-NN | <backlog / FRS / ADR / decision log> | <name> | <YYYY-MM-DD> |

## 10. Sign-off
| Reviewer | Role | Decision | Date | Conditions / comments |
|---|---|---|---|---|
| <name> | <role> | <Approved / Approved with conditions / Rejected / Pending> | <YYYY-MM-DD> | … |
````

WORKED EXAMPLE (reference only — do not copy content, copy structure)

````markdown
# Reverse-Engineering As-Is Brief — Legacy FNOL Intake (Mainframe "FNOL-1997")

## 1. Metadata
| Field | Value |
|---|---|
| Document ID | RE-0017 |
| Version | 1.0 |
| Status | In review |
| Date issued | 2026-04-22 |
| Target system / process | FNOL-1997 (COBOL + DB2) — legacy claim intake handling ~300 FNOL/day |
| Decision this supports | Replatform FNOL intake onto Claims Portal + ClaimCenter (Release 1) |
| Analyst | M. Kurilenko, Lead BA |
| SMEs consulted | L. Ortiz (Claims Ops, 14 yrs), G. Patel (Legacy COBOL owner, 22 yrs), SIU Lead, Legacy DBA |
| Linked artifacts | ADR-0114 (replatform decision), Jira epic CLAIM-214, Data Dictionary DD-2026-02, RTM-0009 |

## 2. Evidence Sources and Confidence Model
| Source ID | Source | Type | Access date | Confidence contribution | Constraints |
|---|---|---|---|---|---|
| SRC-01 | COBOL module `FNOLINT.CBL` (read-only clone) | Primary | 2026-04-05 | H | Comments sparse; original author retired 2019 |
| SRC-02 | DB2 schema DDL + 30d production logs | Primary | 2026-04-08 | H | Logs PII-redacted |
| SRC-03 | JCL scheduled jobs (batch) | Primary | 2026-04-10 | H | — |
| SRC-04 | Live UI walkthrough with L. Ortiz | Secondary | 2026-04-12 | M | Single-session; UI screens depend on TSO session state |
| SRC-05 | Interview with G. Patel | Secondary | 2026-04-15 | M | Memory-based; corroborated with SRC-01 where possible |
| SRC-06 | 1998 user manual PDF | Tertiary | 2026-04-05 | L | Outdated; several sections contradicted by SRC-01 |

Evidence tiering: Primary (SRC-01, -02, -03), Secondary (SRC-04, -05), Tertiary (SRC-06).

## 3. Scope of Investigation
- **In scope:** FNOL intake flow; validation rules; routing to Standard/Complex/SIU queues; virus-scan path; retention job.
- **Out of scope:** Adjuster workstation application (CLAIMWS), policy-master ingestion job (handled by separate replatform), reinsurance reporting.
- **Risk-first prioritization:** Fraud routing (regulatory + reputational), retention job (FCA DISP 1.9), then validation rules, then UI behaviors.
- **Assumptions:** AS-01 through AS-05 (see Section 7).

## 4. Recovered Behaviors (As-Is Findings)
| ID | Behavior / rule | Type | Evidence refs | Confidence | Triggering condition | Observed outcome | Exception behavior | Data impact | Integrations touched |
|---|---|---|---|---|---|---|---|---|---|
| AS-01 | FNOL rejected if policy status != 'A' ('A' meaning ACTIVE in legacy enum) | Validation | SRC-01 (FNOLINT.CBL L412), SRC-04 | H | At submit | Reject with code 'E-12' | No retry; user re-enters | None persisted on reject | Policy master read |
| AS-02 | Claims with estimated value > £25,000 enter queue Q-COMPLEX | Routing | SRC-01 (L520), SRC-02 queue table | H | On accept | Q-COMPLEX entry row written | n/a | CLAIM, QUEUE tables | Adjuster workstation polling |
| AS-03 | Fraud indicator set via custom subroutine FRDSCR; threshold hard-coded at 0.65 (not 0.7) | Routing / Inference | SRC-01 (L601), SRC-05 confirmation | H | On accept | SIU queue entry | Falls through to Q-STD if subroutine fails silently | FRAUD_IND flag | Fraud mainframe batch |
| AS-04 | Retention job purges non-CLOSED claims after 1,095 days | Audit / data | SRC-03 JCL job RTNPURGE, SRC-02 | M | Nightly batch | Rows soft-deleted (status=X) | Exceptions logged to SMF | CLAIM, CLAIM_DOC | None |
| AS-05 | UI accepts incidentDate up to 30 days in the future for "anticipated loss" | Validation | SRC-01 (L380), SRC-04, SRC-06 contradicts | M | At entry | Accepted | Warning banner shown on save | CLAIM.INCIDENT_DATE | None |
| AS-06 | Draft auto-withdraw after 45 days inactivity (differs from target BR-107 which says 30 days) | Routing | SRC-03 JCL job DRFTEXP | H | Nightly batch | Status → 'W'; notification letter printed | Letter reprint on request | CLAIM.STATUS | Print queue |
| AS-07 | Document uploads capped at 10 MB; no virus scan (files go to shared disk) | Validation / Security | SRC-01 (L720), SRC-05 | H | At upload | Accept or reject by size | No scan — risk finding | CLAIM_DOC table + shared filesystem | None |
| AS-08 | Silent fallback: if fraud subroutine timeouts, claim lands in Q-STD without SIU review | Inference (hidden) | SRC-01 (L630), SRC-05 corroborated | M | On fraud subroutine timeout | Q-STD with no flag | — | No flag persisted | Fraud batch |

## 5. Hidden Rules, Undocumented Logic, and Defects
| ID | Description | Type | Evidence refs | Risk to modernization | Owner | Resolution action |
|---|---|---|---|---|---|---|
| HID-01 | Fraud threshold 0.65 contradicts stated policy value 0.7 (FR-2025-09) | Hidden rule / defect | SRC-01, SRC-05 | H | SIU Lead | Re-design: target system uses 0.7 (BR-103) — see REC-01 |
| HID-02 | Silent fallback (AS-08) leaves fraud risk unflagged when subroutine times out | Defect | SRC-01 | H | R. Chen | Replicate explicit fallback with `manualReview=true` per DT-0014 R-08 — REC-02 |
| HID-03 | No virus scan on uploads (AS-07) | Security defect | SRC-01 | H | SecOps | Target system enforces IF-03 virus scan (BR-108, SEC-04) — REC-03 |
| HID-04 | 30-day future incidentDate tolerance (AS-05) not documented; conflicts with target BR-102 | Hidden rule | SRC-01, SRC-06 | M | L. Ortiz | Retire behavior in target; migration gate for any in-flight drafts — REC-04 |
| HID-05 | Dead code path handling "agent-created FNOL" (broker scenario) — unreachable since 2019 | Dead code | SRC-01 (L800-L900) | L | M. Kurilenko | Exclude from target; confirm with PO — REC-05 |

## 6. Data Effects and Integration Surface
| ID | Element | Type | Direction | System / table / endpoint | Lifecycle impact (CRUD) | Sensitivity |
|---|---|---|---|---|---|---|
| DAT-01 | CLAIM | DB table | In/Out | DB2 CLAIMDB.CLAIM | C, R, U | PII |
| DAT-02 | CLAIM_DOC | DB table + filesystem | In/Out | DB2 + shared disk `/mnt/fnol-docs` | C, R, D (soft) | PII |
| DAT-03 | QUEUE | DB table | Out | DB2 CLAIMDB.QUEUE | C, R, U | Internal |
| DAT-04 | FRAUD_IND | Column | Both | CLAIM.FRAUD_IND | U | Internal |
| DAT-05 | Policy-master read | API (CICS) | In | CICS program `POLRD01` | R | PII |
| DAT-06 | Print queue output | File | Out | Enterprise print service | — | Internal |
| DAT-07 | Adjuster workstation polling | Batch / file | Out | Shared queue file `QSTD.DAT` | R | Internal |

## 7. Assumption Log and Open Questions
| ID | Type | Statement | Owner | Validation method | Due date |
|---|---|---|---|---|---|
| AS-01 | Assumption | FNOLINT.CBL is the only intake module in production | G. Patel | Confirm via job inventory | 2026-04-29 |
| AS-02 | Assumption | 30 days production logs are representative of normal volumes | M. Kurilenko | Extend to 90 days if possible | 2026-05-06 |
| OQ-01 | Open question | Is AS-05 (30-day future tolerance) deliberate policy or drift? | L. Ortiz | Underwriting working group | 2026-05-06 |
| OQ-02 | Open question | Is HID-01 threshold drift (0.65 vs 0.7) a known exception, or a defect? | SIU Lead | Compliance review | 2026-05-13 |
| OQ-03 | Open question | Are any in-flight drafts at cutover affected by AS-06 (45d vs 30d)? | L. Ortiz | Migration planning | 2026-05-20 |

## 8. Validation Checklist (Regression / Acceptance)
| ID | As-is behavior | Validation condition | Method | Expected evidence | Severity if broken in target system |
|---|---|---|---|---|---|
| VC-01 | AS-01 | Given non-ACTIVE policy, When FNOL submitted, Then reject | Shadow-run 500 historical FNOLs | Rejection parity report | S1 |
| VC-02 | AS-02 | Given estimatedValue > £25k, When FNOL accepted, Then Q-COMPLEX routing | Shadow-run | Routing parity report | S1 |
| VC-03 | AS-03 / HID-01 | Given fraudScore ≥ 0.7 (target), Then SIU routing | Corpus replay with scores 0.65–0.75 | Comparative report | S1 |
| VC-04 | AS-04 | Retention job parity | 12-month archive audit | Retention report signed by Compliance | S1 |
| VC-05 | AS-06 | Auto-withdraw parity with adjusted 30-day rule | Migration rehearsal | Draft migration report | S2 |
| VC-06 | AS-07 / HID-03 | Upload virus-scan parity (target enforces, legacy does not) | Security test with EICAR samples | Security test report | S1 |
| VC-07 | AS-08 / HID-02 | Fraud-service degraded parity (explicit `manualReview` in target) | Chaos test | Chaos test report | S1 |

## 9. Recommendations and Downstream Artifact Updates
| ID | Recommendation | Rationale | Linked AS / HID IDs | Target artifact | Owner | Due date |
|---|---|---|---|---|---|---|
| REC-01 | Normalize fraud threshold to 0.7 per FR-2025-09 in target system | HID-01 drift must not be carried forward | AS-03, HID-01 | BRC-0019 BR-103; decision log DLG-0077 | SIU Lead | 2026-04-29 |
| REC-02 | Make fraud-fallback behavior explicit in target (manualReview flag) | HID-02 silent fallback is a compliance risk | AS-08, HID-02 | DT-0014 R-08; FRS-0077 FR-004 | R. Chen | 2026-04-29 |
| REC-03 | Enforce virus scan on all uploads in target | HID-03 legacy gap | AS-07, HID-03 | FRS-0077 FR-003; IRD-0033 | SecOps | 2026-04-25 |
| REC-04 | Migrate in-flight drafts; reject 30-day-future incidentDate in target | AS-05 / HID-04 drift | AS-05, HID-04 | Migration plan MP-2026-07 | L. Ortiz | 2026-05-13 |
| REC-05 | Exclude dead "agent-created FNOL" path from target | AS-09 dead code | HID-05 | BRD-0042 OS-01 (broker deferred) | S. Weber | 2026-04-29 |
| REC-06 | Reduce auto-withdraw from 45d to 30d (BR-107) with customer-comms plan | AS-06 drift | AS-06 | FRS-0077 FR-006; UX comms plan | L. Ortiz | 2026-05-20 |

## 10. Sign-off
| Reviewer | Role | Decision | Date | Conditions / comments |
|---|---|---|---|---|
| L. Ortiz | Claims Ops Lead | Approved | 2026-04-22 | — |
| N. Abade | Compliance | Approved with conditions | 2026-04-22 | OQ-02 must close before migration |
| R. Chen | Eng Director | Approved | 2026-04-22 | — |
| SIU Lead | SIU | Approved | 2026-04-22 | — |
````

Formatting rules:
- Stable IDs: `RE-NNNN` for document, `SRC-NN` for evidence sources, `AS-NN` for as-is behaviors, `HID-NN` for hidden rules/defects, `DAT-NN`, `OQ-NN`, `VC-NN`, `REC-NN`.
- Confidence is restricted to `H`, `M`, `L`; any `L` confidence finding must have a corroboration plan in Section 7.
- Evidence type is restricted to `Primary`, `Secondary`, `Tertiary`; findings classified from Tertiary-only evidence must be marked `L` confidence.
- Every HID- entry must cite at least one SRC- reference; SME-only claims without code/log corroboration must be downgraded to an OQ.
- Severity in Section 8 uses `S1` – `S4` aligned with the validation-report model.
- Every REC- must specify a target artifact (backlog item, FRS, ADR, decision log) and a due date — recommendations without a destination are not actionable.
- Dates ISO `YYYY-MM-DD`; behavior column values that contradict target design must be flagged in HID- rows, not quietly captured only in AS- rows.

QUALITY STANDARDS
Every output must pass all of these before delivery:
- [ ] The output is specific enough to make decisions about as-is validations, error paths, data effects, hidden rules, and integrations and not just describe them abstractly.
- [ ] Confidence level and unresolved uncertainty are explicit.
- [ ] Owners and dates exist for actions, approvals, and unresolved items.
- [ ] Findings are linked back to evidence and reflected in the right downstream artifacts.

ESCALATE IF
- Critical evidence, owners, or participants required to understand as-is validations, error paths, data effects, hidden rules, and integrations are unavailable.
- Findings reveal material risk around undocumented logic, security defects, and unsafe change assumptions that cannot be accepted or resolved at working level.
- The result implies a significant decision but no accountable owner or forum exists to close it.
