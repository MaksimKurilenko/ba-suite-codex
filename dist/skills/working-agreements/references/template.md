# BA Team Working Agreement — Output Template (customize per project)

Every working-agreements deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# BA Team Working Agreement — <Team / Program>

## 1. Metadata
| Field | Value |
|---|---|
| Version | <semver> |
| Effective date | <YYYY-MM-DD> |
| Next review | <YYYY-MM-DD> |
| Team / program | <scope> |
| Owner | <name (role)> |
| Signatories | <each BA, BA Lead, Product Lead> |
| Evidence base | <retros, coordination incidents, onboarding feedback> |

## 2. Coordination Failures Addressed
| ID | Observed failure | Category | Evidence | Target outcome |
|---|---|---|---|---|
| CF-01 | … | <handoff / coverage ambiguity / tool drift / response-time / decision bottleneck / standards> | <ref> | … |

## 3. Working Agreements (Behavioural Rules)
| ID | Rule | Actor | Trigger / situation | Expected behaviour | Response SLA | Enforcement point |
|---|---|---|---|---|---|---|
| WA-01 | … | <role> | <when X happens> | <do Y with Z> | <within N business days / hours> | <ceremony / template / checklist> |

## 4. Coordination Cadence
| ID | Ceremony | Purpose | Participants | Inputs | Outputs | Frequency |
|---|---|---|---|---|---|---|
| C-01 | <BA sync> | <alignment + dependencies> | <BA team> | <agenda + board> | <updated dependencies + actions> | <weekly> |

## 5. Artefact Governance Model
| Artefact class | Source of truth | Linking rule | Freshness SLA | Reviewer | Owner |
|---|---|---|---|---|---|
| <BRDs> | <Confluence space X> | <no copies; link only> | <reviewed quarterly> | <BA Lead> | <author BA> |

## 6. Handoff and Acceptance Practices
| ID | Handoff type | Producer | Consumer | Acceptance criteria | Rejection path |
|---|---|---|---|---|---|
| H-01 | <BRD → Dev> | <BA> | <Tech Lead> | <checklist items signed + linked test cases> | <return with comments; re-submit within N days> |

## 7. Health Metrics and Review
| ID | Metric | Definition | Target | Data source | Review forum |
|---|---|---|---|---|---|
| M-01 | Duplicate artefact rate | <% artefacts with >1 authoritative copy> | <= 5% | <audit report> | <BA sync> |

## 8. Onboarding and Support
| Item | Description | Owner | Delivery format | Completion check |
|---|---|---|---|---|
| <Orientation doc> | <navigation of tools, agreements, templates> | <BA Lead> | <Confluence page + buddy session> | <signed by new BA within 5 days> |
````
