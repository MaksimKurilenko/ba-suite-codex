---
name: config
description: Manage the BA Agent Suite config (requirements sources + artifact output). Use to init a config.yaml, show the resolved config with connection status, or validate it. Trigger on "ba config", "configure sources", "where to save artifacts".
---

# BA Agent Suite — configuration

You manage the suite's `config.yaml` (requirements sources + artifact output). Act in this session.

Config resolution: project `./.ba-suite/config.yaml` merged OVER user-global `~/.ba-suite/config.yaml`
(project keys win; arrays replaced). The sample lives at `~/.codex/ba-suite/config.example.yaml`.
The config holds **locations only — never tokens** (external auth is a Codex MCP server's concern; see `~/.codex/config.toml`).

Route the user request:
- `init [project|global]` (if unspecified, ask which) → copy `~/.codex/ba-suite/config.example.yaml` to
  `./.ba-suite/config.yaml` (project) or `~/.ba-suite/config.yaml` (global); do NOT overwrite an existing
  file without confirming; report the path and tell the user to fill it.
- `show` → load + merge both configs and print the resolved result; for each `sources.*` and
  `artifacts.publish.*` target, report connection status: `connected` if a working MCP integration is
  reachable, else `unreachable — local fallback`.
- `validate` → parse the YAML, confirm only known top-level keys (`project`, `sources`, `artifacts`) are
  present, and report any problems.

Output discipline: return only the result (path / resolved config + status / validation report) — no process narration.
