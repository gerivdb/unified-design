---
type: ATOM
name: m3-branch
version: "1.0.0"
status: active
intent_hash: 0xATOM_M3_BRANCH_20261121
shard_id: "G"
turn_counter: "1"
timestamp: "2026-11-21T23:00:00Z"
wal_reference: "0x243"
stratum: "L0-CANON"
domain: "engineering-class"
invariants:
  friction: 0.0
  entropy: 0.0
---

# Atome M3 BRANCH — Classe d'ingénierie de ramification et d'exécution contextuelle

## Définition

M3 BRANCH est une classe d'ingénierie de ramification et d'exécution contextuelle. Elle représente un flux d'exécution isolé et séquentiel au sein de l'architecture M3. À l'instar d'une branche de versioning conceptuel (mais non git), elle permet de cloisonner un espace de travail décisionnel, un plan d'action ou un ensemble de modifications d'état (patches, scripts, inférences) sans impacter la ligne principale (`main` ou tronc SSoT).

Ce n'est pas un document lié à un projet spécifique : c'est une **classe d'ingénierie réutilisable** (type *driven-design*), applicable à tout système nécessitant une exécution cloisonnée, traçable et mergable.

## Caractéristiques techniques

### Isolation des contextes
Chaque M3 Branch maintient son propre espace de variables, son registre d'entrées/sorties et ses pointeurs d'état transitoires. Les branches peuvent s'exécuter en parallèle sans s'impacter mutuellement.

### Pointeurs Merkle (WAL 0x243)
Toute modification effectuée sur une branche est signée par une empreinte Merkle unique, garantissant la traçabilité infalsifiable des décisions de l'agent. Chaque commit sur une branche produit un hash qui scelle l'état à cet instant.

### Merge et résolution de conflits (Aufhebung)
La fusion d'une M3 Branch vers le tronc central s'effectue par l'intermédiaire de portes de validation déterministes (gardiens CHECK / G-PROOF). Si un écart non documenté est détecté, la fusion est rejetée par défaut (zéro tolérance pour les faux positifs).

## Cycle de vie d'une branche M3

| État | Description | Transition autorisée |
|------|-------------|---------------------|
| Créée | Branche instanciée, vide | → En cours |
| En cours | Exécution active, modifications en cours | → Testée / Abandonnée |
| Testée | Code validé, tests passés (rc=0) | → Prête à merger |
| Prête à merger | Attend validation du gardien | → Mergée / Rejetée |
| Mergée | Fusionnée dans le tronc | → Archivée |
| Rejetée | Conflit non résolu, écart non documenté | → Corrigée / Supprimée |
| Archivée | Branche fermée, historique conservé | — (terminal) |

## Règles de fusion (merge)

1. **Code de retour machine égal à zéro** sur le nœud d'exécution (ENV2 ou équivalent)
2. **Preuve brute** (CDP, logs, hash SHA-256) du fonctionnement effectif
3. **Validation du gardien CHECK / G-PROOF** : aucun écart non documenté
4. **Écriture WAL** (hash/commit) après succès

Si l'une de ces conditions n'est pas remplie, la fusion est rejetée.

## Dépendances

- M3 TREE : `unified-design/atoms/m3-tree.md` (structure arborescente parent)

## Références

- M3 TREE : `unified-design/atoms/m3-tree.md` (primitive hiérarchique et arborescente)
- M3TREE (règle de gouvernance) : `ONTOLOGY/docs/M3-TREE-TIM1G.md` (instance opérationnelle locale sur ENV2)
- M3 Branch versioning : `L3-CITIZENS/VEX/m3-branch-versioning.md` (inventaire des branches v1, v2, v3, v3-keep-x)
