# Interview Guide — Worked Example (reference only)

````markdown
# Interview Guide — Claims Operations SME: NovaCare Claims Processing Redesign

## 1. Interview Metadata
| Field | Value |
|---|---|
| Interviewee role | Subject Matter Expert — Claims Operations |
| Interviewee name | R. Okafor |
| Interviewer | S. Mwangi, Senior BA |
| Interview objective | Understand the current manual adjudication sub-process, identify the most frequent failure modes, and confirm business rules that govern exception handling |
| Date | 2026-07-08 |
| Time-box | 60 minutes |
| Engagement / initiative | NovaCare Claims Processing Redesign — Phase 1 Discovery |
| Source artifacts | Stakeholder register v1.2 (A3), Elicitation Plan v0.3 (EP-002), Domain Brief (A1-NovaCare) |

## 2. Objectives and Information Gaps
| Obj-ID | Objective | Gap it closes |
|---|---|---|
| Obj-01 | Map the step-by-step manual adjudication sub-process as currently performed | GAP-04: no documented AS-IS flow for manual adjudication; inferred from legacy SOP only |
| Obj-02 | Identify the most frequent exception types and how they are resolved today | GAP-07: exception taxonomy missing; current-state error rates unknown |
| Obj-03 | Surface the business rules and decision criteria that govern exception routing | GAP-09: undocumented business rules — assumed to reside in SME tacit knowledge |
| Obj-04 | Understand the pain points and workarounds the team uses to cope with current system limitations | GAP-11: workaround inventory not started; needed to scope automation candidates |

## 3. Question Sets
| Q-ID | Type | Question | Serves Obj-ID |
|---|---|---|---|
| Q-01 | [primary] | Walk me through a typical claims adjudication from the moment a claim lands on your queue to the point where a decision is made — what does each step look like in practice? | Obj-01 |
| Q-02 | [probe] | Where in that flow do you find yourself switching between systems or re-entering data? | Obj-01 |
| Q-03 | [probe] | Are there steps in the process that work differently depending on the claim type or payer? How so? | Obj-01 |
| Q-04 | [closing] | If I described the process back to you as: receive → triage → review → decision → record — does that capture it, or are there stages I have missed? | Obj-01 |
| Q-05 | [primary] | What kinds of claims most often require manual intervention rather than straight-through processing? | Obj-02 |
| Q-06 | [probe] | For those exception types, roughly how often do you see them — daily, weekly, in peaks? | Obj-02 |
| Q-07 | [probe] | When an exception is escalated, what information is usually missing or ambiguous that caused it to leave straight-through processing? | Obj-02 |
| Q-08 | [closing] | Are there exception types that you feel are preventable upstream — and if so, where would the fix need to happen? | Obj-02 |
| Q-09 | [primary] | When you are deciding how to route or resolve an exception, what are the key criteria you are applying — and where are those criteria written down, if anywhere? | Obj-03 |
| Q-10 | [probe] | Can you walk me through a real example where the routing decision was not straightforward? What made it difficult? | Obj-03 |
| Q-11 | [probe] | Are there criteria that different team members apply differently — and how does the team resolve those inconsistencies? | Obj-03 |
| Q-12 | [closing] | If I had to write down the top three decision rules for exception routing, what would they be? | Obj-03 |
| Q-13 | [primary] | What workarounds has the team developed to get the job done that the system does not officially support? | Obj-04 |
| Q-14 | [probe] | How much time would you estimate those workarounds add to processing a claim compared to a clean straight-through case? | Obj-04 |
| Q-15 | [probe] | If you could remove one friction point from the process today, what would have the biggest impact on throughput or error rates? | Obj-04 |
| Q-16 | [closing] | Is there anything about how the team actually operates day-to-day that I would not see just by reading the SOP or the system logs? | Obj-04 |

_Note: Q-13 through Q-16 cover the sensitive area of undocumented workarounds — placed last, after rapport established through Obj-01 and Obj-02 blocks._

## 4. Sequencing and Sensitive-Topic Notes
- **Opening block:** Q-01 through Q-04 (Obj-01 — broad process walk-through). This invites narrative and establishes the interviewee as the expert; no pressure, no sensitive territory.
- **Rapport phase:** Obj-01 and Obj-02 blocks together. By Q-08 the interviewee has been speaking freely for ~25 minutes — rapport should be well established.
- **Sensitive / contentious topics:** Q-13 through Q-16 (undocumented workarounds and unofficial practices). These imply the official SOP may not reflect reality and could feel like a compliance question. Placed last — after 40+ minutes of neutral, expert-affirming conversation. Interviewer should frame Q-13 explicitly as "things the team has had to figure out to get the work done" rather than "deviations."
- **Sequencing rationale:** Obj-03 (business rules) placed before Obj-04 (workarounds) because surfacing the rules first primes the interviewee to notice where rules are absent or inconsistently applied — which naturally leads into the workaround conversation.
- **[CONTEXT CONFLICT] flags (if any):** None raised during question design. Note: Domain Brief (A1-NovaCare) references a "claims routing matrix" — if R. Okafor confirms this document exists and is current, GAP-09 may be partially closed without further question design; interviewer should probe on its currency and completeness.

## 5. Time-Boxed Agenda
| Segment | Minutes | Focus |
|---|---|---|
| Introduction and ground rules | 5 | Introductions, purpose of session, consent to note-taking, confirm 60-minute time-box |
| Context-setting — current process | 15 | Obj-01 questions: Q-01 through Q-04 |
| Exception types and frequency | 10 | Obj-02 questions: Q-05 through Q-08 |
| Business rules and routing criteria | 12 | Obj-03 questions: Q-09 through Q-12 |
| Workarounds and pain points | 12 | Obj-04 questions: Q-13 through Q-16 |
| Wrap-up and next steps | 6 | Summarise key points, confirm follow-up artifacts needed, agree on review of any documents R. Okafor can share |
| **Total** | **60** | Matches time-box |

## 6. Pre-Interview Briefing
**Key context for the interviewer:**
- NovaCare processes ~4,200 claims/week; ~18% go to manual adjudication. The redesign aims to reduce that to <8% via rules automation (source: project charter v1.1).
- The legacy system (ClaimsTrack 3.2) has a known rules engine limitation that prevents conditional routing on more than two criteria simultaneously — this is a confirmed technical constraint (A1-NovaCare, Section 4.2). Do not present it as a hypothesis; reference it as a known fact if it comes up.
- R. Okafor has 11 years in claims operations and is the informal team lead for the manual adjudication unit. She is highly knowledgeable and likely to go into depth; the interviewer should feel confident applying the time-box.

**Known sensitivities:**
- The team developed undocumented workarounds after a failed system upgrade in 2023 that left the rules engine partially broken. Some staff may feel those workarounds reflect negatively on the team or expose compliance gaps. Frame Q-13 as "operational adaptations" rather than "policy deviations."
- There is an open performance issue between the operations manager and one claims reviewer that the BA is aware of — do not invite commentary on individual team members' performance; redirect if raised.

**Must-ask items (non-negotiable):**
- Q-01 (complete AS-IS walk-through — core deliverable for GAP-04)
- Q-09 + Q-12 (business rules — must have at least a first-pass taxonomy before process mapping workshop; covers GAP-09)
- Q-13 (workaround inventory — directly determines automation scope)

**[CONTEXT CONFLICT] flags carried forward from question design:**
- None active. Monitor during session: if R. Okafor references a "claims routing matrix" as current and accurate, raise with the BA lead before GAP-09 is marked closed — the document's last-modified date and ownership must be confirmed.

**If time runs short, drop these:**
- Q-06 (frequency of exception types — useful but can be captured via system log pull post-interview)
- Q-14 (time estimate for workarounds — directional figure only; will be validated in process mapping workshop)
````

_This is a reference example only. Copy the structure and section order; replace all content with engagement-specific material._
