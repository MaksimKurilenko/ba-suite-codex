# Requirements Decision Log — Worked Example (reference only)

````markdown
# Requirements Decision Log — Patient Portal BRD v2.0

## 1. Metadata
| Field | Value |
|---|---|
| Linked requirements document | Patient Portal BRD v2.0 |
| Baseline | BASELINE-2026-Q2 |
| Log owner | M. Kurilenko |
| Log version | v2.1 |
| Period covered | 2026-01-15 to 2026-04-22 |
| Audience | Delivery team, Clinical governance, Internal audit |
| Storage location | Confluence / Patient Portal / Decision Log |

## 2. Decision Classes and Scope
| Class | Includes | Excludes | Typical audience |
|---|---|---|---|
| Scope | What is in or out of release; feature inclusion or deferral | Task-level sequencing | Sponsor, PO |
| Design | Structural modelling choices, UX pattern decisions | Visual styling | PO, Architect |
| Rule | Business rule interpretation, validation logic | Generic policy restatement | SMEs, PO, Compliance |
| Governance | Approval routing, baseline handling, exception approvals | Routine admin | PMO, Sponsor |

## 3. Decision Entries
| ID | Class | Decision statement | Context | Alternatives rejected | Rationale | Decided on | Status |
|---|---|---|---|---|---|---|---|
| DEC-01 | Scope | Exclude appointment rescheduling from MVP | Clinical Ops raised conflict risk with existing scheduling tool | Include rescheduling with read-write API | MVP protects cutover; rescheduling moves to Phase 2 | 2026-02-07 | Final |
| DEC-02 | Design | Use single sign-on via hospital IdP rather than local account | Security reviewed auth pattern | Local account; social login | Aligns with enterprise identity; reduces password estate | 2026-02-20 | Final |
| DEC-03 | Rule | Minimum age for self-registration is 16 | Pediatric liaison raised parental consent gap | Age 13 with guardian ack; no age limit | Matches hospital consent policy v4 | 2026-03-04 | Final |
| DEC-04 | Design | Lab results visible only after clinician release | Early release risk flagged | Auto-release on receipt | Clinical safety; aligns with policy DSA-07 | 2026-03-11 | Final |
| DEC-05 | Rule | Patients may download records as PDF, not editable formats | Data integrity concern | DOCX, XML | Preserve tamper-evidence | 2026-03-25 | Final |
| DEC-06 | Governance | Any scope change > 5 story points requires BA + PO + Clinical Gov sign-off | Prior uncontrolled scope drift | BA + PO only | Strengthen clinical oversight | 2026-04-02 | Final |
| DEC-07 | Scope | Defer second-language (Spanish) UI to Phase 1.1 | Vendor translation delay | Block release until translated | Risk to go-live; mitigations acceptable | 2026-04-18 | Provisional |

## 4. Authority and Approval
| ID | Decided by | Authority check | Ratifying forum (if provisional) | Ratification date |
|---|---|---|---|---|
| DEC-01 | S. Weber (PO) | Within team authority | None | None |
| DEC-02 | R. Chen (Architect), Security Lead | Escalated to ARB | ARB | 2026-02-20 |
| DEC-03 | Pediatric Liaison, PO | Escalated to Clinical Governance | Clinical Gov | 2026-03-04 |
| DEC-04 | Clinical Safety Officer | Escalated to Clinical Governance | Clinical Gov | 2026-03-11 |
| DEC-05 | PO | Within team authority | None | None |
| DEC-06 | Sponsor | Sponsor authority | None | None |
| DEC-07 | PO | Provisional pending sponsor confirmation | Steering Committee | TBC — 2026-04-30 |

## 5. Artefact Impact Links
| Decision ID | Requirement ID / artefact | Change applied | Affected baseline / version | Link verified |
|---|---|---|---|---|
| DEC-01 | REQ-014, REQ-015, REQ-016 | Marked Out of scope — MVP | BASELINE-2026-Q2 | Yes |
| DEC-02 | REQ-003, REQ-004; NFR-SEC-01 | Authentication section rewritten | BRD v2.0, §4.2 | Yes |
| DEC-03 | REQ-021 | Added min-age rule and error text | BRD v2.0, §5.3 | Yes |
| DEC-04 | REQ-044; US-112 | Added clinician-release control and AC | BRD v2.0, §6.7 | Yes |
| DEC-05 | REQ-050 | Constrained export formats | BRD v2.0, §6.9 | Yes |
| DEC-06 | RTM header, CR template | Approval chain updated | BRD v2.0 front matter | Yes |
| DEC-07 | REQ-070, REQ-071 | Locale pack flagged Provisional | BRD v2.0, §7.1 | Pending (awaits ratification) |

## 6. Reversals, Supersessions, and Provisional Tracking
| New ID | Supersedes | Provisional until | Trigger for ratification | Owner |
|---|---|---|---|---|
| DEC-07 | Prior implicit assumption of single-language MVP | 2026-04-30 | Steering Committee decision | M. Kurilenko |

## 7. Decision Digest (What Changed)
| Period | Key scope changes | Key design changes | Key rule changes | Governance decisions |
|---|---|---|---|---|
| 2026-02 | DEC-01 Rescheduling excluded | DEC-02 SSO via hospital IdP | — | — |
| 2026-03 | — | DEC-04 Clinician-release gate | DEC-03 Min age 16; DEC-05 PDF-only export | — |
| 2026-04 | DEC-07 Spanish UI deferred (Provisional) | — | — | DEC-06 Scope-change approval chain |

## 8. Open Items and Follow-Ups
| ID | Description | Linked decision | Owner | Due date | Status |
|---|---|---|---|---|---|
| FU-01 | Sponsor ratification of DEC-07 | DEC-07 | M. Kurilenko | 2026-04-30 | Open |
| FU-02 | Update UAT scenarios for DEC-04 clinician-release gate | DEC-04 | QA Lead | 2026-05-06 | Open |
| FU-03 | Add DEC-03 age validation to registration test pack | DEC-03 | QA Lead | 2026-05-06 | Closed |
| FU-04 | Publish BRD v2.0 red-line summary | All DEC entries | M. Kurilenko | 2026-04-25 | Open |

## 9. Log Maintenance and Baseline Sign-Off
- **Maintained by:** M. Kurilenko
- **Update cadence:** Within 2 business days of any material decision; weekly sync against BRD baseline
- **Baseline alignment check date:** 2026-04-22
- **Approver:** S. Weber (PO) for v2.1; Sponsor for DEC-07 ratification
- **Audit retention:** 7 years per internal audit policy; immutable versions in repository
````
