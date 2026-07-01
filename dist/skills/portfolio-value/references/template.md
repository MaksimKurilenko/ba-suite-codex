# Portfolio Value Review — Output Template (customize per project)

Every portfolio-value pack must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Portfolio Value Review — <Portfolio / Cycle>

## 1. Metadata
| Field | Value |
|---|---|
| Portfolio | <name> |
| Review cycle | <QR / half-year / annual> |
| Owner | <name, role> |
| Decision type | <Investment continuation / Reprioritization / Sequencing / Stop or Pause / Capacity redistribution> |
| Review window | <YYYY-MM-DD to YYYY-MM-DD> |
| Governance forum | <forum> |
| Strategic anchor | <strategy doc + version> |
| Confidentiality | <internal / exec-only> |

## 2. Initiatives in Scope
| ID | Initiative / stream / product | Sponsor | Stage | Funded team size | Outcome owners |
|---|---|---|---|---|---|
| INIT-01 | <name> | <name, role> | <Incubate / Build / Scale / Sustain / Sunset> | <FTE> | <role/name> |

## 3. Standardized Business Outcomes
| ID | Outcome | Definition | Unit | Owner | Data source | Confidence |
|---|---|---|---|---|---|---|
| BEN-01 | <outcome> | <precise definition> | <unit> | <name> | <system> | <H/M/L> |

## 4. Initiative Outcome Performance
| ID | Initiative ID | Outcome ID | Baseline | Target | Current | Trend | Observation window | Data gap / caveat |
|---|---|---|---|---|---|---|---|---|
| PERF-01 | INIT-01 | BEN-01 | <value> | <value> | <value> | <Up / Flat / Down> | <window> | <caveat> |

## 5. Value-Flow View
| ID | Initiative ID | Flow stage | Waiting / rework / dependency issue | Cycle impact | Root cause | Mitigation |
|---|---|---|---|---|---|---|
| FLOW-01 | INIT-01 | <Discovery / Refinement / Build / Validate / Release / Adopt> | <specific friction> | <days / throughput> | <cause> | <action> |

## 6. Assessment and Diagnosis
| ID | Initiative ID | Value hypothesis | Execution | Dependency | Measurement maturity | Verdict |
|---|---|---|---|---|---|---|
| DIAG-01 | INIT-01 | <Strong / Weak / Unvalidated> | <Strong / Weak> | <Clear / Congested> | <Mature / Immature> | <Continue / Concentrate / Pivot / Sequence-change / Stop / Pause / Protect incubator> |

## 7. Decision Options and Recommendations
| ID | Initiative ID | Option | Trade-off | Opportunity cost | Owner | Recommendation | Rationale |
|---|---|---|---|---|---|---|---|
| OPT-01 | INIT-01 | <Concentrate / Pivot / Protect / Sequence / Stop / Pause> | <what is given up> | <what other initiatives could gain> | <name> | <Selected / Rejected> | <reason> |

## 8. Governance and Follow-Up
| Indicator | Threshold / target | Source | Review forum | Cadence |
|---|---|---|---|---|
| <leading indicator> | <value> | <system> | <forum> | <cadence> |

| ID | Checkpoint | Scope | Date | Evidence required | Decision at checkpoint |
|---|---|---|---|---|---|
| CHK-01 | <30/60/90 day> | <OPT-IDs> | <YYYY-MM-DD> | <artefact> | <continue / adjust / stop> |

| Element | Details |
|---|---|
| WIP limit applied | <limit + rationale> |
| Continuation criteria | <evidence required for continued funding> |
| Stop list | <INIT-IDs scheduled to end> |
| Next full review | <YYYY-MM-DD> |
````
