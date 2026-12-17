---
name: git-ahead-behind-auditor
description: >
  Audite l'état ahead/behind de chaque branche locale git vs origin/main.
  Produit un rapport horodaté UTC avec les comptes de commits en avance et en retard.
version: "1.0.0"
status: active
layer: L0
intent_hash: 0xSKILL_GIT_AHEAD_BEHIND_AUDITOR_20261211
triggers:
  - "audit ahead behind git"
  - "git divergence report"
  - "branche en retard origin/main"
inputs:
  - type: repo_path
    description: "Chemin absolu du dépôt git cible"
  - type: remote_name
    description: "Nom du remote (défaut: origin)"
outputs:
  - type: ahead_behind_report
    description: "Rapport ahead/behind par branche avec timestamp UTC"
tools:
  - python
  - git
artifacts:
  - path: .kilo/plans/ahead-behind-rapport.txt
    format: txt
governance:
  adr: ADR-GIT-UPSTREAM-REMEDIATION
  design: git-upstream-remediation
  primitive: git-ahead-behind-audit
  citizen: git-upstream-sentinel
---
# Skill : Git Ahead/Behind Auditor

## Description

Audite l'état ahead/behind de chaque branche locale git vs origin/main. Calcule le nombre de commits en avance (ahead) et en retard (behind) pour chaque branche, et produit un rapport horodaté UTC.

## When to use

- Avant toute opération de push ou merge
- En début de session pour connaître l'état des branches
- Pour détecter les branches en retard vs origin/main

## Process

### ÉTAPE-1 — Fetch origin
```powershell
git fetch origin
```

### ÉTAPE-2 — Calculer ahead/behind par branche
```powershell
$out = @()
foreach ($b in (git branch --format='%(refname:short)')) {
    $ahead = (git rev-list --count origin/main..$b 2>$null).Trim()
    $behind = (git rev-list --count $b..origin/main 2>$null).Trim()
    $track = (git for-each-ref --format='%(upstream:short)' refs/heads/$b 2>$null).Trim()
    if (-not $track) { $track = "(aucun)" }
    $out += "{0,-45} | ahead={1,-5} behind={2,-5} | track={3}" -f $b, $ahead, $behind, $track
}
$out | Out-File -FilePath .kilo/plans/ahead-behind-rapport.txt -Encoding UTF8
```

### ÉTAPE-3 — Enregistrer la preuve DAX
```powershell
python D:\DO\WEB\TOOLS\L1-INFRA\DAX\scripts\record_git_proof.py --repo SKILLS --branch <branche> --action audit --status ok
```

## Usage

```powershell
# Générer le rapport
git fetch origin
# puis exécuter le script d'audit ci-dessus

# Consulter
Get-Content .kilo/plans/ahead-behind-rapport.txt
```

## Anti-patterns

- Oublier le `git fetch origin` avant le calcul (données obsolètes)
- Ne pas enregistrer la preuve DAX
- Ignorer les branches avec `behind > 0`

## References

- **Design** : `designs/git-upstream-remediation/design.yaml`
- **Primitive** : `primitives/git-ahead-behind-audit.yaml`
- **Citizen** : `citizens/git-upstream-sentinel/citizen.yaml`
