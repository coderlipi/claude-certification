#!/usr/bin/env bash
# CI-style review: send a diff to Claude Code in headless mode.
# Usage: ./review.sh [base-branch]     (default: origin/main)
set -euo pipefail

BASE="${1:-origin/main}"

# Step 1: make the diff (a file for the demo, git in real CI)
if [ -f sample.diff ] && [ "${USE_SAMPLE:-0}" = "1" ]; then
  git_diff() { cat sample.diff; }
else
  git_diff() { git diff "$BASE"...HEAD; }
fi

# Step 2: pipe the diff into claude -p. No --bare, so CLAUDE.md,
# the subagent and the hook all load. Read-only tools, a turn limit, JSON out.
git_diff | claude -p \
  "Use the code-reviewer subagent to review this diff." \
  --allowedTools "Read,Grep,Glob" \
  --permission-mode dontAsk \
  --max-turns 8 \
  --output-format json > review.json

# Step 3: print the text, and fail the build if Claude found problems
jq -r '.result' review.json
if jq -e '.result | test("No problems found")' review.json > /dev/null; then
  exit 0
fi
echo "Review found problems." >&2
exit 1
