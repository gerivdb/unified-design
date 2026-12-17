# Workflow — BRGS Contournement Forbidden Paths (Branche Propre depuis main)

**IntentHash** : `0xWORKFLOW_BRGS_FORBIDDEN_PATH_BYPASS_20261214`
**Design** : `designs/brgs-forbidden-path-bypass.yaml`
**Skill** : `git-brgs-forbidden-path-bypass`

---

## Déclencheur

Le pre-push BRGS bloque une branche de travail à cause de forbidden paths
préexistants (PRD-MOC/, INTENTS/, docs/, .githooks/, .github/, etc.) sans
rapport avec la modification à livrer.

## Étapes

### ÉTAPE-1 — Constater le blocage forbidden paths

Le push est rejeté par BRGS en raison d'au moins un forbidden path présent
dans l'arbre de la branche, même si ce fichier n'est pas modifié par la
session en cours.

### ÉTAPE-2 — Stasher les modifications préexistantes

```powershell
git stash push -m "preexisting-<date-YYYYMMDD>"
```

Les modifications non liées à la livraison actuelle sont mises de côté. Elles
ne seront pas commitées dans cette branche (traitement HITL séparé).

### ÉTAPE-3 — Créer une branche propre depuis main

```powershell
git checkout main
git checkout -b feat/<jurisdiction>-<slug>-<id>
```

La branche doit suivre la taxonomie `type/jurisdiction-slug-id` avec préfixe
`feat/`.

### ÉTAPE-4 — Récupérer uniquement les fichiers cibles

```powershell
git checkout <branche-origine> -- <chemin-cible-1> <chemin-cible-2> <chemin-cible-3>
```

Seuls les fichiers directement concernés par la modification à livrer sont
récupérés. Maximum 3 fichiers liés (règle Git Atomic Commit).

### ÉTAPE-5 — Commiter atomiquement

```powershell
git add <fichiers-cibles>
git commit -m "feat(<epic>): <description brève>"
```

### ÉTAPE-6 — Vérifier les 4 guards BRGS avant push

1. **Remote** : `git remote -v` correspond au repo attendu.
2. **Ancestry** : `git log origin/main --oneline -5` confirme que le distant
   n'a pas été écrasé.
3. **Forbidden paths** : aucun chemin forbidden (PRD-MOC/, INTENTS/, docs/,
   .githooks/, .github/, etc.) dans l'arbre de la branche.
4. **Prefix feat/** : le nom de branche commence par `feat/`.

### ÉTAPE-7 — Pousser

```powershell
git push origin feat/<jurisdiction>-<slug>-<id>
```

Interdit d'utiliser `--no-verify` ou `--force`.

### ÉTAPE-8 — Laisser le stash en attente

Le stash reste non commité. Les modifications préexistantes relèvent d'un
HITL séparé, jamais intégré à cette branche de livraison.

## Arbre de décision

```
Push bloqué par forbidden paths ?
├── OUI → Appliquer ÉTAPES 1-8 (branche propre depuis main)
└── NON → Push direct sur la branche de travail (guards BRGS vérifiés)
```

## Preuve matérielle

Pour chaque exécution, produire :
- Hash SHA-256 du contenu de la branche poussée
- Horodatage UTC de l'exécution
- Liste des fichiers commités (≤ 3 liés)
- Confirmation des 4 guards BRGS passés

## Anti-patterns bloquants

- Utiliser `git push --no-verify` pour forcer le passage BRGS
- Modifier un fichier forbidden path pour le faire disparaître de la branche
- Intégrer des modifications préexistantes non liées dans la branche de livraison
- Créer une branche sans préfixe `feat/`

## Références

- **Design** : `designs/brgs-forbidden-path-bypass.yaml` (IntentHash
  `0xBRGS_FORBIDDEN_PATH_BYPASS_20261214`)
- **Règle CTULU** : `.kilo/rules/push-bloque-forbidden-paths-brgs.md`
- **Règle git atomic** : `gerivdb/GOVERNANCE-HUB/ADR/ADR-099-git-atomic-commit`
- **Règle BDCP/KIVA** : `gerivdb/GOVERNANCE-HUB/.kilocode/rules/bdcp-kiva-workflow.md`
- **Preuve de validation** : Gericode branche `feat/kilo-modes-identites-env2`
  poussée sans violation forbidden path (14 fichiers `.kilo/identities/*`).
