# Locale Formatting Specification — Worked Example (reference only)

````markdown
# Locale Formatting Specification — Claims Portal v1.0

## 1. Metadata
| Field | Value |
|---|---|
| Product / release | Claims Portal v1.0 |
| Specification owner | M. Kurilenko (BA), T. Novak (Design) |
| Effective date | 2026-04-22 |
| Review cadence | Per release + quarterly with content ops |
| Reference standard | CLDR 44, ICU 74 |
| Default locale | en-US |
| Fallback rule | Exact tag → region-stripped language → default (en-US); currency never auto-fallbacks |

## 2. Supported Locales
| ID | BCP-47 tag | Language / region | Script / direction | Support tier | Notes |
|---|---|---|---|---|---|
| LOC-01 | en-US | English (United States) | Latn, LTR | Full | Default |
| LOC-02 | en-GB | English (United Kingdom) | Latn, LTR | Full | |
| LOC-03 | de-DE | German (Germany) | Latn, LTR | Full | |
| LOC-04 | fr-FR | French (France) | Latn, LTR | Full | |
| LOC-05 | es-ES | Spanish (Spain) | Latn, LTR | Full | |
| LOC-06 | ar-AE | Arabic (United Arab Emirates) | Arab, RTL | Partial | Numerals: Latin digits retained |
| LOC-07 | ja-JP | Japanese (Japan) | Jpan, LTR | Full | Wareki calendar NOT supported |

## 3. Formatting Rules per Locale
| ID | Locale ID | Domain | Display format | Example | Parse accepted | Notes |
|---|---|---|---|---|---|---|
| FMT-01 | LOC-01 | Date | MM/DD/YYYY | 04/22/2026 | 4/22/2026, 04/22/26 | |
| FMT-02 | LOC-02 | Date | DD/MM/YYYY | 22/04/2026 | 22/4/2026, 22-04-2026 | |
| FMT-03 | LOC-03 | Date | DD.MM.YYYY | 22.04.2026 | 22.4.2026 | |
| FMT-04 | LOC-01 | Number | 1,234,567.89 | 1,234,567.89 | 1234567.89, 1,234,567.89 | |
| FMT-05 | LOC-03 | Number | 1.234.567,89 | 1.234.567,89 | 1234567,89 | |
| FMT-06 | LOC-04 | Number | 1 234 567,89 (NBSP) | 1 234 567,89 | 1234567,89 | Thin NBSP U+202F |
| FMT-07 | LOC-01 | Currency | $1,234.56 | $1,234.56 | — | Symbol before amount |
| FMT-08 | LOC-03 | Currency | 1.234,56 € | 1.234,56 € | — | Symbol after + NBSP |
| FMT-09 | LOC-07 | Currency | ¥1,235 | ¥1,235 | — | No decimals (JPY) |
| FMT-10 | LOC-06 | Currency | د.إ 1,234.56 | د.إ 1,234.56 | — | Latin digits retained |
| FMT-11 | LOC-01 | Time | h:mm a | 2:45 PM | — | 12-hour |
| FMT-12 | LOC-03 | Time | HH:mm | 14:45 | — | 24-hour |
| FMT-13 | LOC-01 | Phone | +1 (XXX) XXX-XXXX | +1 (415) 555-0123 | Local 10-digit normalized to E.164 | |

## 4. Input Parsing and Validation
| ID | Locale ID | Domain | Accepted inputs | Normalized form | Validation message (key) | Fallback |
|---|---|---|---|---|---|---|
| PARSE-01 | LOC-01 | Date | MM/DD/YYYY, MM/DD/YY, M/D/YYYY | ISO 8601 (YYYY-MM-DD) in state | `form.date.invalid_us` | Highlight field, do not coerce |
| PARSE-02 | LOC-03 | Number | `1.234,56`, `1234,56` | `1234.56` (decimal.js) | `form.number.invalid_de` | Reject; preserve cursor |
| PARSE-03 | ALL | Currency | Amount-only (no symbol in input) | Cents integer | `form.currency.invalid` | — |
| PARSE-04 | ALL | Phone | Local or E.164 | E.164 | `form.phone.invalid` | Show format hint |

## 5. Edge Cases
| ID | Scenario | Locale / context | Expected behavior | Test reference |
|---|---|---|---|---|
| EDGE-01 | DST transition (spring forward) | LOC-02 Europe/London 2026-03-29 01:30 | Reject 01:30; propose 00:30 or 02:30 | TC-LOC-011 |
| EDGE-02 | Ambiguous date 03/04/2026 | LOC-01 vs LOC-02 | Render unambiguously in UI (e.g., 03 Apr 2026) | TC-LOC-012 |
| EDGE-03 | Negative currency | LOC-03 | `-1.234,56 €` (minus before) | TC-LOC-015 |
| EDGE-04 | Arabic + Latin digit adjacency | LOC-06 | LRM U+200E isolation around digits | TC-LOC-018 |
| EDGE-05 | Paste `1,234.56` into de-DE number field | LOC-03 | Reject with `form.number.invalid_de`; do not silently reinterpret | TC-LOC-021 |
| EDGE-06 | Large number > 1e15 | ALL | Render with grouping; API uses string to avoid precision loss | TC-LOC-024 |
| EDGE-07 | Midnight rendering | LOC-01 | `12:00 AM`, not `0:00` | TC-LOC-027 |

## 6. Component Coverage
| ID | Component | Domains applied | Library / util used | Owner |
|---|---|---|---|---|
| CMP-01 | Form fields (all) | Date, number, currency, phone | @internal/locale-fmt v2.3 (wraps Intl + libphonenumber) | Frontend |
| CMP-02 | Tables and lists | Date, currency | @internal/locale-fmt v2.3 | Frontend |
| CMP-03 | PDF exports | Date, currency | @internal/locale-fmt-node v2.3 | Backend |
| CMP-04 | Public API | ISO 8601 dates, decimal strings, E.164 phones | Shared schema | Backend |
| CMP-05 | Email notifications | Date, currency | Handlebars helpers over @internal/locale-fmt | Platform |

## 7. Validation Plan
| ID | Check | Locale scope | Method | Frequency | Owner |
|---|---|---|---|---|---|
| VAL-01 | Snapshot render per locale | All LOC-01..07 | Jest snapshot | Per PR | Frontend |
| VAL-02 | Pseudo-localization pass | xx-ZZ pseudo | Automated smoke | Per PR | Frontend |
| VAL-03 | DST + leap + end-of-month | LOC-01..07 | Targeted test suite | Per release | QA |
| VAL-04 | RTL layout audit | LOC-06 | Manual visual | Per release | Design + QA |
| VAL-05 | Parse round-trip | All domains | Property-based tests | Per PR | Backend |

## 8. Exceptions and Known Limitations
| ID | Locale | Domain | Limitation | Fallback | Approver | Expiry |
|---|---|---|---|---|---|---|
| EXC-01 | LOC-07 (ja-JP) | Calendar | Wareki (Japanese era) not supported | Gregorian only, labeled "西暦" | S. Weber (PO) | 2026-12-31 |
| EXC-02 | LOC-06 (ar-AE) | Numerals | Arabic-Indic digits not rendered | Latin digits retained with LRM isolation | T. Novak | 2026-09-30 |
| EXC-03 | All | Address | No structured address parsing per locale | Free-text with country-specific placeholder | M. Kurilenko | 2026-12-31 |
````
