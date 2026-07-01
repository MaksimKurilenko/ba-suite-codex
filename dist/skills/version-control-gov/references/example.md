# Version Control Governance — Worked Example (reference only)

````markdown
# Version Control Governance — Claims Portal Release 2026.1

## 1. Metadata
| Field | Value |
|---|---|
| Programme / release | Claims Portal — Release 2026.1 |
| Baseline version | R2026.1-B003 |
| Effective date | 2026-04-22 |
| Supersedes | R2026.1-B002 |
| Governance owner | M. Kurilenko (BA Lead) |
| Author | M. Kurilenko, BA |
| Version / date | v1.0, 2026-04-22 |

## 2. Baseline Artifact Register
| ID | Artifact | Type | Source of truth (URL) | Owner | Version pattern | Approval mechanism |
|---|---|---|---|---|---|---|
| ART-01 | Requirement set | Authoritative | confluence.acme.com/claims/req-R2026.1 | BA Lead | R<yyyy>.<seq>-B<nn> | Confluence approval + signed PDF |
| ART-02 | RTM | Authoritative | jira.acme.com/claims/rtm | BA | Per release | Signed PDF in docs vault |
| ART-03 | Decision log | Authoritative | confluence.acme.com/claims/decisions | BA Lead | D-<nn> rows | Approved column signed |
| ART-04 | Backlog (Jira) | Derivative | jira.acme.com/claims | Product | Fix versions | Sprint review minutes |
| ART-05 | Scope statement | Authoritative | confluence.acme.com/claims/scope | Product | Per release | Sponsor signature |
| ART-06 | Test plan | Derivative | xray.acme.com/claims | QA | Per release | QA Lead approval |

## 3. Versioning Convention
| ID | State | Label example | Meaning | Who can set |
|---|---|---|---|---|
| VER-01 | Draft | R2026.1-B003-draft | Editable WIP | BA |
| VER-02 | Baseline candidate | R2026.1-B003-rc1 | Ready for stakeholder review | BA Lead |
| VER-03 | Approved baseline | R2026.1-B003 | Governed; only change via change request | Stakeholder council |
| VER-04 | Superseded | R2026.1-B002 (superseded) | Historical, read-only, retained 7 yr | System-set on new approval |

## 4. Approval Workflow
| ID | Step | Artifact type | Trigger | Approver | Evidence |
|---|---|---|---|---|---|
| APR-01 | Candidate freeze | Requirement set + RTM | Baseline cutoff date | BA Lead | Confluence snapshot ID |
| APR-02 | Stakeholder review | Requirement set | After freeze | Stakeholder council (PO, Ops, Compliance) | Meeting minutes + comments log |
| APR-03 | Sponsor sign-off | Requirement set, scope | After review closes | S. Weber (Sponsor) | Signed PDF in vault |
| APR-04 | Publication + diff note | All artifacts | After sign-off | BA Lead | Release-note link + diff summary |

## 5. Baseline Snapshot (current)
| Artifact ID | Version label | Location | Sign-off evidence | Approved date |
|---|---|---|---|---|
| ART-01 | R2026.1-B003 | confluence.acme.com/claims/req-R2026.1?v=B003 | vault/signoff/req-R2026.1-B003.pdf | 2026-04-22 |
| ART-02 | RTM-R2026.1-B003 | jira.acme.com/claims/rtm?fixVersion=R2026.1-B003 | vault/signoff/rtm-R2026.1-B003.pdf | 2026-04-22 |
| ART-03 | D-001 … D-047 (as of 2026-04-22) | confluence.acme.com/claims/decisions | Approved column | 2026-04-22 |
| ART-05 | Scope-R2026.1 | confluence.acme.com/claims/scope?v=R2026.1 | vault/signoff/scope-R2026.1.pdf | 2026-04-15 |

## 6. Alignment Check Results
| ID | Check | Sampled items | Result | Owner | Due date |
|---|---|---|---|---|---|
| CHK-01 | Backlog stories reference approved req IDs | 20 stories | Pass (20/20) | Product | 2026-04-22 |
| CHK-02 | RTM links resolve to R2026.1-B003 | 30 links | Fail (2 point to B002) | BA | 2026-04-24 |
| CHK-03 | Decision log D-040..D-047 cited in current spec | 8 IDs | Pass | BA | 2026-04-22 |
| CHK-04 | Shadow copies of req set on SharePoint | Drive scan | 3 found — marked reference-only, links to source added | PMO | 2026-04-25 |
| CHK-05 | Edit permissions on req set restricted to BA Lead | Confluence audit | Pass | BA Lead | 2026-04-22 |

## 7. Access and Edit Control
| ID | Artifact | Edit role | Review role | Read role |
|---|---|---|---|---|
| ACL-01 | Requirement set | BA Lead | Stakeholder council | Claims delivery org |
| ACL-02 | RTM | BA | QA, Dev | Claims delivery org |
| ACL-03 | Decision log | BA Lead | Sponsor | Claims delivery org + audit |
| ACL-04 | Backlog (Jira) | Product | Team | Claims delivery org |
| ACL-05 | Scope statement | Product | BA, Compliance | Claims delivery org + audit |

## 8. Sign-off
| Role | Name | Date | Status |
|---|---|---|---|
| BA Lead | M. Kurilenko | 2026-04-22 | Approved |
| Product owner / sponsor | S. Weber | 2026-04-22 | Approved |
| PMO / governance | T. Novak | 2026-04-22 | Provisional — pending shadow-copy cleanup (CHK-04) |
````
