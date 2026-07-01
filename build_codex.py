#!/usr/bin/env python3
"""
Build the Codex CLI distribution of the BA Agent Suite FROM the Claude reference repo.

Single source of truth = the Claude repo (default ~/Desktop/ba-agent-suite).
This script is mechanical: it transforms skills + specialist agents + reference docs
into Codex-native shapes under ./dist/. The platform-specific glue that is authored
by hand (dist/AGENTS.md and dist/skills/{ba,config,templates}) is NOT touched here.

Mapping:
  skills/<slug>/SKILL.md            -> dist/skills/<slug>/SKILL.md              (near-copy)
  skills/<slug>/{template,example}  -> dist/skills/<slug>/references/           (relocate)
  agents/aN-*.md (md+frontmatter)   -> dist/agents/aN-*.toml                    (md -> TOML agent)
  agents/a0-orchestrator.md         -> dist/reference/a0-orchestrator.md        (protocol doc; A0 = root)
  agents/{registry,control-overlays,skill-index,coverage-matrix,validation-scenarios,_template}.md
                                    -> dist/reference/                          (copy + path rewrite)
  agents/templates/*                -> dist/reference/templates/
  config.example.yaml               -> dist/config.example.yaml

Path-token rewrites (Claude -> Codex install layout):
  ${CLAUDE_PLUGIN_ROOT}/reference/  -> ~/.codex/ba-suite/reference/
  ${CLAUDE_PLUGIN_ROOT}/agents/     -> ~/.codex/ba-suite/reference/
  ${CLAUDE_PLUGIN_ROOT}/skills/     -> ~/.agents/skills/
  ${CLAUDE_PLUGIN_ROOT}             -> ~/.codex/ba-suite
"""
import os, re, shutil, sys, pathlib

HERE = pathlib.Path(__file__).resolve().parent
SRC = pathlib.Path(os.environ.get("SRC", os.path.expanduser("~/Desktop/ba-agent-suite")))
DST = HERE / "dist"

# Reference docs that live in agents/ in the Claude repo but are NOT real agents.
REF_DOCS = {"registry", "skill-index", "coverage-matrix", "control-overlays",
            "validation-scenarios", "_template"}
# a0 is realized as root behavior (AGENTS.md), not a spawnable agent -> keep only as a protocol doc.
A0 = "a0-orchestrator"

REWRITES = [
    (r"\$\{CLAUDE_PLUGIN_ROOT\}/reference/", "~/.codex/ba-suite/reference/"),
    (r"\$\{CLAUDE_PLUGIN_ROOT\}/agents/",    "~/.codex/ba-suite/reference/"),
    (r"\$\{CLAUDE_PLUGIN_ROOT\}/skills/",    "~/.agents/skills/"),
    (r"\$\{CLAUDE_PLUGIN_ROOT\}",            "~/.codex/ba-suite"),
]

def rewrite(text: str) -> str:
    for pat, rep in REWRITES:
        text = re.sub(pat, rep, text)
    return text

def split_frontmatter(md: str):
    """Return (frontmatter_dict_minimal, body). Parses only name/description/tools."""
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", md, re.DOTALL)
    if not m:
        return {}, md
    fm_raw, body = m.group(1), m.group(2)
    fm = {}
    for line in fm_raw.splitlines():
        mm = re.match(r"^(name|description)\s*:\s*(.*)$", line)
        if mm:
            fm[mm.group(1)] = mm.group(2).strip()
    return fm, body.lstrip("\n")

def toml_basic(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'

def toml_multiline(s: str) -> str:
    if "'''" in s:  # fall back to escaped basic multiline
        esc = s.replace("\\", "\\\\").replace('"""', '\\"\\"\\"')
        return '"""\n' + esc + '\n"""'
    return "'''\n" + s + "\n'''"

def build_skills():
    src_skills = SRC / "skills"
    out = DST / "skills"
    count = 0
    for slug_dir in sorted(p for p in src_skills.iterdir() if p.is_dir()):
        slug = slug_dir.name
        dest = out / slug
        # idempotent per-slug clean (leaves hand-authored ba/config/templates alone)
        if dest.exists():
            shutil.rmtree(dest)
        (dest).mkdir(parents=True)
        skillmd = slug_dir / "SKILL.md"
        if skillmd.exists():
            (dest / "SKILL.md").write_text(rewrite(skillmd.read_text(encoding="utf-8")), encoding="utf-8")
        refs = dest / "references"
        for extra in ("template.md", "example.md"):
            f = slug_dir / extra
            if f.exists():
                refs.mkdir(exist_ok=True)
                (refs / extra).write_text(rewrite(f.read_text(encoding="utf-8")), encoding="utf-8")
        count += 1
    return count

def build_agents():
    src_agents = SRC / "agents"
    out = DST / "agents"
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    count = 0
    for md in sorted(src_agents.glob("a*.md")):
        stem = md.stem
        if stem in REF_DOCS or stem == A0:
            continue
        if not re.match(r"^a\d+[a-z]?-", stem):  # only aN-* specialist files
            continue
        fm, body = split_frontmatter(md.read_text(encoding="utf-8"))
        name = fm.get("name", stem)
        desc = fm.get("description", "")
        body = rewrite(body)
        toml = (
            f"# BA Agent Suite — {name} (Codex subagent, generated from the Claude reference)\n"
            f"name = {toml_basic(name)}\n"
            f"description = {toml_basic(desc)}\n"
            f'sandbox_mode = "workspace-write"\n'
            f"developer_instructions = {toml_multiline(body)}\n"
        )
        (out / f"{name}.toml").write_text(toml, encoding="utf-8")
        count += 1
    return count

def build_reference():
    src_agents = SRC / "agents"
    out = DST / "reference"
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    # ref docs + a0 protocol
    for stem in sorted(REF_DOCS | {A0}):
        f = src_agents / f"{stem}.md"
        if f.exists():
            (out / f"{stem}.md").write_text(rewrite(f.read_text(encoding="utf-8")), encoding="utf-8")
    # A14 living-doc templates
    tsrc = src_agents / "templates"
    if tsrc.is_dir():
        tdst = out / "templates"
        tdst.mkdir()
        for f in sorted(tsrc.glob("*")):
            if f.is_file():
                (tdst / f.name).write_text(rewrite(f.read_text(encoding="utf-8")), encoding="utf-8")
    # config sample
    cfg = SRC / "config.example.yaml"
    if cfg.exists():
        (DST / "config.example.yaml").write_text(cfg.read_text(encoding="utf-8"), encoding="utf-8")
    return sorted(p.name for p in out.glob("*.md"))

def validate_toml():
    try:
        import tomllib
    except ImportError:
        return "tomllib unavailable — skipped"
    bad = []
    for t in (DST / "agents").glob("*.toml"):
        try:
            with open(t, "rb") as fh:
                tomllib.load(fh)
        except Exception as e:
            bad.append(f"{t.name}: {e}")
    return "all valid" if not bad else "INVALID:\n  " + "\n  ".join(bad)

def main():
    if not SRC.exists():
        sys.exit(f"Source repo not found: {SRC} (set SRC=/path/to/ba-agent-suite)")
    DST.mkdir(parents=True, exist_ok=True)
    n_sk = build_skills()
    n_ag = build_agents()
    refs = build_reference()
    print(f"Codex build -> {DST}")
    print(f"  skills:    {n_sk} (technique skills; glue skills ba/config/templates are hand-authored)")
    print(f"  agents:    {n_ag} specialist TOML files (A0 is root behavior, not an agent)")
    print(f"  reference: {len(refs)} docs {refs}")
    print(f"  toml validation: {validate_toml()}")
    # residual token check
    left = 0
    for p in DST.rglob("*"):
        if p.is_file() and p.suffix in (".md", ".toml", ".yaml"):
            if "CLAUDE_PLUGIN_ROOT" in p.read_text(encoding="utf-8", errors="ignore"):
                left += 1
    print(f"  residual ${{CLAUDE_PLUGIN_ROOT}} files: {left} (expect 0)")

if __name__ == "__main__":
    main()
