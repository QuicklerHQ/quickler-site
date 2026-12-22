#!/bin/bash
# Fails if src/css/q-tokens.css differs from the dashboard repo's generated copy (design/dist/site-tokens.css).
# Never hand-edit q-tokens.css: change design/tokens.json in the dashboard repo, run its build_tokens.py, then copy:
#   cp DASHBOARD/design/dist/site-tokens.css src/css/q-tokens.css
# Skips quietly when the dashboard repo is not next to this one (CI, a fresh clone).
here="$(cd "$(dirname "$0")/.." && pwd)"
for d in "${QUICKLER_DASHBOARD:-}" "$here/../quickler-dashboard" /home/claude/quickler-dashboard; do
  [ -n "$d" ] && [ -d "$d/.git" -o -d "$d/design" ] || continue
  tmp="$(mktemp)"; trap 'rm -f "$tmp"' EXIT
  if [ -f "$d/design/dist/site-tokens.css" ]; then cp "$d/design/dist/site-tokens.css" "$tmp"; label="$d/design/dist/site-tokens.css"
  else
    # the checkout may sit on a branch that does not hold the file yet: use the newest ref that does
    for ref in origin/main origin/design-tokens-2026-12-22; do
      if git -C "$d" cat-file -e "$ref:design/dist/site-tokens.css" 2>/dev/null; then git -C "$d" show "$ref:design/dist/site-tokens.css" > "$tmp"; label="$d@$ref"; break; fi
    done
  fi
  [ -s "$tmp" ] || continue
  if cmp -s "$tmp" "$here/src/css/q-tokens.css"; then echo "q-tokens.css matches $label"; exit 0; fi
  echo "q-tokens.css differs from $label (copy it again, never hand-edit)"; exit 1
done
echo "check-q-tokens: dashboard repo not found, skipped"; exit 0
