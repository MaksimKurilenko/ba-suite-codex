# Survey Design — Worked Example (reference only)

````markdown
# Survey — Post-Feature Satisfaction: Claims Portal Self-Service Module

## 1. Survey Metadata
| Field | Value |
|---|---|
| Survey title | Claims Portal Self-Service — Post-Launch Satisfaction Survey |
| Designer | M. Kurilenko (Lead BA) |
| Date designed | 2026-06-01 |
| Decision / deliverable supported | D-22 — Phase-2 feature backlog prioritization; benefit-realization report BR-04 |
| Target respondents | Broker users (fleet and retail) who have used the self-service module at least once since launch |
| Estimated respondent count | 120–150 |
| Sampling approach | Census — all active broker portal users on the distribution list; no sampling bias expected as population is fully enumerated |
| Expected response deadline | 2026-06-15 |
| Estimated completion time | 8 minutes |
| Accessibility constraints | English only; must be screen-reader compatible (WCAG 2.1 AA) |
| Confidentiality | Confidential — responses stored without identifying info; firm type and volume band retained for cross-tab |

## 2. Survey Objectives
| ID | Objective | Decision it informs |
|---|---|---|
| OBJ-1 | Measure overall broker satisfaction with the self-service module | D-22 — whether Phase-2 investment is warranted; BR-04 baseline |
| OBJ-2 | Identify the top pain points and unmet needs in the current module | D-22 — Phase-2 feature backlog prioritization |
| OBJ-3 | Assess whether the module has reduced broker phone contact with ops | BR-04 — volume reduction benefit hypothesis |
| OBJ-4 | Surface any usability barriers not captured in analytics | D-22 — UX backlog items |

## 3. Question Bank
| Q ID | Section | Question text | Type | Scale / Options | Maps to objective |
|---|---|---|---|---|---|
| Q-01 | Overall experience | Overall, how satisfied are you with the Claims Portal self-service module? | Likert | Agreement-5 (see Scale Reference) | OBJ-1 |
| Q-02 | Overall experience | Compared to the previous claims process, the self-service module has saved me time. | Likert | Agreement-5 | OBJ-1, OBJ-3 |
| Q-03 | Overall experience | I would recommend the self-service module to a colleague at another brokerage. | Likert | Agreement-5 | OBJ-1 |
| Q-04 | Phone contact | Since using the self-service module, how often do you still need to call the claims ops team for matters the portal should handle? | Likert | Frequency-4 (see Scale Reference) | OBJ-3 |
| Q-05 | Phone contact | If you called ops in the past 4 weeks, what was the primary reason? (Select all that apply.) | Multiple-choice | Status update not visible / Document upload failed / Policy not found / Error message unclear / Other (specify) | OBJ-3, OBJ-4 |
| Q-06 | Features | Which self-service features do you use most often? (Rank top 3.) | Ranking | FNOL submission / Claim status tracking / Document upload / Policy lookup / Contact log / Batch submission | OBJ-2 |
| Q-07 | Features | Which feature would most improve your experience if we added or improved it in the next release? | Multiple-choice | Batch document upload / Email notifications / Mobile app access / Downloadable status report / CRM integration / Other (specify) | OBJ-2 |
| Q-08 | Usability | I can complete a new FNOL submission without needing help or reference materials. | Likert | Agreement-5 | OBJ-4 |
| Q-09 | Usability | The portal is easy to navigate even if I haven't used it for several weeks. | Likert | Agreement-5 | OBJ-4 |
| Q-10 | Open feedback | What is the single biggest frustration or barrier you experience with the current module? | Open | (free text — max 300 characters) | OBJ-2, OBJ-4 |
| Q-11 | Open feedback | Is there anything else you would like us to know about your experience? | Open | (free text — max 300 characters) | OBJ-1, OBJ-2 |

## 4. Scale Reference
| Scale label | Used in questions | Anchors / Options |
|---|---|---|
| Agreement-5 | Q-01, Q-02, Q-03, Q-08, Q-09 | 1 = Strongly disagree, 2 = Disagree, 3 = Neutral, 4 = Agree, 5 = Strongly agree |
| Frequency-4 | Q-04 | 1 = Never, 2 = Rarely (once a month or less), 3 = Sometimes (a few times a month), 4 = Often (weekly or more) |

## 5. Distribution Note (for the human BA)
> **Note:** This section is addressed to the human BA who will administer this survey. The agent has designed the instrument only; distribution and collection are performed by the BA.

- **Recommended channel:** Email invite with embedded survey link (SurveyMonkey or Microsoft Forms); do not use plain-text attachment — completion rate drops significantly.
- **Suggested subject line / introduction text:** "Help shape the next Claims Portal release — 8-minute survey (closes 15 June)" — body should mention sponsor name (S. Weber, Head of Claims) to signal legitimacy.
- **Reminder cadence:** One reminder email on Day 5 (2026-06-06) to non-responders; do not send more than one reminder.
- **Collection method:** Online form with anonymised response export (CSV); firm type and volume band collected via Q-00 screening question added by BA before distribution.
- **Response storage:** Export raw CSV to research-repo://surveys/2026-06-claims-selfservice/ immediately after close; do not store PII alongside responses.

## 6. Analysis Plan
| Analysis ID | Question(s) | Analysis method | Output metric | Feeds decision / objective |
|---|---|---|---|---|
| AN-01 | Q-01, Q-02, Q-03 | Mean score + distribution (% per band) | Overall satisfaction index (mean of Q-01, Q-02, Q-03) | OBJ-1 — go/no-go for Phase-2 investment; BR-04 baseline satisfaction |
| AN-02 | Q-04 | Frequency % per option | % still calling ops for self-service-eligible tasks | OBJ-3 — phone-volume reduction hypothesis; compared against ops call log |
| AN-03 | Q-05 | Frequency % per option (multi-select) | Top 3 residual contact reasons | OBJ-3 — identifies gap between portal capability and broker expectation |
| AN-04 | Q-06 | Rank aggregation (mean rank per feature) | Most-used feature ranking (top 3) | OBJ-2 — validates current investment priorities |
| AN-05 | Q-07 | Frequency % per option | Top requested Phase-2 feature | OBJ-2 — Phase-2 backlog prioritization input |
| AN-06 | Q-08, Q-09 | Mean score + distribution | Usability sub-scores (learnability, return-use ease) | OBJ-4 — UX backlog items; flags if <3.5 mean on either item |
| AN-07 | Q-10, Q-11 | Qualitative theme coding (open coding, 3–5 themes) | Verbatim theme summary with representative quotes | OBJ-2, OBJ-4 — supplements quantitative findings; surfacing blind spots |
| AN-08 | Q-01 × Q-06 (cross-tab) | Cross-tabulation by broker volume band | Satisfaction difference: fleet vs retail brokers | OBJ-1 — identifies if persona-specific Phase-2 work is warranted |

## 7. Risks and Assumptions
| ID | Item | Type | Mitigation / note |
|---|---|---|---|
| RA-01 | Response rate may fall below 40% if no sponsor endorsement | Risk | Include S. Weber's name in invite; follow up once on Day 5 |
| RA-02 | Fleet brokers may be over-represented (more motivated to respond) | Risk | Cross-tab Q-01 by volume band (AN-08); flag if N < 20 for retail segment |
| RA-03 | Respondents are active portal users (non-users excluded by definition) | Assumption | Survey is designed for satisfaction measurement, not adoption measurement; non-user perspective is out of scope |
| RA-04 | Firm type and volume band data must be added as a screening question (Q-00) by the BA before distribution | Assumption | BA to add Q-00 before fielding: "Which of the following best describes your brokerage? Fleet (10+ claims/month) / Retail (<10 claims/month)" |
````
