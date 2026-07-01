# Process Narrative — Worked Example (reference only)

````markdown
# Process Narrative — Expense Report Submission and Reimbursement

## 1. Metadata
| Field | Value |
|---|---|
| Process name | Employee Expense Report Submission and Reimbursement |
| Audience purpose | Operational readiness + training for new managers |
| Scope | Employee submits expense → Reimbursement paid to employee |
| Linked process model | BPMN /finance/expense/v2.0.bpmn |
| Process owner | E. Chen (Controller) |
| Author | M. Kurilenko (BA) |
| Source evidence | Expense Policy EP-2025, Concur admin guide, 3 manager interviews |
| Version | v1.0 |
| Status | Reviewed |

## 2. Roles and Responsibilities
| ID | Role | Type | Responsibility in this process | Accountability |
|---|---|---|---|---|
| R-01 | Employee | Internal | Enter expenses, attach receipts, submit report | Accuracy of data entered |
| R-02 | Line Manager | Internal | Review and approve report | Business justification |
| R-03 | AP Clerk | Internal | Audit high-risk items, release payment batch | Policy compliance |
| R-04 | Finance System | System | Validate, route, post, pay | Accurate calculation + audit log |

## 3. Diagram
```mermaid
flowchart TD
    S1([NODE-01 Employee submits report]) --> T1[NODE-02 System validates against policy]
    T1 --> D1{NODE-03 Policy breach or flag?}
    D1 -->|Yes| T2[NODE-04 AP clerk audit]
    D1 -->|No| T3[NODE-05 Route to manager]
    T2 --> T3
    T3 --> D2{NODE-06 Manager decision}
    D2 -->|Approve| T4[NODE-07 Post to GL & schedule payment]
    D2 -->|Reject or return| T5[NODE-08 Return to employee]
    T5 --> S1
    T4 --> E1([NODE-09 Reimbursement paid])
```

## 4. Numbered Narrative
| Step ID | Narrative | Actor | Inputs | Outputs | Control / rule | Exception path |
|---|---|---|---|---|---|---|
| NODE-01 | The employee enters each expense line in the expense system, attaches the receipt image, selects a GL and project code, and submits the report. Receipts under 25 EUR may omit an image per policy. | R-01 | Receipts, project code | Draft report submitted | EP-2025 §2.1 | None |
| NODE-02 | The system auto-validates dates, currency conversion, duplicate submissions, per-diem thresholds, and required receipts. Any failed check marks the report as flagged. | R-04 | Submitted report | Validated or flagged | CTRL-01 | EX-01 |
| NODE-03 | The system routes flagged reports to AP for audit; compliant reports proceed directly to the line manager. A report is flagged when any policy check returns a breach or when total exceeds 3,000 EUR. | R-04 | Validation result | Routing decision | EP-2025 §3 | None |
| NODE-04 | The AP clerk reviews flagged items, requests clarification if needed, and either releases the report onward or returns it to the employee. The clerk records audit notes in the report comments. | R-03 | Flagged report | Audit decision + notes | CTRL-02 | EX-02 |
| NODE-05 | The report is queued in the manager's approval inbox with a notification. Reports untouched after 5 business days are escalated to the manager's manager. | R-04 | Compliant report | Manager task | EP-2025 §4.2 | EX-03 |
| NODE-06 | The manager reviews business justification, receipts, and any AP audit notes, then approves, rejects, or returns with comments. Approval is a delegated authority bound to the manager's approval limit. | R-02 | Report + notes | Manager decision | CTRL-03 | None |
| NODE-07 | On approval the system posts the journal entry, adds the employee payment to the next weekly payment batch, and marks the report as scheduled. | R-04 | Approval | Posting + batch entry | CTRL-04 | None |
| NODE-08 | Rejected or returned reports are sent back to the employee with the manager's comments; the employee may amend and resubmit, which restarts validation. | R-04 | Rejection | Returned report | — | None |
| NODE-09 | The payment batch runs every Tuesday 14:00; reimbursed funds appear in the employee's nominated bank account within 1 business day of the batch run. | R-04 | Batch file | Payment remitted | CTRL-05 | None |

## 5. Controls, Exceptions, and Evidence Points
| ID | Linked step | Type | Description | Evidence retained | Retention | Owner |
|---|---|---|---|---|---|---|
| CTRL-01 | NODE-02 | Control | Automated policy validation executes on every submission | Validation log entry | 7 years | Finance Systems |
| CTRL-02 | NODE-04 | Control | AP clerk must record audit notes before releasing flagged report | Audit note in report | 7 years | AP Manager |
| CTRL-03 | NODE-06 | Control | Manager cannot approve own-submitted report (SoD) | Approval log | 7 years | Internal Audit |
| CTRL-04 | NODE-07 | Evidence | GL posting creates immutable journal entry | Journal row | 10 years | Controller |
| CTRL-05 | NODE-09 | Evidence | Payment batch signed by Treasury before release | Signed batch manifest | 10 years | Treasurer |
| EX-01 | NODE-02 | Exception | Currency conversion service unavailable → report held, employee notified, retry hourly up to 24h | System incident log | 1 year | Finance Systems |
| EX-02 | NODE-04 | Exception | AP clerk identifies potential fraud → escalate to Internal Audit; report frozen | Audit case | 10 years | Internal Audit |
| EX-03 | NODE-05 | Exception | Manager unavailable > 5 business days → auto-escalate to manager's manager | Escalation log | 3 years | HR Systems |

## 6. Terminology and Canonical References
| Term | Definition | Canonical source |
|---|---|---|
| Per-diem threshold | Daily expense cap by travel region | Expense Policy EP-2025 §5 |
| Flagged report | Report with any policy validation breach or total ≥ 3,000 EUR | EP-2025 §3 |
| Approval limit | Manager's delegated monetary authority | Finance DoA Matrix v4 |
| Payment batch | Weekly consolidated payment run | Treasury SOP TR-09 |

## 7. Derived Requirement or Control Updates
| ID | Source step | Type | Statement | Destination artifact | Owner |
|---|---|---|---|---|---|
| DR-01 | NODE-02 | Requirement | System must display a human-readable reason for every flagged check, not just a code | Product backlog — Expense epic | Product |
| DR-02 | NODE-06 | Control | Add automated SoD check that blocks same-person approve-and-submit regardless of role config | Concur admin policy | Finance Systems |
| DR-03 | NODE-08 | Requirement | Returned reports must preserve original submission timestamp for SLA reporting | Product backlog | Product |

## 8. Review and Sign-off
- **Reviewers:** E. Chen (Controller), AP Manager, Internal Audit, Finance Systems Lead
- **Validation evidence:** Walkthrough 2026-04-14; executability test with 2 new managers completed 2026-04-17
- **Sign-off status:** Approved — 2026-04-20
- **Change control:** Confluence /finance/expense/narrative-v1.0; minor revisions bump patch, any control change bumps minor
````
