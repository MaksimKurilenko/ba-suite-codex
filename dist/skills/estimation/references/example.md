# Estimation Worksheet — Worked Example (reference only)

````markdown
# Estimation Worksheet — BA Discovery Phase: Aster Health Patient Portal Replacement

## 1. Estimation Metadata
| Field | Value |
|---|---|
| Estimate date | 2026-06-23 |
| Author / facilitator | M. Kurilenko, Senior BA |
| What is estimated | BA effort for discovery phase — Patient Portal Replacement initiative |
| Decision supported | Budget approval gate: go/no-go on Phase 1 funding ($420k total programme) |
| Estimation method | Three-point PERT, cross-checked against analogous project (Aster EHR Discovery 2024) |
| Method rationale | Sufficient analogous data exists for most units; PERT applied to surface range and manage uncertainty in stakeholder-availability unknowns |
| Estimator(s) / source(s) | M. Kurilenko (BA lead, direct estimate); P. Haas (Tech lead, integration unit); analogous project: Aster EHR Discovery 2024 (internal project log) |
| Confidence level target | Budgetary ±20% |
| Version / status | v0.2 draft for sponsor review |
| Review date | 2026-06-30 — sponsor sign-off meeting |

## 2. Executive Summary
- **Total estimated effort (range):** 47–84 BA days
- **PERT weighted average (if applicable):** 61 BA days
- **Contingency (total):** 9 BA days
- **Estimate including contingency:** 70 BA days
- **Overall confidence:** Medium
- **Open [NEEDS INPUT] items:** 1 — see Section 5 (EST-04: compliance review scope not confirmed)
- **Key assumptions:** Team has 1.0 FTE BA available; stakeholders commit to 2–3h/week for interviews and reviews (EST-01 through EST-05)
- **Decisions requested:** Confirm regulatory/compliance scope (EST-04) before finalising; confirm stakeholder availability for workshops (EST-02)

## 3. Work Breakdown and Estimates
| EST ID | Work unit | Basis | Optimistic | Likely | Pessimistic | PERT Avg | Unit | Confidence | Source |
|---|---|---|---|---|---|---|---|---|---|
| EST-01 | Stakeholder identification and RACI | Analogous: Aster EHR Discovery 2024 (same org, similar stakeholder landscape) | 3 | 4 | 6 | 4.2 | BA days | High | M. Kurilenko; Aster EHR Discovery 2024 project log |
| EST-02 | Stakeholder interviews (12 interviews × ~0.5 day prep + 0.5 day conduct + 0.5 day write-up) | Expert judgment; 12 stakeholders confirmed in scope per sponsor email 2026-06-20 | 12 | 18 | 24 | 18.0 | BA days | Medium | M. Kurilenko; stakeholder count confirmed by J. Park (Sponsor) |
| EST-03 | Current-state process mapping (AS-IS, 4 workflows) | Analogous: Aster EHR Discovery 2024 — 4 workflows mapped in 8 days by same BA | 6 | 8 | 14 | 8.7 | BA days | High | M. Kurilenko; Aster EHR Discovery 2024 project log |
| EST-04 | Regulatory and compliance requirements review | [NEEDS INPUT] — scope of compliance obligations (HIPAA only vs. additional state regulations) not yet confirmed by Legal | [NEEDS INPUT] | [NEEDS INPUT] | [NEEDS INPUT] | [NEEDS INPUT] | BA days | [NEEDS INPUT] | [NEEDS INPUT] — see Section 5 |
| EST-05 | Discovery report and recommendations (BRD outline + options paper) | Analogous: Aster EHR Discovery 2024 — 7 days for equivalent deliverable | 5 | 7 | 12 | 7.5 | BA days | High | M. Kurilenko; Aster EHR Discovery 2024 project log |
| EST-06 | Workshop facilitation (2 × half-day requirements workshops) | Expert judgment by M. Kurilenko; P. Haas confirmed tech input available | 4 | 6 | 10 | 6.3 | BA days | Medium | M. Kurilenko; P. Haas confirmed availability |
| EST-07 | Project management and coordination overhead (status reports, calls, admin) | Analogous: 15% of BA effort in Aster EHR Discovery 2024 | 3 | 5 | 8 | 5.2 | BA days | Medium | M. Kurilenko; Aster EHR Discovery 2024 project log |

_Note: EST-04 Source = `[NEEDS INPUT]` — the agent has not guessed at a compliance review duration. See Section 5 for follow-up actions._

## 4. Assumptions
| EST ID | Assumption | Impact if wrong | Owner to confirm |
|---|---|---|---|
| EST-01 | Stakeholder landscape similar in size and complexity to Aster EHR Discovery 2024 | +2–4 days if additional business units are in scope | J. Park (Sponsor) |
| EST-02 | All 12 stakeholders are available within a 4-week interview window | +4–8 days if scheduling slips to 6+ weeks; risk of pessimistic scenario | J. Park; individual stakeholder managers |
| EST-03 | Existing process documentation is partially available; not starting from zero | +4–6 days if no prior documentation exists | L. Ortiz (Operations) |
| EST-04 | Compliance scope is HIPAA only — not confirmed | See EST-04 in Open Items | N. Abade (Legal/Compliance) |
| EST-05 | BRD outline only (not full BRD) is in scope for discovery phase | +5–10 days if full BRD is expected at discovery gate | J. Park (Sponsor) |
| EST-06 | Both workshops are virtual; in-person would add travel and setup time | +1–2 days per workshop if in-person | Programme Ops |
| EST-07 | BA is the only PMO contributor — no dedicated PM for discovery phase | If PM is added, BA overhead drops to ~10% of effort | J. Park (Sponsor) |

## 5. Open [NEEDS INPUT] Items
| EST ID | What is missing | Who can provide it | Priority | Target date |
|---|---|---|---|---|
| EST-04 | Compliance review scope: HIPAA only, or does state regulation (NY SHIELD Act, 42 CFR Part 2) apply? Duration estimate cannot be produced without knowing the regulatory footprint. | N. Abade (Legal / Compliance) | High | 2026-06-27 |

## 6. Contingency and Rationale
| Contingency item | Covers | Basis | Value | Unit |
|---|---|---|---|---|
| Stakeholder availability slippage | Risk: 30% probability that 3+ stakeholders reschedule, extending interview phase by 1–2 weeks (EST-02) | Probability × additional coordination effort; analogous project experienced 1.5-week slip | 5 | BA days |
| Scope clarification iterations | Risk: sponsor requests revised options paper after initial draft due to unclear decision criteria (EST-05) | Expert judgment; occurred in 2 of last 4 analogous discovery phases | 4 | BA days |

## 7. Totals
| Element | Value | Unit |
|---|---|---|
| Base estimate (sum of likely — excluding EST-04) | 48 | BA days |
| PERT weighted total (excluding EST-04) | 49.9 | BA days |
| Contingency total | 9 | BA days |
| **Estimate including contingency (excl. EST-04)** | **~59** | **BA days** |
| Optimistic total (excluding EST-04, without contingency) | 33 | BA days |
| Pessimistic total (excluding EST-04, without contingency) | 74 | BA days |

_Total will increase once EST-04 (compliance review) is sourced. Current range of 47–84 days and PERT average of 61 days exclude EST-04._

## 8. Review and Sign-Off
- **Reviewers:** J. Park (Sponsor), N. Abade (Compliance), P. Haas (Tech Lead)
- **Approval forum:** Discovery Phase kick-off gate meeting
- **Approval date:** TBC — 2026-06-30
- **Next review trigger:** EST-04 confirmed by N. Abade (target 2026-06-27); or scope change to stakeholder list
````
