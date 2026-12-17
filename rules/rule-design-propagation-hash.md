---
type: rule
version: "1.0.0"
status: proposed
date: "2026-12-16"
intent_hash: 0xRULE_DESIGN_PROPAGATION_HASH_20261216
---

# Règle KiloCode — Propagation design avec hash SHA-256

## Objectif

Imposer qu'aucun fichier de design ou d'ingénierie ne soit propagé vers NEXUS ou REPO-STANDARDS sans vérification du hash SHA-256 identique entre source et cible.

## Déclencheur

Toute opération de propagation (copie, synchronisation) d'un fichier depuis `unified-design/` vers `NEXUS` ou `REPO-STANDARDS`.

## Règles obligatoires

### R-1 — Hash SHA-256 obligatoire

Avant toute déclaration de propagation réussie, le hash SHA-256 du fichier source doit être calculé et comparé au hash SHA-256 du fichier cible. Les deux doivent être identiques.

### R-2 — Preuve de propagation

Chaque propagation doit consigner :
- Une entrée dans `proofs` de DAX (action=`rule_propagation`)
- Une entrée dans `git_proofs` de DAX (repo=`gerivdb/NEXUS` et repo=`gerivdb/REPO-STANDARDS`)
- Le hash SHA-256 du fichier propagé

### R-3 — Pas de propagation sans preuve

Il est interdit de déclarer "propagé" sans preuve matérielle (hash SHA-256 identique + entrée DAX).

### R-4 — Ordre d'exécution

1. Calcul du hash SHA-256 source
2. Copie vers la cible
3. Calcul du hash SHA-256 cible
4. Vérification d'identité des hashes
5. Enregistrement des preuves DAX
6. Déclaration de propagation réussie

## Anti-patterns bloqués

- Déclarer "propagé" sans vérification du hash SHA-256 à la cible
- Copier un fichier sans enregistrer la preuve dans DAX
- Propager vers un seul repos (NEXUS ou REPO-STANDARDS) sans l'autre

## Référence ADR

- **ADR** : ADR-DESIGN-PROPAGATION-HASH.md (à créer)
- **IntentHash** : 0xRULE_DESIGN_PROPAGATION_HASH_20261216
- **Dépôt** : gerivdb/unified-design (L0-CANON)
- **Statut** : proposed
- **Màj requise si** : statut ADR passe à deprecated ou superseded
