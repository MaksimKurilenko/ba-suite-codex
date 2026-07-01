# Requirements Management Operating Model — Worked Example (reference only)

````markdown
# Requirements Management Operating Model — Claims Portal Programme

## 1. Metadata
| Field | Value |
|---|---|
| Document ID | RMOM-0007 |
| Version | 1.0 |
| Status | Approved |
| Date issued | 2026-04-22 |
| Scope | Claims Portal programme (MVP + Phase-2); teams: Digital Channels, Claims Platform, QA, Compliance |
| Model owner | M. Kurilenko, Lead BA |
| Tool admins | Jira: A. Singh; Confluence: P. Moretti; Xray: QA Lead |
| Governance forum | Claims Portal Steering Committee (monthly) |
| Linked artifacts | TP-0005 Template pack, RAM-0014 Attribute model, DoR/DoD v2026-Q2, RTM-0009 |

## 2. Artifact-to-Tool Assignment (Source of Truth)
| Artifact | Authoritative tool | Location / path | Editable by | Read-only view (if any) | Versioning mechanism |
|---|---|---|---|---|---|
| BRD | Confluence | Space `claims-portal`, parent `BRDs` | BA + Sponsor | PDF export for audit | Page history + labelled version |
| FRS | Confluence | Space `claims-portal`, parent `FRSs` | BA + PO | PDF export | Page history + labelled version |
| IRD | Confluence + Pact repo | `claims-portal/IRDs` + `claims-portal-cc-pact` | BA + Tech Lead | Git tags | Git SemVer + Confluence version |
| Backlog story | Jira | Project CLAIM | PO + BA | — | Jira history |
| Decision log | Confluence | `claims-portal/Decisions` | BA | — | Page history |
| RTM | Jira + Confluence macro | `claims-portal/RTM` live view | BA + QA | Auditor dashboard | Live (Jira-driven) |
| Risk register | Confluence table | `claims-portal/RAID` | BA + Risk Owner | — | Page history |
| Glossary | Confluence | `claims-portal/Glossary` | BA | — | Page history |

## 3. Navigation Map
| Entry point | Audience | Links to | Update cadence | Owner |
|---|---|---|---|---|
| Confluence landing `Claims Portal Home` | All stakeholders | BRD, FRS, IRD, backlog, RTM, RAID, decisions | Weekly | M. Kurilenko |
| Jira board `CLAIM-Sprint` | Delivery team | Sprint backlog, blockers, Xray coverage | Live | Scrum Master |
| Dashboard `Claims-KPI` (Confluence) | Sponsor + Compliance | OBJ metrics, gate status, release burn | Weekly (Monday AM) | S. Weber |
| Auditor view (restricted Confluence space) | External auditor Q4 | Baselined BRD/FRS, decision log, evidence | Per audit | N. Abade |

## 4. Linking Standard
| Link from | Link to | Link type / field | Mandatory? | Enforcement |
|---|---|---|---|---|
| Jira story | FRS FR section (Confluence URL) | Custom field `Implements FR` | Yes | Jira automation `story-dor-validator` |
| Jira story | Xray test case | Native `Tests` link | Yes | Xray coverage report (DoD gate) |
| FRS FR row | BR row in BRD | `Linked BR` column | Yes | `frs-lint` CI job |
| Decision log row | Impacted Jira stories + BRD/FRS sections | `Impacts` link list | Yes | Bi-weekly link-hygiene sweep |
| Change request (CR) | Baseline version label | `Supersedes` reference | Yes | CAB checklist |
| IRD operation | Pact contract tag | Field `Pact tag` | Yes | CI contract test gate |

## 5. Permission Model
| Role | Create | Edit governed content | Approve / sign-off | Comment | Read |
|---|---|---|---|---|---|
| Lead BA (M. Kurilenko) | Yes | Yes | No | Yes | Yes |
| BA | Yes | Yes (pre-approval) | No | Yes | Yes |
| PO (S. Weber) | Yes (backlog) | Yes (backlog) | Yes (backlog + BRD) | Yes | Yes |
| Eng Lead (R. Chen) | No (spec) | Suggest only | Yes (FRS technical sign-off) | Yes | Yes |
| QA Lead | No (spec) | Suggest | Yes (DoD gate) | Yes | Yes |
| Compliance (N. Abade) | No | Suggest | Yes (compliance sign-off) | Yes | Yes |
| External auditor | No | No | No | No | Yes (Auditor view space only) |

## 6. Cadence and Governance Events
| Event | Frequency | Purpose | Inputs | Outputs | Owner |
|---|---|---|---|---|---|
| Refinement | Weekly Thu 10:00 | Push items to Ready | Draft stories + FRS updates | DoR-passing stories | PO + BA |
| Baseline review | Monthly (first Wed) | Baseline scope for release | BRD/FRS deltas, CRs | Baselined version tag | Lead BA |
| Link-hygiene sweep | Bi-weekly | Detect broken/shadow content | Link reports, JQL filters | Remediation actions | BA |
| Steering Committee | Monthly | Approve scope, unblock decisions | RTM, RAID, KPIs | Decisions recorded in log | S. Weber |
| Compliance review | Monthly | Review compliance-tagged items | Items with ATT-06 ≠ None | Sign-off or defect list | N. Abade |

## 7. Duplication and Shadow-Copy Controls
| Rule | Detection mechanism | Remediation | Owner |
|---|---|---|---|
| Summaries/exports must carry source URL + refresh date | Confluence lint macro `source-check` | BA edits source link; else page auto-marked `Stale` | M. Kurilenko |
| No story content authored outside Jira | JQL filter `unlinked-story-pages` + bi-weekly sweep | Merge content back to Jira story | Scrum Master |
| Exported PDFs watermarked "COPY — source: <URL> — refreshed <date>" | Confluence export template | Re-issue export | Tool admin |
| No duplicate decision rows across logs | Confluence label `decision` de-dup report | Consolidate into master log | Lead BA |

## 8. Compliance, Classification, and Access Controls
| Classification | Applies to | Storage rule | Sharing rule | Retention |
|---|---|---|---|---|
| Public | Glossary, published policies | Any space | External OK | Indefinite |
| Internal | Default (backlog, BRD summaries) | Enterprise Confluence | Staff only | 3y post-programme close |
| Restricted | PII-bearing FRS, IRD SEC tables | Restricted space `claims-portal-restricted` | Named-list permission | 7y |
| Regulated | Audit evidence, compliance sign-offs | Restricted space + monthly WORM export | Auditors + Compliance | 10y |

## 9. Rollout, Training, and Metrics
| ID | Action | Owner | Due date | Status |
|---|---|---|---|---|
| RO-01 | Publish RMOM + walk-through for programme | M. Kurilenko | 2026-04-29 | Open |
| RO-02 | Jira validator + `frs-lint` rollout | A. Singh + M. Kurilenko | 2026-05-06 | Open |
| RO-03 | Onboarding for new BAs (template + tool walk-through) | Lead BA | Continuous | Open |
| MET-01 | Jira story → FRS link coverage target | 100% at DoR | Weekly | — |
| MET-02 | Baseline freshness (BRD/FRS versioned within 7d of change) | 100% | Monthly | — |
| MET-03 | DoR pass rate at sprint entry | ≥ 95% | Per sprint | — |
| MET-04 | Broken-link rate (sweep output) | < 2% of governed pages | Bi-weekly | — |

## 10. Sign-off
| Reviewer | Role | Decision | Date | Conditions / comments |
|---|---|---|---|---|
| S. Weber | Product Owner | Approved | 2026-04-22 | — |
| R. Chen | Eng Director | Approved | 2026-04-22 | — |
| N. Abade | Compliance | Approved with conditions | 2026-04-22 | WORM export job must be in place by 2026-05-13 |
| QA Lead | QA | Approved | 2026-04-22 | — |
````
