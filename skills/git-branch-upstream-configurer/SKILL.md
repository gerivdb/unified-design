---
name: git-branch-upstream-configurer
description: >
  Configure les upstreams manquants sur les branches locales git (set-upstream-to)
  uniquement si l'équivalent remote existe. Vérifie le dirty state avant opération.
version: "1.0.0"
status: active
layer: L0
intent_hash: 0xSKILL_GIT_BRANCH_UPSTREAM_CONFIGURER_20261211
triggers:
  - "configure upstream git"
  - "set upstream missing"
  - "git branch upstream missing"
inputs:
  - type: repo_path
    description: "Chemin absolu du dépôt git cible"
  - type: branch_name
    description: "Nom de la branche locale à configurer"
outputs:
  - type: upstream_configured
    description: "Branche avec upstream configuré"
  - type: proof_dax
    description: "Enregistrement DAX git_proofs"
tools:
  - python
  - git
artifacts:
  - path: .kilo/plans/ahead-behind-rapport.txt
    format: txt
  - path: .kilo/plans/taxonomy-audit.txt
    format: txt
governance:
  adr: ADR-GIT-UPSTREAM-REMEDIATION
  design: git-upstream-remediation
  primitive: git-upstream-config
  primitive: git-dirty-state-check
  citizen: git-upstream-sentinel
---
# Skill : Git Branch Upstream Configurer

## Description

Configure les upstreams manquants sur les branches locales git (`git branch --set-upstream-to=origin/<branche> <branche>`) uniquement si l'équivalent remote existe. Vérifie le dirty state avant toute opération (principe de précaution).

## When to use

- Une branche locale a un équivalent `origin/` mais aucun upstream configuré
- Avant tout push pour rendre visible l'état ahead/behind
- Lors de la remédiation des branches SKILLS

## Process

### ÉTAPE-1 — Vérification dirty state
```powershell
git status --short
git diff --stat
# Si non vide → bloquer, committer ou stash avant de continuer
```

### ÉTAPE-2 — Vérifier l'existence du remote
```powershell
git for-each-ref --format='%(refname:short)' refs/remotes/origin/ | Select-String "origin/<branche>"
```

### ÉTAPE-3 — Configurer l'upstream
```powershell
git branch --set-upstream-to=origin/<branche> <branche>
```

### ÉTAPE-4 — Enregistrer la preuve DAX
```powershell
python D:\DO\WEB\TOOLS\L1-INFRA\DAX\scripts\record_git_proof.py --repo SKILLS --branch <branche> --action upstream-config --status ok
```

## Usage

```powershell
# Configurer l'upstream sur une branche
git branch --set-upstream-to=origin/feat/bdcp-skills feat/bdcp-skills

# Vérifier
git branch -vv
```

## Anti-patterns

- Configurer un upstream sans vérifier l'existence du remote
- Opérer sur un dépôt dirty (changements non commités)
- Oublier l'enregistrement de preuve DAX

## References

- **Design** : `designs/git-upstream-remediation/design.yaml`
- **Primitive** : `primitives/git-upstream-config.yaml`
- **Primitive** : `primitives/git-dirty-state-check.yaml`
- **Citizen** : `citizens/git-upstream-sentinel/citizen.yaml`
