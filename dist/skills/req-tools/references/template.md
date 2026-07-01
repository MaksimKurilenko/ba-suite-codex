# Requirements Management Operating Model — Output Template (customize per project)

Every operating-model deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Requirements Management Operating Model — <Programme / Team Name>

## 1. Metadata
| Field | Value |
|---|---|
| Document ID | RMOM-<NNNN> |
| Version | <x.y> |
| Status | <Draft / In review / Approved / Baselined> |
| Date issued | <YYYY-MM-DD> |
| Scope | <teams / projects covered> |
| Model owner | <name, role> |
| Tool admins | <Jira / Confluence / ALM admin names> |
| Governance forum | <weekly BA guild / monthly ARB> |
| Linked artifacts | <template pack, attribute model, DoR/DoD, RTM> |

## 2. Artifact-to-Tool Assignment (Source of Truth)
| Artifact | Authoritative tool | Location / path | Editable by | Read-only view (if any) | Versioning mechanism |
|---|---|---|---|---|---|
| BRD | <Confluence> | <space / parent page> | <BA + Sponsor> | <PDF export for external audit> | Page history + version label |
| FRS | … | … | … | … | … |
| IRD | … | … | … | … | … |
| Backlog story | <Jira> | <project key> | PO + BA | — | Jira history |
| Decision log | <Confluence> | … | BA | — | Page history |
| RTM | <ALM / Jira + Confluence> | … | BA + QA | Dashboard | Tool-native |

## 3. Navigation Map
| Entry point | Audience | Links to | Update cadence | Owner |
|---|---|---|---|---|
| <Confluence landing page> | Programme stakeholders | Current scope, decisions, RTM, risks, release plan | Weekly | <name> |
| <Jira board / filter> | Delivery team | Sprint backlog, blockers, testing status | Live | <name> |
| <Status dashboard> | Sponsor / Compliance | KPI trend, gate status | Weekly | <name> |

## 4. Linking Standard
| Link from | Link to | Link type / field | Mandatory? | Enforcement |
|---|---|---|---|---|
| Jira story | FRS FR section | "Implements FR" custom field (URL) | Yes | Automation validator |
| Jira story | Test case (Xray) | "Tests" native link | Yes | Xray coverage report |
| FRS FR row | BR row in BRD | "Linked BR" column | Yes | Lint macro |
| Decision log row | Jira story(ies) | "Impacts" link list | Yes | Manual review cadence |
| Change request | Baseline version | "Supersedes" reference | Yes | CAB checklist |

## 5. Permission Model
| Role | Create | Edit governed content | Approve / sign-off | Comment | Read |
|---|---|---|---|---|---|
| Lead BA | Yes | Yes | No | Yes | Yes |
| BA | Yes | Yes (non-approved) | No | Yes | Yes |
| Product Owner | Yes (backlog) | Yes (backlog) | Yes (backlog) | Yes | Yes |
| Engineering | No (spec) | Suggest only | No | Yes | Yes |
| Compliance | No | Suggest | Yes (compliance sign-off) | Yes | Yes |
| External auditor | No | No | No | No | Yes (restricted) |

## 6. Cadence and Governance Events
| Event | Frequency | Purpose | Inputs | Outputs | Owner |
|---|---|---|---|---|---|
| Refinement | Weekly | Push items to Ready | Draft stories + FRS updates | DoR-passing stories | PO + BA |
| Baseline review | Monthly | Baseline scope for release | Current BRD/FRS deltas | Baselined versions | Lead BA |
| Link-hygiene sweep | Bi-weekly | Detect broken links, shadow copies | Link reports | Remediation actions | BA |
| Governance forum | Monthly | Adjudicate disputes / changes | CRs, dissent | Decisions | Sponsor |

## 7. Duplication and Shadow-Copy Controls
| Rule | Detection mechanism | Remediation | Owner |
|---|---|---|---|
| Summaries must carry source link and refresh date | Lint macro on Confluence | Auto-flag; BA to fix | <name> |
| No story content authored outside Jira | JQL sweep of stories with unlinked Confluence pages | Consolidate into Jira | <name> |
| Exported artifacts carry watermark "COPY — source: <URL> — refreshed <date>" | Export template | Re-issue export | <name> |

## 8. Compliance, Classification, and Access Controls
| Classification | Applies to | Storage rule | Sharing rule | Retention |
|---|---|---|---|---|
| Public | <e.g., glossary> | Any space | External OK | Indefinite |
| Internal | Default | Enterprise Confluence | Staff only | 3y post-close |
| Restricted | <PII-bearing FRS> | Restricted space | Named list | 7y |
| Regulated | <audit evidence> | Restricted space + WORM export | Auditors + Compliance | 10y |

## 9. Rollout, Training, and Metrics
| ID | Action | Owner | Due date | Status |
|---|---|---|---|---|
| RO-01 | Publish RMOM + session | <name> | <YYYY-MM-DD> | <Open / Done> |
| MET-01 | Link-coverage target | <Target %> | <review cadence> | — |
| MET-02 | Baseline freshness | <≤ 7d after change> | <review cadence> | — |
| MET-03 | DoR pass rate | <Target %> | <review cadence> | — |

## 10. Sign-off
| Reviewer | Role | Decision | Date | Conditions / comments |
|---|---|---|---|---|
| <name> | <role> | <Approved / Approved with conditions / Rejected / Pending> | <YYYY-MM-DD> | … |
````
