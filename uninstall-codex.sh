#!/usr/bin/env bash
# Remove the BA Agent Suite (Codex build) from USER level.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DIST="$ROOT/dist"
CODEX_AGENTS="$HOME/.codex/agents"
SKILLS="$HOME/.agents/skills"
AGENTS_MD="$HOME/.codex/AGENTS.md"

# 1) agents we installed (match by dist filenames if available, else aN-*.toml)
if [ -d "$DIST/agents" ]; then
  for f in "$DIST"/agents/*.toml; do rm -f "$CODEX_AGENTS/$(basename "$f")"; done
else
  rm -f "$CODEX_AGENTS"/a*.toml
fi

# 2) skills we installed
if [ -d "$DIST/skills" ]; then
  for d in "$DIST"/skills/*/; do rm -rf "${SKILLS:?}/$(basename "$d")"; done
fi

# 3) reference dir + config sample
rm -rf "$HOME/.codex/ba-suite"

# 4) strip the AGENTS.md managed block
if [ -f "$AGENTS_MD" ]; then
  tmp="$(mktemp)"
  awk 'BEGIN{skip=0}
       /<!-- BA-AGENT-SUITE:BEGIN/{skip=1}
       skip==0{print}
       /BA-AGENT-SUITE:END -->/{skip=0}' "$AGENTS_MD" > "$tmp"
  mv "$tmp" "$AGENTS_MD"
fi

echo "Removed BA Agent Suite (Codex) from ~/.codex and ~/.agents/skills."
