# RAID Log — Worked Example (reference only)

```markdown
# RAID Log — CoreBanking Migration to CloudCore Platform

## 1. Metadata
| Field | Value |
|---|---|
| Project | CoreBanking Migration — Phase 1 (Current Accounts & Savings) |
| Last updated | 2026-06-26 |
| Updated by | M. Kurilenko, Senior BA |
| Register version | v1.2 update — added R-02, I-02 from sprint review 2026-06-25 |

## 2. Risks
| R-ID | Description | Prob (1–5) | Impact (1–5) | Score (P×I) | Owner | Mitigation / next action | Status |
|---|---|---|---|---|---|---|---|
| R-01 | Regulatory sign-off from Prudential Authority may not arrive before cutover window (2026-09-01), forcing a 6-week delay and additional parallel-run costs | 3 | 5 | 15 | N. Abade (Compliance Lead) | Submit regulatory package by 2026-07-15; weekly status call with PA liaison from 2026-07-01 | Mitigating |
| R-02 | CloudCore vendor capacity constrained in Q3 — two other clients migrating simultaneously; dedicated support SLA may degrade during UAT | 4 | 3 | 12 | P. Haas (Tech Lead) | Confirm dedicated support allocation in writing by 2026-07-10; escalate to CloudCore account manager if not confirmed | Open |

## 3. Assumptions
| A-ID | Assumption | Impact-if-wrong | Validation action | Owner | Status |
|---|---|---|---|---|---|
| A-01 | Legacy data export from CoreBanking v4.2 can be achieved using the standard CSV export utility without custom ETL development | High — if wrong, adds 6–8 weeks for custom ETL build and increases migration cost by ~$80k | Proof-of-concept data export to be run by 2026-07-05 and reviewed by data team | L. Ortiz (Data Architect) | Open |
| A-02 | Branch staff (approx. 340 users) will complete 4-hour online training before go-live and will not require in-person classroom sessions | Medium — if wrong, adds ~3 weeks for classroom scheduling and ~$25k training cost | Confirm with HR training team by 2026-07-12; survey branch managers on digital-literacy baseline | S. Kim (Change Lead) | Open |

## 4. Issues
| I-ID | Issue | Severity (1–5) | Owner | Action / next step | Status |
|---|---|---|---|---|---|
| I-01 | Test environment refresh blocked — CloudCore sandbox was not provisioned on schedule (due 2026-06-20, still outstanding as of 2026-06-26); SIT start date now at risk | 4 | P. Haas (Tech Lead) | Escalate to CloudCore delivery manager by 2026-06-27; assess SIT timeline impact and update project schedule by 2026-06-30 | Open |
| I-02 | Reconciliation rule for dormant accounts not documented in legacy system; business owner (Retail Banking Ops) has changed twice and institutional knowledge is lost | 3 | J. Park (Product Owner) | Workshop with remaining SMEs from Retail Banking Ops scheduled 2026-07-03 to reconstruct rules; output to be signed off before data migration | Open |

## 5. Dependencies
| D-ID | Depends on | Criticality | Due | Owner | Status |
|---|---|---|---|---|---|
| D-01 | CloudCore platform configuration sign-off by CloudCore Professional Services — required before SIT can start | High | 2026-07-15 | P. Haas (Tech Lead) | Open |
| D-02 | Finance team to confirm chart-of-accounts mapping for GL interface before UAT data load | Medium | 2026-07-22 | R. Singh (Finance Controller) | Open |

## 6. Escalations / Cross-links
| Item ID | Type | Escalation or cross-link note | Routed to | Date flagged |
|---|---|---|---|---|
| I-01 | Issue | D-01 (CloudCore sign-off) is the root cause of I-01 (sandbox not provisioned). If CloudCore sign-off slips past 2026-07-15, I-01 severity escalates to 5 (delivery-blocking) and the SIT schedule must be revised — route to A9 change-control for timeline impact assessment | A9 change-control | 2026-06-26 |
| A-01 | Assumption | If PoC (due 2026-07-05) fails, A-01 transitions to R-NN (custom ETL risk) with estimated P=4, I=4, score=16. Assign new R-ID at that point and notify A5 for scope re-framing | A5 re-framing | 2026-06-26 |
```
