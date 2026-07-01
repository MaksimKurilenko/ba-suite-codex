#!/usr/bin/env bash
# Install the BA Agent Suite (Codex build) at USER level.
#   agents    -> ~/.codex/agents/
#   skills    -> ~/.agents/skills/
#   reference -> ~/.codex/ba-suite/reference/  (+ config.example.yaml)
#   AGENTS.md -> a managed block appended to ~/.codex/AGENTS.md (idempotent)
# Re-run any time after ./build_codex.py to refresh.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DIST="$ROOT/dist"
[ -d "$DIST" ] || { echo "dist/ not found — run ./build_codex.py first"; exit 1; }

CODEX_AGENTS="$HOME/.codex/agents"
SKILLS="$HOME/.agents/skills"
REF="$HOME/.codex/ba-suite/reference"
AGENTS_MD="$HOME/.codex/AGENTS.md"

mkdir -p "$CODEX_AGENTS" "$SKILLS" "$REF" "$HOME/.codex/ba-suite"

# 1) Specialist agents (TOML)
cp -f "$DIST"/agents/*.toml "$CODEX_AGENTS"/

# 2) Skills (per-slug replace)
for d in "$DIST"/skills/*/; do
  name="$(basename "$d")"
  rm -rf "${SKILLS:?}/$name"
  cp -R "$d" "$SKILLS/$name"
done

# 3) Reference docs + config sample
rm -rf "$REF"; mkdir -p "$REF"
cp -R "$DIST"/reference/* "$REF"/
[ -f "$DIST/config.example.yaml" ] && cp -f "$DIST/config.example.yaml" "$HOME/.codex/ba-suite/config.example.yaml"

# 4) AGENTS.md managed block (idempotent: strip old block, append fresh)
touch "$AGENTS_MD"
tmp="$(mktemp)"
awk 'BEGIN{skip=0}
     /<!-- BA-AGENT-SUITE:BEGIN/{skip=1}
     skip==0{print}
     /BA-AGENT-SUITE:END -->/{skip=0}' "$AGENTS_MD" > "$tmp"
# drop trailing blank lines, then append the fresh block
sed -e :a -e '/^\n*$/{$d;N;ba}' "$tmp" > "$AGENTS_MD" 2>/dev/null || cp "$tmp" "$AGENTS_MD"
printf '\n' >> "$AGENTS_MD"
cat "$DIST/AGENTS.md" >> "$AGENTS_MD"
rm -f "$tmp"

echo "Installed BA Agent Suite (Codex):"
echo "  agents:    $(ls "$CODEX_AGENTS"/a*.toml 2>/dev/null | wc -l | tr -d ' ') TOML -> $CODEX_AGENTS"
echo "  skills:    $(ls -d "$SKILLS"/*/ 2>/dev/null | wc -l | tr -d ' ') -> $SKILLS"
echo "  reference: $(ls "$REF"/*.md 2>/dev/null | wc -l | tr -d ' ') docs -> $REF"
echo "  AGENTS.md: managed block written -> $AGENTS_MD"
echo
echo "Try it in Codex:  \$ba write functional requirements and user stories for a password-reset module"
