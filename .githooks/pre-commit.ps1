#!/usr/bin/env pwsh
$errs = @()
$pat = 'ghp_[A-Za-z0-9]{36}|gho_[A-Za-z0-9]{36}|AKIA[0-9A-Z]{16}|-----BEGIN[ A-Z]+PRIVATE KEY-----|sk-[A-Za-z0-9]{20,}|xox[bp]-[A-Za-z0-9-]+'
$staged = & git diff --cached --name-only 2>$null
foreach ($f in $staged) {
  if (Test-Path $f) {
    $m = Select-String -Path $f -Pattern $pat -EA SilentlyContinue
    if ($m) { $errs += "SECRET in $f" }
  }
}
foreach ($f in $staged) {
  if (Test-Path $f) {
    $sz = (Get-Item $f).Length
    if ($sz -gt 5MB -and $f -notmatch '\.gitattributes$') { $errs += "LARGE($([math]::Round($sz/1MB,2))MB) $f" }
  }
}
foreach ($f in $staged) { if ($f -match 'node_modules/|\.venv/|__pycache__/') { $errs += "VENDOR $f" } }
foreach ($f in $staged) { if ($f -match '(\.DS_Store|Thumbs\.db|desktop\.ini)$') { $errs += "OS_JUNK $f" } }

# Vérification règle skill-citizen-prealable : interdiction des scripts inline/processus ad hoc
# quand un Skill ou Citizen existant couvre le besoin.
$stagedList = ($staged -join ' ')
$skillCheck = & python "D:\DO\WEB\TOOLS\L0-CANON\unified-design\scripts\verify-skill-citizen-prealable.py" --staged-files $stagedList 2>$null
if ($LASTEXITCODE -ne 0) {
  $errs += "SKILL_CITIZEN_PREALABLE: script inline ou processus ad hoc détecté malgré un Skill/Citizen existant"
}

# Vérification règle no-cycle-m3-tree : interdiction de cycle dans le graphe M3 TREE
$cycleCheck = & pwsh -ExecutionPolicy Bypass -File "D:\DO\WEB\TOOLS\L0-CANON\GOVERNANCE-HUB\m3-branch\scripts\verify-no-cycle-m3-tree.ps1" 2>$null
if ($LASTEXITCODE -ne 0) {
  $errs += "NO_CYCLE_M3_TREE: cycle détecté dans le graphe de dépendances inter-dépôts"
}

# Vérification règle loopx-compatibility : interdiction d'antilope LOOPX
$loopxCheck = & pwsh -ExecutionPolicy Bypass -File "D:\DO\WEB\TOOLS\L0-CANON\GOVERNANCE-HUB\m3-branch\scripts\verify-loopx-compatibility.ps1" 2>$null
if ($LASTEXITCODE -ne 0) {
  $errs += "LOOPX_COMPATIBILITY: antilope LOOPX détectée (cycle dans le graphe M3 TREE)"
}

if ($errs.Count -gt 0) {
  Write-Host "PRE-COMMIT REJECTED:"
  $errs | ForEach-Object { Write-Host "  $_" }
  exit 1
}
exit 0