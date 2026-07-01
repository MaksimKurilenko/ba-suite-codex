# Resource Bundle Specification — Worked Example (reference only)

````markdown
# Resource Bundle Specification — Claims Portal v1.0

## 1. Metadata
| Field | Value |
|---|---|
| Product / release | Claims Portal v1.0 |
| Specification owner | M. Kurilenko (BA), T. Novak (Content ops) |
| Translation vendor / TMS | Lokalise (account CP-PROD) + human vendor LangCo |
| File format | ICU MessageFormat in JSON |
| Default (source) locale | en-US |
| Target locales | en-GB, de-DE, fr-FR, es-ES, ar-AE, ja-JP |
| Effective date | 2026-04-22 |
| Review cadence | Per release + weekly translation sync |

## 2. Bundles in Scope
| ID | Bundle name | Content type | Source location | Target locales | Freeze window |
|---|---|---|---|---|---|
| BUNDLE-01 | ui.common | Shared UI (nav, CTAs, forms) | /locales/ui.common.en-US.json | All | 7 days pre-release |
| BUNDLE-02 | ui.fnol | FNOL wizard strings | /locales/ui.fnol.en-US.json | All | 7 days pre-release |
| BUNDLE-03 | notifications | Email + push templates | /locales/notif.en-US.json | All | 10 days pre-release |
| BUNDLE-04 | legal | ToS, privacy, consent | /locales/legal.en-US.json | All | 14 days pre-release, legal sign-off required |
| BUNDLE-05 | help | In-app help articles | CMS (Contentful) | en-US, en-GB, de-DE only | No freeze |

## 3. Key Naming and Structure
| Rule ID | Rule | Example valid | Example invalid |
|---|---|---|---|
| KEY-R-01 | Lowercase dot.notation; segments are [a-z0-9_] | `fnol.step1.title` | `FNOL.Step1.Title` |
| KEY-R-02 | First segment = bundle domain (fnol, common, notif, legal, help) | `common.button.submit` | `submit.common.button` |
| KEY-R-03 | Max 5 segments | `fnol.step2.photo.upload.error` | `fnol.wizard.step2.photo.upload.error.retry` |
| KEY-R-04 | No spaces, no camelCase, no locale in key | `notif.claim.submitted` | `notifClaimSubmitted_en` |
| KEY-R-05 | Reuse shared keys from `common.*`; do not duplicate per feature | `common.action.cancel` | `fnol.button.cancel` (if identical) |
| KEY-R-06 | Deprecated keys prefixed `deprecated.` for 1 release | `deprecated.fnol.oldLabel` | hard-delete without soft phase |

## 4. Representative Keys
| ID | Key | Bundle ID | Source value | Placeholder schema | Plural | Context note |
|---|---|---|---|---|---|---|
| KEY-01 | `common.action.submit` | BUNDLE-01 | Submit | — | No | Primary CTA verb |
| KEY-02 | `fnol.step1.title` | BUNDLE-02 | Tell us what happened | — | No | H1 of step 1 |
| KEY-03 | `fnol.step2.photo.count` | BUNDLE-02 | `{count, plural, one {# photo attached} other {# photos attached}}` | `{count, number}` | Yes (ICU) | Counter under upload area |
| KEY-04 | `notif.claim.submitted.subject` | BUNDLE-03 | Claim #{claimId} received | `{claimId, string}` | No | Email subject; max 50 chars rendered |
| KEY-05 | `notif.claim.submitted.body` | BUNDLE-03 | Hi {firstName}, we received your claim on {date, date, long}. | `{firstName, string}`, `{date, date, long}` | No | Email body opening |
| KEY-06 | `legal.privacy.v3.body` | BUNDLE-04 | (long-form) | — | No | Legal-approved; do not edit without Legal |
| KEY-07 | `form.validation.required` | BUNDLE-01 | This field is required. | — | No | Used across all forms |

## 5. Fallback and Runtime Behavior
| ID | Scenario | Behavior | Signal / log | Owner |
|---|---|---|---|---|
| FB-01 | Missing key in target locale | Render source-locale value; emit warning; never show raw key | `i18n.missing_key` metric + log with key+locale | Frontend |
| FB-02 | Partial region (e.g., es-MX requested, only es-ES present) | Fall back es-MX → es → en-US | `i18n.region_fallback` counter | Frontend |
| FB-03 | Placeholder mismatch between source and target | Build fails CI; if leaked, runtime renders source | CI lint error + Sentry event | Frontend + TMS admin |
| FB-04 | Unknown locale requested | Use Accept-Language next match; else en-US | `i18n.unknown_locale` log | Frontend |
| FB-05 | Runtime-generated message (e.g., vendor string) | Bypass bundle; tag with `untranslated` marker in logs | `i18n.untranslated` counter | Backend |
| FB-06 | Mixed-language rendering (partial locale) | Never mix within a single sentence; fall back entire message | LQA visual check | Frontend |

## 6. Translation Workflow
| Step | Action | Owner | Trigger | SLA | Artifact |
|---|---|---|---|---|---|
| 1 | Source authoring in en-US with translator context notes | Content designer | New/changed string merged to `main` | Same PR | PR diff in `/locales/*.en-US.json` |
| 2 | Auto-push to Lokalise | CI (Lokalise-CLI) | Merge to `main` | 10 min | Lokalise project update |
| 3 | Translation (LangCo or MT + post-edit) | LangCo | Lokalise task created | 3 business days | Translated segments |
| 4 | Linguistic QA (LQA) | In-country reviewer | Translation complete | 1 business day | LQA pass flag |
| 5 | Pull + PR into repo | CI | LQA passed | Same day | PR with translated bundles |
| 6 | Build + verification | CI + QA | PR merged | Per release | Build artifact + VAL-01..05 reports |

## 7. Validation and Regression Checks
| ID | Check | Scope | Tool | Frequency | Owner |
|---|---|---|---|---|---|
| VAL-01 | Missing-key scan (source vs target) | All bundles, all target locales | `i18n-lint` CI task | Per PR + nightly | Frontend |
| VAL-02 | Placeholder parity (ICU parse) | All bundles | `formatjs/cli extract-check` | Per PR | Frontend |
| VAL-03 | Pseudo-localization render | Source bundle | `pseudo-loc` script + visual snapshot | Per PR | Frontend |
| VAL-04 | Unused-key detection | All bundles | `i18n-unused` | Weekly | Frontend |
| VAL-05 | Truncation / overflow visual | UI bundles (all locales) | Percy + manual | Per release | QA |
| VAL-06 | Legal-bundle signoff check | BUNDLE-04 | Manual checklist | Per release | Legal + BA |
| VAL-07 | Email rendering in all locales | BUNDLE-03 | Litmus | Per release | Marketing ops |

## 8. Versioning, Deprecation, and Governance
| ID | Rule | Details |
|---|---|---|
| GOV-01 | Versioning scheme | Bundle-level semver in file header; major bump on breaking key removal |
| GOV-02 | Key deprecation | Soft-delete via `deprecated.*` prefix for 1 full release; physical removal in next release after usage = 0 confirmed |
| GOV-03 | Legal / regulated content | BUNDLE-04 requires Legal Ops + N. Abade (Compliance) sign-off; stored in contract register CR-118 |
| GOV-04 | Hotfix string change | Source update → expedited TMS lane (8h SLA) → PO + content-ops dual approve → patch release |
| GOV-05 | Ownership | BUNDLE-01..02 owned by Product; BUNDLE-03 by Marketing ops; BUNDLE-04 by Legal; BUNDLE-05 by Support |
| GOV-06 | Privacy review | Any key that interpolates PII flagged `pii:true` in metadata and reviewed by Security |
````
