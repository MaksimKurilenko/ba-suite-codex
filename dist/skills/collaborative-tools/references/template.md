# Collaboration Tool Operating Model — Output Template (customize per project)

Every collaborative-tools deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Collaboration Tool Operating Model — <Scope>

## 1. Metadata
| Field | Value |
|---|---|
| Version | <semver> |
| Effective date | <YYYY-MM-DD> |
| Owner | <name, role> |
| Scope | <teams / programs / artefact classes covered> |
| Decision this informs | <which decision this operating model supports> |
| Confidentiality class | <public / internal / restricted / regulated> |

## 2. Tool Inventory
| ID | Tool | Primary purpose | Artefact classes handled | License / access model | Status |
|---|---|---|---|---|---|
| T-01 | <name> | <elicitation / modelling / backlog / docs / whiteboard / chat> | <stories, diagrams, notes> | <SSO / seat-based / guest-allowed> | <approved / pilot / deprecated> |

## 3. Source-of-Truth Map
| Artefact class | Authoritative tool | Why authoritative | Mirrors/copies allowed? | Sync rule if mirrored | Owner |
|---|---|---|---|---|---|
| <User stories> | <Jira> | <governance + audit> | <Yes — read-only exports> | <nightly export; no edits in mirror> | <name> |

## 4. Access, Identity, and Permission Model
| ID | Tool | Role | Permission level | Provisioning path | Review cadence |
|---|---|---|---|---|---|
| AC-01 | <tool> | <BA / PO / external reviewer> | <view / comment / edit / admin> | <SSO group / ticket> | <quarterly / annual> |

## 5. Naming, Versioning, and Linking Conventions
| Convention area | Rule | Example | Enforcement point |
|---|---|---|---|
| File naming | <pattern> | `BRD-ClaimsPortal-v1.3-draft` | <template + review checklist> |
| Versioning | <semver / date / draft-final> | `v1.3` = minor revision | <doc header template> |
| Cross-linking | <link not copy> | `See Jira epic CLAIMS-FNOL` | <PR review> |
| Deprecation | <marker + redirect> | `[DEPRECATED — see X]` | <quarterly audit> |

## 6. Findings, Assumptions, and Open Questions
| ID | Statement | Type | Evidence basis | Confidence | Validation needed |
|---|---|---|---|---|---|
| F-01 | … | <finding / assumption / open question> | <observation / policy / survey> | <H / M / L> | <yes — via X / no> |

## 7. Governance and Risk Register Entries
| ID | Risk / governance item | Category | Owner | Mitigation / control | Review date |
|---|---|---|---|---|---|
| G-01 | <duplicate artefacts proliferation> | <governance / security / adoption> | <name> | <single-source rule + quarterly audit> | <YYYY-MM-DD> |

## 8. Rollout Plan and Actions
| ID | Action | Owner | Due date | Completion criteria | Destination artifact |
|---|---|---|---|---|---|
| A-01 | <publish source-of-truth map> | <name> | <YYYY-MM-DD> | <linked from team wiki home> | <team wiki> |
````
