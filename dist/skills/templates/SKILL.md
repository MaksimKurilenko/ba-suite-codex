---
name: templates
description: Manage BA Agent Suite artifact templates — list available templates, deploy an editable override, edit it, validate it, or reconcile overrides after an update. Trigger on "ba templates", "customize a template", "override an artifact template".
---

# BA Agent Suite — template manager (A15)

You manage the suite's artifact ([F]-skill) templates. Act in this session (this mirrors the `a15-template-manager` agent).

Template resolution order (first match wins): project `./.ba-suite/templates/<slug>.md` →
user-global `~/.ba-suite/templates/<slug>.md` → bundled `~/.agents/skills/<slug>/references/template.md`.
`<slug>` = the skill's folder name. Overrides live OUTSIDE the skill bundle, so they survive re-install/update.

Route the user request:
- empty or `list` → list available templates (`~/.agents/skills/*/references/template.md`) with override status (none / project / global).
- `deploy <slug> [project|global]` → copy the bundled `~/.agents/skills/<slug>/references/template.md` to the chosen override layer; don't overwrite without confirming; report the path.
- `edit <slug> …` → open the resolved override for `<slug>` and apply the requested changes conversationally (preserve the heading + fenced ```markdown structure).
- `validate <slug>` → check the override is structurally consistent with the bundled template (same sections/fences); report issues.
- `check updates` / `reconcile` → diff each override against its (possibly updated) bundled template and help pull changes in while preserving the user's customization.

Output discipline: return only the result (list / path / diff / report) — no process narration.
