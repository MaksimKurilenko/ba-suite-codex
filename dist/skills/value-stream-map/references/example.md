# Value Stream Map — Worked Example (reference only)

````markdown
# Value Stream Map — Mortgage Application to Loan Disbursement

## 1. Metadata
| Field | Value |
|---|---|
| Stream name | Mortgage Application to Loan Disbursement |
| Scope | Applicant submits application → Funds disbursed to closing agent |
| Product / service family | Standard fixed-rate residential mortgage |
| Variant | Current-state |
| Customer definition of value | Approved loan, funds available for closing within 21 calendar days |
| Time unit | Business days |
| Stream owner | G. Sato (Head of Mortgage Ops) |
| Analyst | M. Kurilenko (BA) |
| Source evidence | LOS logs 2026-Q1 (1,284 files), 6 underwriter shadowing sessions, time study 2026-03 |
| Version | v1.0 |
| Status | Reviewed |

## 2. Process Boxes
| ID | Process step | Actor / team | Systems | Inputs | Outputs |
|---|---|---|---|---|---|
| PB-01 | Intake & pre-qualification | Loan Officer | LOS, CRM | Application form, income docs | Pre-qualified file |
| PB-02 | Document collection | Processing | LOS, DocVault | Pre-qualified file | Complete doc package |
| PB-03 | Appraisal order & receipt | Processing + Appraiser | LOS, AMC portal | Doc package | Appraisal report |
| PB-04 | Underwriting | Underwriter | LOS, DU / LP | Full file + appraisal | Conditional approval |
| PB-05 | Condition clearing | Processing | LOS | Conditions list | Clear-to-close |
| PB-06 | Closing & disbursement | Closer + Wire team | LOS, core banking | Clear-to-close | Disbursed funds |

## 3. Timing and Flow Metrics
| ID | Process step | Cycle time (CT) | Process time (PT) | Wait / queue time | %C/A (quality) | Notes |
|---|---|---|---|---|---|---|
| PB-01 | Intake | 1.0 d | 0.4 d | 0.6 d | 92% | Rework where income docs stale |
| PB-02 | Document collection | 5.8 d | 0.8 d | 5.0 d | 78% | Applicant-driven delay dominates |
| PB-03 | Appraisal | 6.2 d | 0.5 d | 5.7 d | 88% | Vendor SLA 7 d; median 6.2 d |
| PB-04 | Underwriting | 3.4 d | 1.2 d | 2.2 d | 84% | Queue waits 2.2 d on average |
| PB-05 | Condition clearing | 4.1 d | 0.6 d | 3.5 d | 71% | Back-and-forth loops |
| PB-06 | Closing | 2.3 d | 0.4 d | 1.9 d | 95% | Wire cut-off timing |

## 4. Information Flows and Inventory
| ID | Type | From | To | Trigger / signal | Batch size / frequency |
|---|---|---|---|---|---|
| IF-01 | Information | Applicant | PB-01 | Online application submit | Per application |
| IF-02 | Inventory | PB-02 | PB-03 | Docs-complete status in LOS | Avg 47 files in queue |
| IF-03 | Information | PB-03 | PB-04 | Appraisal PDF in DocVault | Per file |
| IF-04 | Inventory | PB-04 | PB-05 | Conditional approval | Avg 62 files in queue |
| IF-05 | Information | PB-05 | PB-06 | Clear-to-close flag | Per file |
| IF-06 | Information | Applicant | PB-05 | Email / portal upload | Per condition |

## 5. Waste Classification
| ID | Step | Waste type | Description | Metric / proxy | Severity |
|---|---|---|---|---|---|
| W-01 | PB-02 | Delay | Applicants not nudged proactively; docs trickle in | 5.0 d wait | H |
| W-02 | PB-03 | Delay | No parallel ordering; appraisal waits for full docs | 5.7 d wait | H |
| W-03 | PB-04 | Handoff | Manual assignment; queue imbalance across underwriters | 2.2 d wait | M |
| W-04 | PB-05 | Defect | 29% of files loop on cleared conditions | %C/A 71% | H |
| W-05 | PB-05 | Overprocessing | Redundant re-review of already-approved fields | Interview evidence | M |
| W-06 | PB-06 | Coordination | Wire team depends on 14:00 cut-off; misses cost 1 day | Incident log | M |

## 6. Diagram
```mermaid
flowchart LR
    CUST([Applicant]) --> PB1[PB-01 Intake<br/>CT 1.0d / PT 0.4d]
    PB1 --> INV1[/IF-02 Inventory<br/>47 files/]
    INV1 --> PB2[PB-02 Document collection<br/>CT 5.8d / PT 0.8d]
    PB2 --> PB3[PB-03 Appraisal<br/>CT 6.2d / PT 0.5d]
    PB3 --> PB4[PB-04 Underwriting<br/>CT 3.4d / PT 1.2d]
    PB4 --> INV2[/IF-04 Inventory<br/>62 files/]
    INV2 --> PB5[PB-05 Condition clearing<br/>CT 4.1d / PT 0.6d]
    PB5 --> PB6[PB-06 Closing & disbursement<br/>CT 2.3d / PT 0.4d]
    PB6 --> DEL([Funds disbursed])
    CUST -. IF-01 application .-> PB1
    CUST -. IF-06 conditions .-> PB5
    PB3 -. IF-03 appraisal .-> PB4
    PB5 -. IF-05 clear-to-close .-> PB6
```

## 7. Summary Metrics
| Metric | Current state | Future state | Target date |
|---|---|---|---|
| Total lead time | 22.8 d | 14.0 d | 2026-12-31 |
| Total process time | 3.9 d | 3.5 d | 2026-12-31 |
| Process cycle efficiency (PT/LT) | 17% | 25% | 2026-12-31 |
| First-pass yield (overall) | 71% | 88% | 2026-12-31 |

## 8. Improvement Backlog and Measurement Plan
| ID | Linked waste IDs | Improvement hypothesis | Intervention type | Expected metric delta | Owner | Review cadence |
|---|---|---|---|---|---|---|
| IMP-01 | W-01 | If applicants receive proactive doc-nudge with checklist, PB-02 wait drops | Automate | PB-02 wait 5.0 d → 2.5 d by 2026-09-30 | Processing Mgr | Weekly |
| IMP-02 | W-02 | Parallelize appraisal ordering once pre-qualified | Process | PB-03 wait 5.7 d → 3.0 d by 2026-10-31 | Ops Lead | Weekly |
| IMP-03 | W-03 | Auto-assign files to underwriter queue by load | Automate | PB-04 wait 2.2 d → 1.0 d by 2026-09-15 | Eng + Ops | Bi-weekly |
| IMP-04 | W-04, W-05 | Structured condition-clearing checklist + single reviewer | Standardize | %C/A PB-05 71% → 88% by 2026-11-30 | UW Lead | Weekly |
| IMP-05 | W-06 | Expand wire cut-off to 16:00 with second staff rotation | Policy | 2nd-day slips reduced by 70% | Treasury | Monthly |

## 9. Review and Sign-off
- **Reviewers:** G. Sato (Mortgage Ops), UW Lead, Compliance, Treasury
- **Validation evidence:** Time study 2026-03; LOS data reconciled against 100 sampled files
- **Sign-off status:** Approved — 2026-04-18
- **Change control:** SharePoint /mortgage-ops/vsm/current-state-v1.0
````
