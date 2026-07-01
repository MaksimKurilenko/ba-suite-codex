# Cross-Functional Working Agreements & Delegation Model — Output Template (customize per project)

Every cross-functional decisions deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Cross-Functional Working Agreements & Delegation Model — <Scope>

## 1. Metadata
| Field | Value |
|---|---|
| Version | <semver, e.g., 1.0.0> |
| Effective date | <YYYY-MM-DD> |
| Next review | <YYYY-MM-DD> |
| Scope | <teams / programs covered> |
| Owner | <name, role> |
| Signatories | <name (team), …> |
| Evidence base | <incidents / retros / SLA data / delivery pain points> |

## 2. Friction Patterns Addressed
| ID | Observed friction | Root cause category | Evidence (incident / ticket / retro) | Target behavior change |
|---|---|---|---|---|
| FR-01 | … | <unclear boundaries / missing SLA / artefact ownership / low trust / absent escalation> | <ref> | … |

## 3. Working Agreements (Operational Rules)
| ID | Rule | Actor | Action | Timing / SLA | Enforcement point | Escalation path |
|---|---|---|---|---|---|---|
| WA-01 | … | <role> | <observable action> | <e.g., within 2 business days> | <ceremony / template / checklist> | <named forum / owner> |

## 4. Delegation Model by Decision Category
| ID | Decision category | Example | Delegation level | Who decides | Who must be consulted | Escalation threshold |
|---|---|---|---|---|---|---|
| DL-01 | … | … | <Tell / Sell / Consult / Agree / Advise / Inquire / Delegate> | <role> | <roles / None> | <condition that forces escalation> |

## 5. Shared Decision-Log Pattern
| Field | Expectation |
|---|---|
| Record location | <single system of record> |
| Recorder | <role responsible for entry> |
| Publication SLA | <e.g., within 1 business day of decision> |
| Acknowledgement rule | <who must confirm and by when> |
| Linked artefacts | <which downstream artefacts must reference the entry> |
| Retention | <period + owner> |

## 6. Governance Metrics and Review Cadence
| ID | Metric | Definition | Target | Data source | Review forum | Review cadence |
|---|---|---|---|---|---|---|
| M-01 | Decision latency | <days from raise to recorded decision> | <e.g., <= 5> | <log> | <forum> | <e.g., monthly> |

## 7. Stop-the-Line and Exception Rules
| ID | Condition | Applies to | Trigger action | Owner | Notification channel |
|---|---|---|---|---|---|
| SL-01 | <security / legal / major customer impact> | <decision categories> | <halt + escalate within <time>> | <role> | <channel> |

## 8. Adoption, Instruments, and Rollout Plan
| Instrument | Change required | Owner | Effective date |
|---|---|---|---|
| <ceremony agenda / intake form / onboarding guide / checklist> | <what changes> | <name> | <YYYY-MM-DD> |
````
