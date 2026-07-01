# User Stories — Output Template (customize per project)

Present results as a markdown table. One row per user story.

| USER STORY | USER STORY DESCRIPTION | USER STORY ACCEPTANCE CRITERIA | DEPENDENCIES |
|---|---|---|---|
| Story [N]: [Name In Title Case] | As a [role], <br> I would like [capability], <br> So that [value/outcome] | AC_[N]_[M]. Given [precondition], <br> And [precondition], <br> When [trigger], <br> Then [system response], <br> And [system response] | To be implemented AFTER: Story [X] <br> To be implemented TOGETHER WITH: Story [Y] |

Formatting rules:
- USER STORY column: Format as Story [sequential number]: [Story Name In Title Case]. Story names use title case (capitalize main words).
- USER STORY DESCRIPTION column: Always end the "As a [role]" line with a comma. Always end the "I would like [capability]" line with a comma. "So that [value]" is the closing line. Use line breaks (<br>) between lines.
- USER STORY ACCEPTANCE CRITERIA column: Enumerate each AC as AC_[story number]_[ac number] (e.g., AC_1_1, AC_1_2). Each AC starts on a new line. Use Gherkin structure: Given / And / When / Then / And. Highlight all UI messages in italics and in quotes. Highlight UI elements (buttons, fields, CTAs) by name. Cover all three AC types per story where applicable: main flow (happy path), alternative flows, exceptions (business rules, system constraints, validation, edge cases).
- DEPENDENCIES column: For sequential dependency: To be implemented AFTER: Story [N]. For parallel dependency: To be implemented TOGETHER WITH: Story [N]. Leave blank if no dependencies.
