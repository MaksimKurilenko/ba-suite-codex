# BA Agent Suite — Codex build

Codex CLI distribution of the [BA Agent Suite](https://github.com/MaksimKurilenko/ba-agent-suite),
**generated from the Claude reference repo** (single source of truth). The Claude plugin repo stays
untouched as the reference; this folder holds the Codex-native transform + installer.

- **A0 orchestrator** = root-session behavior (via `AGENTS.md`), spawns specialists at depth 1.
- **16 specialist agents** (A1–A15) → Codex subagent TOML files.
- **178 technique skills** + 3 glue skills (`ba`, `config`, `templates`) → Codex `SKILL.md` skills.
- **Reference docs** (registry, control-overlays, skill-index, coverage-matrix, A0 protocol, A14 templates).

> 📖 **Пользовательский гайд:** [docs/USER-GUIDE.md](docs/USER-GUIDE.md) — установка, вызов, команды-скиллы, агенты, конфигурация и шаблоны.

## Layout
```
ba-agent-suite-codex/
  build_codex.py        # regenerate dist/ from the Claude reference (SRC=~/Desktop/ba-agent-suite)
  install-codex.sh      # install dist/ at user level (~/.codex + ~/.agents/skills)
  uninstall-codex.sh    # remove it
  dist/                 # the built Codex payload
    agents/             # aN-*.toml specialist subagents (no A0 — it's root)
    skills/             # <slug>/SKILL.md (+ references/) — 178 technique + ba/config/templates
    reference/          # a0-orchestrator.md, registry.md, control-overlays.md, skill-index.md,
                        #   coverage-matrix.md, validation-scenarios.md, templates/
    AGENTS.md           # A0 orchestration + output discipline (installed as a managed block)
    config.example.yaml # sources + artifact output (locations only, never tokens)
```

## Access (private repo)
This repository is **private**. To install, a teammate must first have read access:
- ask the owner to add them as a **collaborator** (GitHub → repo → Settings → Collaborators), or be a member of the org that owns it;
- have git set up for GitHub over **SSH** (an SSH key added to their GitHub account) — the clone URL below is SSH.

## Install
Requires the Codex CLI (2026+; native subagents + skills).
```
git clone git@github.com:MaksimKurilenko/ba-suite-codex.git
cd ba-suite-codex
./install-codex.sh
```
This writes:
- `~/.codex/agents/aN-*.toml` — specialist subagents
- `~/.agents/skills/<slug>/` — skills
- `~/.codex/ba-suite/reference/` — reference docs + `config.example.yaml`
- a managed block in `~/.codex/AGENTS.md`

## Use (in Codex)
- Orchestrated: `$ba <your BA request>` — A0 classifies, picks a C1–C35 chain, spawns specialists.
  (Or just describe a BA task in natural language — `AGENTS.md` routes it to A0.)
- A specific specialist: ask Codex to use it by name, e.g. `use the a8a-nfr agent to specify performance and security NFRs`.
- Config: `$config init project` · `$config show` · `$config validate`
- Templates: `$templates list` · `$templates deploy <slug> project` · `$templates edit <slug> …`

## External systems (optional)
The suite reads sources / publishes artifacts only when a runtime connector exists. Configure a Codex MCP
server in `~/.codex/config.toml` (e.g. `[mcp_servers.atlassian]`). With none configured, everything works
against the local folder (`artifacts.local_path`, default `./ba-artifacts`), with `[SOURCE UNREACHABLE]` /
`[PUBLISH SKIPPED]` notes.

## Rebuild after the reference changes
```
SRC=~/Desktop/ba-agent-suite ./build_codex.py && ./install-codex.sh
```
`build_codex.py` regenerates the mechanical parts (skills, agent TOML, reference). The hand-authored glue
(`dist/AGENTS.md`, `dist/skills/{ba,config,templates}`) is preserved across rebuilds.

## Notes / caveats
- Codex skills path is `~/.agents/skills` (user) / `.agents/skills` (repo); agents live in `~/.codex/agents`.
  Verify against your Codex version if invocation doesn't pick them up.
- `agents.max_depth` defaults to `1` — enough for root-A0 → specialist. Keep specialists from spawning further.
