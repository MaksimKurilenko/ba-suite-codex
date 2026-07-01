# Customer Journey Map — Worked Example (reference only)

````markdown
# Customer Journey Map — First-Time SaaS Buyer: Self-Serve Trial to Paid Conversion

## 1. Metadata
| Field | Value |
|---|---|
| Persona | Solo founder / small-team buyer evaluating project-management SaaS |
| Scenario / goal | Discover tool, trial it, convert to paid within 14 days |
| Scope | Landing page visit → First paid invoice |
| Channels in scope | Marketing site, web app, email, in-product messaging, sales chat |
| Decision this supports | Q3 growth roadmap prioritization — which friction to remove first |
| Business owner | K. Patel (Head of Growth) |
| Analyst | M. Kurilenko (BA) |
| Evidence sources | Amplitude funnel Q1-2026, 18 user interviews, Zendesk tickets, NPS 2026-03 |
| Version | v1.0 |
| Status | Reviewed |

## 2. Stages and Touchpoints
| ID | Stage | Touchpoint | Channel | Owning team | System(s) |
|---|---|---|---|---|---|
| STG-01 | Discover | Marketing landing page | Web | Marketing | Webflow, GA4 |
| STG-02 | Sign up | Trial sign-up form | Web | Growth | Auth0, Postgres |
| STG-03 | Activate | First-session onboarding | Web app | Product | App, Intercom |
| STG-04 | Evaluate | Days 2–13 feature usage + team invites | Web app + email | Product + Lifecycle | App, Customer.io |
| STG-05 | Convert | Paywall + checkout | Web | Growth | Stripe, App |
| STG-06 | First bill | Invoice delivery + first support need | Email + support | Finance + CS | Stripe, Zendesk |

## 3. Customer Actions, Thoughts, and Emotions
| ID | Stage | Customer action | Thought / question | Emotion (1–5) | Evidence |
|---|---|---|---|---|---|
| ACT-01 | STG-01 | Lands from Google search | "Is this for teams like mine?" | 3 Neutral | Heatmap; bounce 44% |
| ACT-02 | STG-02 | Signs up with Google SSO | "Do I trust this enough to give it my calendar?" | 3 Cautious | Amplitude sign-up funnel |
| ACT-03 | STG-03 | Creates first project | "What do I do first?" | 4 Hopeful | Onboarding completion 62% |
| ACT-04 | STG-04 | Tries to invite teammate | "Will this send spam?" | 2 Anxious | Interview quotes (6 of 18) |
| ACT-05 | STG-04 | Hits feature gate on export | "Is this trial-limited or plan-limited?" | 2 Frustrated | Support ticket cluster TK-2026-03 |
| ACT-06 | STG-05 | Reaches paywall on day 14 | "Why can't I keep my data if I delay?" | 2 Pressured | NPS verbatims 2026-03 |
| ACT-07 | STG-06 | Receives invoice, can't find receipt | "Where are my billing details?" | 3 Mild friction | Zendesk tag billing-receipt |

## 4. Pain Points and Moments of Truth
| ID | Stage | Pain point / moment | Type | Metric / proxy | Impact on outcome |
|---|---|---|---|---|---|
| PP-01 | STG-01 | Landing page lacks team-size segmentation | Friction | Bounce 44%; session duration 38s | Drop-off before sign-up |
| PP-02 | STG-03 | Onboarding does not pick a template based on role | Moment-of-truth | Activation 62% vs target 80% | Activation gap |
| PP-03 | STG-04 | Team invite copy reads like cold outreach | Friction | 31% of invited teammates never click | Weak viral loop |
| PP-04 | STG-04 | Feature gates not labelled "trial" vs "paid plan" | Friction | Support tickets 47 in Q1 | Frustration + churn signal |
| PP-05 | STG-05 | No "save my data for 30 days" option at paywall | Moment-of-truth | 18% of churners cite this in exit survey | Lost conversion |
| PP-06 | STG-06 | First invoice lacks downloadable tax receipt | Friction | 22 tickets / month | Finance friction post-conversion |

## 5. Diagram
```mermaid
journey
    title First-Time SaaS Buyer Journey
    section Discover
      Lands from search: 3: Buyer
      Scans pricing page: 3: Buyer
    section Sign up
      Sign up via Google SSO: 3: Buyer
    section Activate
      Creates first project: 4: Buyer
      Completes onboarding checklist: 4: Buyer
    section Evaluate
      Invites teammate: 2: Buyer
      Hits feature gate: 2: Buyer
    section Convert
      Reaches paywall on day 14: 2: Buyer
      Enters card and pays: 3: Buyer
    section First bill
      Receives invoice email: 3: Buyer
      Requests tax receipt: 2: Buyer
```

## 6. Opportunity Themes and Improvements
| ID | Linked pain IDs | Theme | Intervention type | Hypothesis | Owner | Pilot or rollout |
|---|---|---|---|---|---|---|
| OPP-01 | PP-01, PP-02 | Role-aware onboarding | Product | If we branch onboarding by role, activation rises from 62% to 75% in 90 days | Product | A/B pilot 50% traffic |
| OPP-02 | PP-03 | Humanized team-invite flow | Content | If invite copy is first-person with context, teammate click rate rises from 69% to 80% | Lifecycle | Full rollout |
| OPP-03 | PP-04 | Clear trial vs plan labelling | Product + content | Labelling gates reduces confusion tickets by 50% | Product | Full rollout |
| OPP-04 | PP-05 | Data-preservation paywall option | Policy + product | Offering 30-day data hold increases trial-to-paid by 3 pp | Growth | Pilot 20% |
| OPP-05 | PP-06 | Self-serve tax receipt | Process | Auto-generated receipt cuts finance tickets by 70% | Finance + Eng | Full rollout |

## 7. Measurement Plan
| Metric | Baseline | Target | Source | Review cadence | Owner |
|---|---|---|---|---|---|
| Landing → sign-up rate | 3.8% | 5.0% by 2026-09-30 | GA4 | Weekly | Marketing |
| Activation rate (day 1) | 62% | 75% by 2026-09-30 | Amplitude | Weekly | Product |
| Teammate invite acceptance | 69% | 80% by 2026-08-15 | App DB | Bi-weekly | Lifecycle |
| Trial-to-paid conversion | 11.2% | 14.2% by 2026-10-31 | Stripe + App | Monthly | Growth |
| Billing-receipt tickets | 22 / mo | < 7 / mo by 2026-07-31 | Zendesk | Monthly | CS |

## 8. Review and Sign-off
- **Reviewers:** K. Patel (Growth), Product Lead, CS Lead, Finance Ops
- **Validation evidence:** 18 interviews Feb–Mar 2026; Amplitude funnel cross-check; NPS verbatims
- **Sign-off status:** Approved — 2026-04-19
- **Change control:** Confluence /growth/cjm/trial-to-paid-v1.0
````
