# CI-style review for Windows PowerShell. Usage: .\review.ps1 [-Base origin/main]
param([string]$Base = "origin/main")

# Step 1: make the diff
$diff = git diff "$Base...HEAD"

# Step 2: pipe it into claude -p (no --bare, so CLAUDE.md, the subagent and the hook load)
$diff | claude -p "Use the code-reviewer subagent to review this diff." `
  --allowedTools "Read,Grep,Glob" --permission-mode dontAsk `
  --max-turns 8 --output-format json > review.json

# Step 3: print the text, fail the build when problems are found
$result = (Get-Content review.json -Raw | ConvertFrom-Json).result
Write-Output $result
if ($result -notmatch "No problems found") { exit 1 }
