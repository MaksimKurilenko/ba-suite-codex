# Version Control Governance — Output Template (customize per project)

Every version-control governance deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Version Control Governance — <Programme / Release>

## 1. Metadata
| Field | Value |
|---|---|
| Programme / release | <name> |
| Baseline version | <e.g., R2026.1-B003> |
| Effective date | <YYYY-MM-DD> |
| Supersedes | <prior baseline ID or "Initial"> |
| Governance owner | <BA Lead / PMO> |
| Author | <name, role> |
| Version / date | <vX.Y, YYYY-MM-DD> |

## 2. Baseline Artifact Register
| ID | Artifact | Type | Source of truth (URL) | Owner | Version pattern | Approval mechanism |
|---|---|---|---|---|---|---|
| ART-01 | Requirement set | Authoritative | <URL> | BA Lead | R<yyyy>.<seq>-B<nn> | Approval in tool |
| ART-02 | RTM | Authoritative | <URL> | BA | Per release | Signed PDF |
| ART-03 | Decision log | Authoritative | <URL> | BA | Ever-growing, IDs D-<nn> | In-log "approved" field |
| ART-04 | Backlog | Derivative | <URL> | Product | Jira version | Sprint review |
| ART-05 | Scope statement | Authoritative | <URL> | Product | Per release | Signed PDF |

## 3. Versioning Convention
| ID | State | Label example | Meaning | Who can set |
|---|---|---|---|---|
| VER-01 | Draft | R2026.1-B003-draft | Work in progress | BA |
| VER-02 | Baseline candidate | R2026.1-B003-rc1 | Ready for review | BA Lead |
| VER-03 | Approved baseline | R2026.1-B003 | Governed baseline | Approval forum |
| VER-04 | Superseded | R2026.1-B002 (superseded) | Historical, read-only | System-set on new approval |

## 4. Approval Workflow
| ID | Step | Artifact type | Trigger | Approver | Evidence |
|---|---|---|---|---|---|
| APR-01 | Candidate freeze | Requirement set | Baseline cutoff | BA Lead | Tool snapshot |
| APR-02 | Stakeholder review | Requirement set | After freeze | Stakeholder council | Meeting minutes |
| APR-03 | Sign-off | Requirement set | After review | Sponsor | Digital signature |
| APR-04 | Publication | All artifacts | After sign-off | BA Lead | Release note link |

## 5. Baseline Snapshot (current)
| Artifact ID | Version label | Location | Sign-off evidence | Approved date |
|---|---|---|---|---|
| ART-01 | R2026.1-B003 | <URL> | <signed PDF link> | <YYYY-MM-DD> |
| ART-02 | RTM-R2026.1-B003 | <URL> | <signed PDF link> | <YYYY-MM-DD> |

## 6. Alignment Check Results
| ID | Check | Sampled items | Result | Owner | Due date |
|---|---|---|---|---|---|
| CHK-01 | Backlog items reference approved req IDs | 20 items sampled | <pass / fail + gap> | Product | <YYYY-MM-DD> |
| CHK-02 | RTM links resolve to approved baseline | 30 links | <pass / fail> | BA | <YYYY-MM-DD> |
| CHK-03 | Decision log IDs referenced in current spec | 10 IDs | <pass / fail> | BA | <YYYY-MM-DD> |
| CHK-04 | Shadow copies on shared drives | Drive scan | <n found> | PMO | <YYYY-MM-DD> |
| CHK-05 | Edit permissions restricted | Tool audit | <pass / fail> | BA Lead | <YYYY-MM-DD> |

## 7. Access and Edit Control
| ID | Artifact | Edit role | Review role | Read role |
|---|---|---|---|---|
| ACL-01 | Requirement set | BA Lead | Stakeholder council | All delivery |
| ACL-02 | RTM | BA | QA, Dev | All delivery |
| ACL-03 | Decision log | BA Lead | Sponsor | All delivery |
| ACL-04 | Backlog | Product | Team | All delivery |

## 8. Sign-off
| Role | Name | Date | Status |
|---|---|---|---|
| BA Lead | <name> | <YYYY-MM-DD> | <approved / provisional> |
| Product owner / sponsor | <name> | <YYYY-MM-DD> | <approved / provisional> |
| PMO / governance | <name> | <YYYY-MM-DD> | <approved / provisional> |
````
