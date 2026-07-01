# Resource Bundle Specification — Output Template (customize per project)

Every resource-bundle specification must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Resource Bundle Specification — <Product / Release>

## 1. Metadata
| Field | Value |
|---|---|
| Product / release | <name and version> |
| Specification owner | <name, role> |
| Translation vendor / TMS | <tool + account> |
| File format | <JSON / ICU MessageFormat / XLIFF / PO> |
| Default (source) locale | <BCP-47 tag> |
| Target locales | <list of BCP-47 tags> |
| Effective date | <YYYY-MM-DD> |
| Review cadence | <per release / sprintly> |

## 2. Bundles in Scope
| ID | Bundle name | Content type | Source location | Target locales | Freeze window |
|---|---|---|---|---|---|
| BUNDLE-01 | <e.g., ui.common> | <UI strings / notifications / emails / legal / help> | <repo path or system> | <tags> | <days before release> |

## 3. Key Naming and Structure
| Rule ID | Rule | Example valid | Example invalid |
|---|---|---|---|
| KEY-R-01 | <naming rule> | <good> | <bad> |

## 4. Representative Keys
| ID | Key | Bundle ID | Source value | Placeholder schema | Plural | Context note |
|---|---|---|---|---|---|---|
| KEY-01 | <key> | <BUNDLE-ID> | <source locale value> | <`{name}`, `{count, number}`> | <yes / no (ICU plural)> | <translator hint> |

## 5. Fallback and Runtime Behavior
| ID | Scenario | Behavior | Signal / log | Owner |
|---|---|---|---|---|
| FB-01 | Missing key in target | <render source? key? placeholder?> | <log line + metric> | <name> |
| FB-02 | Partial locale (region fallback) | <rule> | <log> | <name> |
| FB-03 | Placeholder count mismatch | <build fails / runtime renders source> | <signal> | <name> |
| FB-04 | Unknown locale requested | <default / Accept-Language next> | <log> | <name> |

## 6. Translation Workflow
| Step | Action | Owner | Trigger | SLA | Artifact |
|---|---|---|---|---|---|
| 1 | Source authoring | <role> | <when> | <time> | <artifact> |
| 2 | TMS push | <role> | <when> | <time> | <artifact> |
| 3 | Translation | <role> | <when> | <time> | <artifact> |
| 4 | Review / LQA | <role> | <when> | <time> | <artifact> |
| 5 | TMS pull + merge | <role> | <when> | <time> | <artifact> |
| 6 | Build + verify | <role> | <when> | <time> | <artifact> |

## 7. Validation and Regression Checks
| ID | Check | Scope | Tool | Frequency | Owner |
|---|---|---|---|---|---|
| VAL-01 | Missing-key scan | All target locales | <CI script> | Per PR | Frontend |
| VAL-02 | Placeholder parity | All bundles | <lint> | Per PR | Frontend |
| VAL-03 | Pseudo-localization | Source bundle | <script> | Per PR | Frontend |
| VAL-04 | Unused-key detection | All bundles | <static analyzer> | Weekly | Frontend |
| VAL-05 | Truncation / overflow visual | UI bundles | Visual regression | Per release | QA |

## 8. Versioning, Deprecation, and Governance
| ID | Rule | Details |
|---|---|---|
| GOV-01 | Versioning scheme | <e.g., semver per bundle> |
| GOV-02 | Key deprecation | <soft-delete window + removal date> |
| GOV-03 | Legal / regulated content | <approval owner + evidence> |
| GOV-04 | Hotfix string change | <process + approvers> |
````
