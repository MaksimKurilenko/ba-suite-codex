# GQM Model — Output Template (customize per project)

Every output must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory where specified; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add, rename, or reorder sections.

````markdown
# GQM Model — <Measurement Context>

## 1. Metadata
| Field | Value |
|---|---|
| Measurement context | <product / process / initiative> |
| Model owner | <BA name> |
| Sponsor | <name, role> |
| Decision forum | <where metrics are reviewed> |
| Model version | <v1.0> |
| Effective from | <YYYY-MM-DD> |
| Next review | <YYYY-MM-DD> |
| Measurement audience | <who consumes the model> |

## 2. Goals
| ID | Goal statement | Purpose (what decision it supports) | Perspective | Environment | Owner |
|---|---|---|---|---|---|
| G-01 | <goal> | <decision use> | <manager / team / user> | <context> | <name> |

## 3. Questions
| ID | Linked goal | Question | Decision relevance | Owner |
|---|---|---|---|---|
| Q-01 | G-01 | <question> | <what answer enables> | <name> |

## 4. Metrics
| ID | Linked question | Metric | Type | Formula / definition | Unit | Target direction |
|---|---|---|---|---|---|---|
| M-01 | Q-01 | <metric name> | <leading / lagging / proxy> | <formula> | <unit> | <higher is better / lower is better / within range> |

## 5. Measurement Plan
| Metric ID | Source | Collection method | Cadence | Owner | Baseline | Target | Tolerance band |
|---|---|---|---|---|---|---|---|
| M-01 | <system / tool> | <automated / manual / survey> | <daily / weekly / sprint / quarterly> | <name> | <value or TBC> | <value> | <range> |

## 6. Decision Triggers and Thresholds
| ID | Metric | Threshold | Trigger condition | Response action | Owner |
|---|---|---|---|---|---|
| TRG-01 | M-01 | <value> | <above / below / sustained for N periods> | <action> | <name> |

## 7. Data Gaps and Phased Instrumentation
| ID | Metric | Gap description | Minimum viable measure | Phase plan | Target readiness date | Owner |
|---|---|---|---|---|---|---|
| GAP-01 | M-02 | <what's missing> | <fallback proxy> | <phase milestones> | <YYYY-MM-DD> | <name> |

## 8. Interpretation Notes and Known Limitations
| Metric ID | Known limitation | Risk of misuse | Guardrail |
|---|---|---|---|
| M-01 | <limitation> | <gaming / noise / double-counting> | <counter-metric or method> |

## 9. Governance, Sign-Off, and Version History
- **Model approver:** <name, role>
- **Approval date:** <YYYY-MM-DD>
- **Change-control rule:** <how definition changes are governed to preserve longitudinal meaning>
- **Version history:** <v0.9 → v1.0 with one-line change note>
- **Distribution location:** <URL>
````
