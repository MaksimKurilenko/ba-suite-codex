# Collaboration Tool Operating Model — Worked Example (reference only)

````markdown
# Collaboration Tool Operating Model — Claims Program BA Artefacts

## 1. Metadata
| Field | Value |
|---|---|
| Version | 1.0.0 |
| Effective date | 2026-05-06 |
| Owner | M. Kurilenko (Lead BA) |
| Scope | Claims Program — all BA artefacts (requirements, decisions, diagrams, session notes) |
| Decision this informs | Rationalize artefact sprawl across Confluence, Notion, Miro, Jira, SharePoint |
| Confidentiality class | Internal (some artefacts Restricted) |

## 2. Tool Inventory
| ID | Tool | Primary purpose | Artefact classes handled | License / access model | Status |
|---|---|---|---|---|---|
| T-01 | Jira | Backlog + decisions log | Epics, stories, decision rows | SSO, named seats | Approved |
| T-02 | Confluence | Requirements docs + BRDs | BRDs, SOPs, ADRs | SSO, named seats + guest read | Approved |
| T-03 | Miro | Live workshop canvas + diagrams | Workshop boards, journey maps | SSO, edit by group | Approved |
| T-04 | Notion | Team notes (legacy) | Ad-hoc BA notes | Per-user | Deprecated — migrate by 2026-07-31 |
| T-05 | SharePoint | Regulated artefact storage | Compliance evidence, signed docs | AD group | Approved (Restricted class only) |

## 3. Source-of-Truth Map
| Artefact class | Authoritative tool | Why authoritative | Mirrors/copies allowed? | Sync rule if mirrored | Owner |
|---|---|---|---|---|---|
| User stories & decisions | Jira | Audit trail + governance | No | N/A | S. Weber |
| BRDs and SOPs | Confluence | Version history + review workflow | Read-only PDFs for external share | Export on sign-off; mark as snapshot | M. Kurilenko |
| Workshop boards | Miro | Live collaboration | Screenshots allowed in Confluence | Attach snapshot at session close | Facilitator |
| Compliance evidence | SharePoint | Retention + legal hold | No | N/A | N. Abade |

## 4. Access, Identity, and Permission Model
| ID | Tool | Role | Permission level | Provisioning path | Review cadence |
|---|---|---|---|---|---|
| AC-01 | Jira | BA | Edit on Claims project | SSO group `claims-ba` | Quarterly |
| AC-02 | Confluence | External reviewer | Comment-only on specific space | Ticket + expiry date | Per engagement |
| AC-03 | SharePoint | Compliance | Owner on regulated library | AD group `compliance-claims` | Annual |
| AC-04 | Miro | Broker user rep | View + comment on workshop board only | Guest link, expires in 14 days | Per workshop |

## 5. Naming, Versioning, and Linking Conventions
| Convention area | Rule | Example | Enforcement point |
|---|---|---|---|
| File naming | `<Artefact>-<Scope>-v<major>.<minor>-<status>` | `BRD-FNOL-v1.3-draft` | Confluence page template |
| Versioning | Draft / In-review / Signed | Move to `Signed` via PR workflow | Confluence workflow |
| Cross-linking | Link to authoritative artefact; never copy text | `See Jira epic CLAIMS-FNOL` | BRD review checklist |
| Deprecation | Add `[DEPRECATED — see <link>]` banner | Legacy Notion notes get banner + 90-day grace | Quarterly tool audit |

## 6. Findings, Assumptions, and Open Questions
| ID | Statement | Type | Evidence basis | Confidence | Validation needed |
|---|---|---|---|---|---|
| F-01 | 62% of BA notes exist only in Notion with no Confluence copy | Finding | Tool audit 2026-04 | H | No |
| F-02 | External broker reviewers struggle with SSO, defaulting to email attachments | Finding | Support tickets Q1 | M | Yes — interview 2 brokers |
| F-03 | Miro boards contain regulated data in 3 cases | Finding | Audit scan | H | No — remediation in A-02 |
| A-01 | Confluence guest licenses sufficient for broker access | Assumption | Vendor quote pending | L | Yes — confirm with procurement |

## 7. Governance and Risk Register Entries
| ID | Risk / governance item | Category | Owner | Mitigation / control | Review date |
|---|---|---|---|---|---|
| G-01 | Duplicate artefacts across Notion and Confluence | Governance | M. Kurilenko | Migration + Notion sunset 2026-07-31 | 2026-07-31 |
| G-02 | Regulated data in Miro boards | Security | N. Abade | Scan + remediation; ban regulated data in Miro | 2026-05-15 |
| G-03 | Guest-link sprawl in Miro | Access | R. Chen | 14-day expiry policy + monthly audit | 2026-06-01 |

## 8. Rollout Plan and Actions
| ID | Action | Owner | Due date | Completion criteria | Destination artifact |
|---|---|---|---|---|---|
| A-01 | Publish source-of-truth map on team wiki home | M. Kurilenko | 2026-05-08 | Linked from home page | Confluence — Claims BA space |
| A-02 | Remediate 3 Miro boards with regulated data | N. Abade | 2026-05-15 | Boards scrubbed + migrated to SharePoint | SharePoint compliance library |
| A-03 | Migrate remaining Notion notes to Confluence | Each BA | 2026-07-31 | Notion space archived | Confluence |
| A-04 | Confirm Confluence guest licensing with procurement | M. Kurilenko | 2026-05-10 | Written confirmation filed | Procurement ticket PROC-442 |
````
