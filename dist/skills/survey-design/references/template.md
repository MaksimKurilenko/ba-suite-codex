# Survey Design — Output Template (customize per project)

Every survey deliverable must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory where specified; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add sections, rename headings, or reorder them.

````markdown
# Survey — <Survey Title / Scope>

## 1. Survey Metadata
| Field | Value |
|---|---|
| Survey title | <name> |
| Designer | <BA name> |
| Date designed | <YYYY-MM-DD> |
| Decision / deliverable supported | <what decision this survey informs> |
| Target respondents | <role / team / group> |
| Estimated respondent count | <number or range> |
| Sampling approach | <census / random sample / purposive — note bias risk> |
| Expected response deadline | <YYYY-MM-DD> |
| Estimated completion time | <X minutes> |
| Accessibility constraints | <language, screen reader, print format, or None> |
| Confidentiality | <anonymous / confidential / identified> |

## 2. Survey Objectives
| ID | Objective | Decision it informs |
|---|---|---|
| OBJ-1 | <what we need to learn> | <the decision or deliverable this feeds> |
| OBJ-2 | … | … |

## 3. Question Bank
| Q ID | Section | Question text | Type | Scale / Options | Maps to objective |
|---|---|---|---|---|---|
| Q-01 | <section name> | <exact question wording> | <Likert / Multiple-choice / Open / Ranking / Binary / Matrix> | <scale anchors or option list> | OBJ-1 |
| Q-02 | … | … | … | … | … |

## 4. Scale Reference
| Scale label | Used in questions | Anchors / Options |
|---|---|---|
| <e.g., Agreement-5> | Q-01, Q-03, Q-07 | 1 = Strongly disagree, 2 = Disagree, 3 = Neutral, 4 = Agree, 5 = Strongly agree |
| <e.g., Frequency-4> | Q-05 | 1 = Never, 2 = Sometimes, 3 = Often, 4 = Always |

## 5. Distribution Note (for the human BA)
> **Note:** This section is addressed to the human BA who will administer this survey. The agent has designed the instrument only; distribution and collection are performed by the BA.

- **Recommended channel:** <email / embedded form / in-person paper / workshop hand-out>
- **Suggested subject line / introduction text:** <opening blurb for invitation>
- **Reminder cadence:** <e.g., one reminder 3 days before deadline>
- **Collection method:** <online form tool / paper scan / manual entry>
- **Response storage:** <where BA should store raw responses>

## 6. Analysis Plan
| Analysis ID | Question(s) | Analysis method | Output metric | Feeds decision / objective |
|---|---|---|---|---|
| AN-01 | Q-01, Q-03 | Mean + distribution chart | Average satisfaction score | OBJ-1 — determines whether feature met user expectations |
| AN-02 | Q-07 | Frequency % per option | Top-3 feature ranking | OBJ-2 — prioritization input |
| AN-03 | Q-10 | Qualitative theme coding | Verbatim themes (3–5) | OBJ-2 — surfaces unstructured improvement requests |

## 7. Risks and Assumptions
| ID | Item | Type (risk / assumption) | Mitigation / note |
|---|---|---|---|
| RA-01 | Response rate may fall below 40% | Risk | Add sponsor endorsement to invite; follow up once |
| RA-02 | Respondents are representative of the target group | Assumption | Validate list with stakeholder register before sending |
````
