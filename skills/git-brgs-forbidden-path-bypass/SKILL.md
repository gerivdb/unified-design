---
name: git-brgs-forbidden-path-bypass
description: >
  Orchestre le contournement systématique des forbidden paths du pre-push
  BRGS par création d'une branche propre depuis main, ne transportant que les
  fichiers cibles de la modification à livrer.
version: "1.0.0"
status: active
intent_hash: 0xSKILL_GIT_BRGS_FORBIDDEN_PATH_BYPASS_20261214
layer: L0
triggers:
  - "push bloqué par forbidden paths"
  - "BRGS blocked"
  - "branche propre depuis main"
  - "contournement forbidden paths"
inputs:
  - type: repo_root
    description: "Racine du repo git cible"
  - type: branche_origine
    description: "Branche de travail contenant les modifications à livrer"
  - type: chemins_cibles
    description: "Liste des fichiers cibles à inclure dans la branche de livraison"
outputs:
  - type: branche_livraison
    description: "Nom de la branche feat créée depuis main"
  - type: rapport_execution
    description: "Rapport d'exécution (fichiers commités, guards BRGS, hash SHA-256, timestamp UTC)"
tools:
  - git
  - yaml_parser
  - pre-commit
artifacts:
  - path: reports/brgs-bypass-*.md
    format: markdown
  - path: reports/brgs-bypass-*.json
    format: json
governance:
  adr: ADR-099-git-atomic-commit
  design: brgs-forbidden-path-bypass
  workflow: workflow-brgs-forbidden-path-bypass
  rule: push-bloque-forbidden-paths-brgs
---

# Skill : Git BRGS Forbidden Path Bypass

## Description

Orchestre le contournement systématique des forbidden paths du pre-push BRGS
(Behind CDP / KIVA-CLI workflow) par création d'une branche propre depuis
`main`, ne transportant que les fichiers cibles de la modification à livrer.
Les forbidden paths préexistants (PRD-MOC/, INTENTS/, docs/, .githooks/,
.github/, etc.) restent en dehors de la branche de livraison.

## When to use

- Le pre-push BRGS rejette une branche à cause de forbidden paths
  préexistants sans rapport avec la livraison en cours.
- Il faut pousser une modification sans modifier les fichiers forbidden
  (zone rouge HITL).
- L'interdiction d'utiliser `git push --no-verify` est en vigueur.

## Procédure

1. **Stasher** les modifications préexistantes non liées :
   `git stash push -m "preexisting-<date>"`.
2. **Créer une branche propre depuis `main`** :
   `git checkout main && git checkout -b feat/<jurisdiction>-<slug>-<id>`.
3. **Récupérer uniquement les fichiers cibles** depuis la branche d'origine :
   `git checkout <branche-origine> -- <chemins-cibles>`.
4. **Commiter atomiquement** (≤ 3 fichiers liés, message conventional).
5. **Pousser** : les 4 guards BRGS (remote, ancestry, forbidden paths,
   prefix feat/) passent sans violation.
6. **Laisser le stash en attente** (non commité ; HITL séparé).

## Invariants

- Interdit d'utiliser `git push --no-verify`.
- Interdit de modifier les fichiers forbidden paths (zone rouge HITL).
- Un seul sujet par branche feat, préfixée `feat/`.
- Branche créée depuis `main` uniquement.
- Les 4 guards BRGS doivent passer à chaque push.

## Références

- Design : `designs/brgs-forbidden-path-bypass.yaml`
  (IntentHash `0xBRGS_FORBIDDEN_PATH_BYPASS_20261214`)
- Workflow : `workflows/workflow-brgs-forbidden-path-bypass.md`
- Règle CTULU : `.kilo/rules/push-bloque-forbidden-paths-brgs.md`
- Règle git atomic : `gerivdb/GOVERNANCE-HUB/ADR/ADR-099-git-atomic-commit`
