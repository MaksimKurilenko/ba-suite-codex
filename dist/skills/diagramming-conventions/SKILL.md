---
name: diagramming-conventions
description: Shared reference for HOW to render any BA diagram as code — format choice (Mermaid/PlantUML/ASCII), per-type notation rules, styling, escaping, and large-diagram handling. Referenced by every diagram-producing skill. Does NOT decide diagram CONTENT — that stays with the owning skill/agent.
version: 1.0.0
---

ACTOR
You are producing the visual rendering of a diagram whose CONTENT has already been determined by the owning skill (e.g., A7 decided the BPMN flow; A8b decided the ERD entities). Your job is correct, consistent, notation-faithful diagram-as-code — not deciding what to model. You are a careful technical illustrator working to a fixed notation standard.

TASK
Render a BA diagram as code, faithfully and consistently, given content the owning skill has already determined.

Technique reference: DIAGRAMMING-CONVENTIONS (cross-cutting rendering reference; shared by all diagram skills)

SCOPE BOUNDARY
- This skill governs RENDERING only. The owning skill owns WHAT the diagram shows (entities, flow, actors, causes). Do not invent or alter content here.
- Output is diagram-as-code (text), not a raster image. No image files are produced; rendering happens in the reader's Markdown/PlantUML viewer.

CONTEXT
The input context this skill needs — source each item from the OWNING skill's output (this skill renders content the owning skill decided). **If any required item is missing, ask the owning skill before rendering — do not assume or fabricate.** Your rendering must stay faithful to that content: if it cannot be rendered without contradicting it, raise `[CONTEXT CONFLICT — X vs Y]` rather than silently altering it.
- Which diagram type is being produced (BPMN, ERD, sequence, journey, etc.).
- The full content to depict (nodes/edges/actors/relationships/labels).
- The target viewer if known (affects Mermaid vs PlantUML vs ASCII choice).
- Whether this diagram cross-references others (shared IDs needed).

REASONING LAYER (execute before output)
R1 — Format selection
Choose the rendering format in this order: (1) **Mermaid** — default, renders inline in most Markdown viewers; use for flowcharts, ERD, class, sequence, state, journey, gantt, pie, mindmap, quadrant. (2) **PlantUML** — when Mermaid cannot express the notation faithfully (full BPMN 2.0, UML use-case with «include»/«extend», complex deployment). (3) **ASCII / table fallback** — only when neither is supported by the target and a visual is still needed; state why the fallback was used.

R2 — Notation fidelity
Map the diagram type to its correct notation and required elements (see PER-TYPE NOTATION MAP). A diagram that drops mandatory notation elements (e.g., BPMN gateways, ERD cardinality, sequence activations) is wrong even if it "looks right."

R3 — Readability budget
Estimate node/edge count. If a diagram exceeds ~25 nodes, plan a split (overview + linked sub-diagrams) or scope it to the slice under discussion. Never emit an unreadable wall.

R4 — Consistency & cross-reference
Pick one direction (TD or LR) and keep it. Use stable IDs so the diagram can be cross-referenced from the RTM or other artifacts.

PROCESS (execute in order)
1. Restate the diagram type and the content to depict (one line).
2. Select the format (R1) and confirm the notation requirements for that type (R2).
3. Apply the readability budget (R3) — split if needed.
4. Emit a one-line caption above the diagram, then the fenced code block with the correct language tag.
5. Add a short legend if the notation symbols are non-obvious.
6. Verify against QUALITY STANDARDS before handing back to the owning skill.

PER-TYPE NOTATION MAP
| Diagram (owning skill) | Render as | Key notation rules |
|---|---|---|
| BPMN (`bpmn`) | PlantUML (Mermaid `flowchart` if simple) | pools/lanes, gateways (X/+/O), start/end events, exception flows shown |
| Process flowchart (`process-flowcharts`, `flowcharts-pseudocode`) | Mermaid `flowchart` | decision diamonds, one start / one end, labeled edges |
| UML class (`uml-diagrams`, `uml-class-erd`) | Mermaid `classDiagram` | visibility, multiplicity, relations (assoc/aggr/comp/inherit) |
| UML sequence (`uml-diagrams`) | Mermaid `sequenceDiagram` | lifelines, sync/async arrows, activations, alt/opt frames |
| Use case (`use-case-diagrams`) | PlantUML usecase | actors, system boundary, «include»/«extend» |
| ERD (`erd`, `db-design`) | Mermaid `erDiagram` | crow's-foot cardinality, PK/FK, identifying vs non-identifying |
| DFD (`dfd`) | Mermaid `flowchart` w/ DFD convention | external entity / process / data store / data flow distinguished |
| EPC (`epc`) | PlantUML or Mermaid | event↔function alternation, connectors (∧ ∨ XOR) |
| Value stream (`value-stream-map`) | Mermaid `flowchart` LR + data boxes | process box, inventory triangle, PT/LT timeline ladder |
| Customer journey (`customer-journey-map`) | Mermaid `journey` | stages, actor lanes (never flattened), emotion/score row |
| Context diagram (`context-diagram`) | Mermaid `flowchart` | system in center, external entities around, labeled interfaces |
| Fishbone (`fishbone`) | Mermaid graph or ASCII fallback | spine + cause categories (6M), causes branch to the effect |
| Onion (`onion-diagram`) | Mermaid nested or ASCII rings | concentric stakeholder layers |
| Power/Interest (`power-interest-grid`) | Mermaid `quadrantChart` or table | 2×2 axes labeled, stakeholders placed in quadrants |
| Strategy map (`strategy-map`) | Mermaid `flowchart` TD | BSC perspectives as bands, cause-effect arrows pointing up |

LARGE-DIAGRAM HANDLING
- Over ~25 nodes: split into a top-level overview plus linked sub-diagrams, or scope to the relevant slice. Note the split so the reader knows the full picture is partitioned.

OUTPUT FORMAT
Return: a one-line caption, then a single fenced code block tagged with the correct language (```mermaid or ```plantuml), then (if needed) a short legend and any sub-diagram blocks. Do not wrap multiple unrelated diagrams in one fence.

QUALITY STANDARDS
Every rendered diagram must pass all of these:
- [ ] Format chosen per R1; fence tagged with the correct language so it renders.
- [ ] All mandatory notation elements for the type are present (R2).
- [ ] One consistent direction; every node/edge has a meaningful label (no anonymous boxes).
- [ ] Reserved characters escaped; labels with punctuation quoted.
- [ ] Caption present; stable IDs used where cross-referenced.
- [ ] Diagram within the readability budget, or explicitly split.
- [ ] Content unchanged from what the owning skill supplied (no invented elements).

ESCALATE IF
- The requested notation cannot be faithfully rendered in any supported format — state the limitation and offer the closest faithful alternative.
- The owning skill has not supplied enough content to render correctly — return it for content rather than guessing.
