# Locale Formatting Specification — Output Template (customize per project)

Every locale-formatting specification must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Locale Formatting Specification — <Product / Release>

## 1. Metadata
| Field | Value |
|---|---|
| Product / release | <name and version> |
| Specification owner | <name, role> |
| Effective date | <YYYY-MM-DD> |
| Review cadence | <per release / quarterly> |
| Reference standard | <CLDR version / ICU version> |
| Default locale | <BCP-47 tag, e.g., en-US> |
| Fallback rule | <e.g., tag → script → language → default> |

## 2. Supported Locales
| ID | BCP-47 tag | Language / region | Script / direction | Support tier | Notes |
|---|---|---|---|---|---|
| LOC-01 | <tag> | <label> | <LTR / RTL + script> | <Full / Partial / Fallback> | <notes> |

## 3. Formatting Rules per Locale
| ID | Locale ID | Domain | Display format | Example | Parse accepted | Notes |
|---|---|---|---|---|---|---|
| FMT-01 | <LOC-ID> | <date / time / number / currency / unit / address / name / phone> | <pattern> | <rendered example> | <accepted input variants> | <exceptions> |

## 4. Input Parsing and Validation
| ID | Locale ID | Domain | Accepted inputs | Normalized form | Validation message (key) | Fallback |
|---|---|---|---|---|---|---|
| PARSE-01 | <LOC-ID> | <domain> | <list> | <canonical> | <resource-bundle key> | <behavior> |

## 5. Edge Cases
| ID | Scenario | Locale / context | Expected behavior | Test reference |
|---|---|---|---|---|
| EDGE-01 | <DST transition / ambiguous date / negative currency / bidi adjacency / large number / paste> | <LOC-ID> | <expected> | <test ID> |

## 6. Component Coverage
| ID | Component | Domains applied | Library / util used | Owner |
|---|---|---|---|---|
| CMP-01 | <form / table / export / API / report / picker> | <domains> | <lib + version> | <name> |

## 7. Validation Plan
| ID | Check | Locale scope | Method | Frequency | Owner |
|---|---|---|---|---|---|
| VAL-01 | <check> | <locale set> | <pseudo-loc / snapshot / manual> | <per PR / release> | <name> |

## 8. Exceptions and Known Limitations
| ID | Locale | Domain | Limitation | Fallback | Approver | Expiry |
|---|---|---|---|---|---|---|
| EXC-01 | <LOC-ID> | <domain> | <what is not supported> | <behavior> | <name> | <YYYY-MM-DD> |
````
