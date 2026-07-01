# Interview Guide — Output Template (customize per project)

Every output must be rendered in the exact structure below, in this order, using these headings. Tables are mandatory where specified; do not substitute prose. If a section has no entries, keep the heading and write `None recorded.` Do not add, rename, or reorder sections.

````markdown
# Interview Guide — <Interviewee Role>: <Engagement / Initiative Name>

## 1. Interview Metadata
| Field | Value |
|---|---|
| Interviewee role | <job title / stakeholder type: sponsor / SME / end-user / technical lead> |
| Interviewee name | <name or TBC> |
| Interviewer | <name, role> |
| Interview objective | <one sentence: what this interview must establish> |
| Date | <YYYY-MM-DD or TBC> |
| Time-box | <total minutes available> |
| Engagement / initiative | <project or initiative name> |
| Source artifacts | <stakeholder register ref, elicitation plan ref, domain brief ref> |

## 2. Objectives and Information Gaps
| Obj-ID | Objective | Gap it closes |
|---|---|---|
| Obj-01 | <what this interview must find out> | <named open question or gap from the elicitation plan / open-questions register> |
| Obj-02 | <second objective> | <gap> |

## 3. Question Sets
| Q-ID | Type | Question | Serves Obj-ID |
|---|---|---|---|
| Q-01 | [primary] | <open-ended, non-leading question> | Obj-01 |
| Q-02 | [probe] | <probing follow-up to Q-01 — surfaces detail, challenges assumptions, or explores edge cases> | Obj-01 |
| Q-03 | [probe] | <second probing follow-up to Q-01> | Obj-01 |
| Q-04 | [closing] | <summarising confirmation question for Obj-01 block> | Obj-01 |
| Q-05 | [primary] | <primary for second objective> | Obj-02 |
| Q-06 | [probe] | <probe for Q-05> | Obj-02 |
| Q-07 | [probe] | <second probe for Q-05> | Obj-02 |
| Q-08 | [closing] | <closing confirmation for Obj-02 block> | Obj-02 |

_Note: Every primary question must have at least two probes and one closing question. Generic questions not traceable to an Obj-ID are not acceptable._

## 4. Sequencing and Sensitive-Topic Notes
- **Opening block:** <which question IDs open the session and why — typically broad context-setting>
- **Rapport phase:** <which blocks establish rapport before sensitive topics are raised>
- **Sensitive / contentious topics:** <which Q-IDs carry sensitive content; placed after rapport — explain placement rationale>
- **Sequencing rationale:** <any non-obvious ordering decisions>
- **[CONTEXT CONFLICT] flags (if any):** <list any conflicts raised during question design — e.g., "[CONTEXT CONFLICT — Q-07 presumes decision X, but X is not confirmed]">

## 5. Time-Boxed Agenda
| Segment | Minutes | Focus |
|---|---|---|
| Introduction and ground rules | <n> | Introductions, purpose of session, consent to note-taking, confirm time-box |
| Context-setting | <n> | Broad background questions — which Q-IDs |
| <Objective block label> | <n> | Obj-01 questions: Q-01 through Q-04 |
| <Objective block label> | <n> | Obj-02 questions: Q-05 through Q-08 |
| Sensitive topics | <n> | Q-IDs covering sensitive or contentious areas |
| Wrap-up and next steps | <n> | Summarise key points, confirm follow-up actions, thank interviewee |
| **Total** | **<sum>** | Must equal the time-box in Metadata |

## 6. Pre-Interview Briefing
**Key context for the interviewer:**
<2–4 bullet points covering what the interviewer must know going in — domain background, prior decisions, relevant artifacts reviewed>

**Known sensitivities:**
<bullet list of topics that may be politically sensitive, emotionally charged, or technically contentious — and how to handle them>

**Must-ask items (non-negotiable):**
<bullet list of Q-IDs or topics that must be covered regardless of time — these are the minimum viable outcomes of the session>

**[CONTEXT CONFLICT] flags carried forward from question design:**
<list any flags raised in Section 4, with resolution guidance for the interviewer>

**If time runs short, drop these:**
<bullet list of Q-IDs that are lower priority and can be deferred to a follow-up>
````
