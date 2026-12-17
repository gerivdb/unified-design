---
type: ATOM
name: m3-tree
version: "1.0.0"
status: active
intent_hash: 0xATOM_M3_TREE_20261121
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

# Atome M3 TREE — Classe d'ingénierie topologique de décision

## Définition

M3 TREE est une classe d'ingénierie topologique de décision. Elle formalise une structure arborescente et fractale de la connaissance, des graphes de dépendances causales (ADMG) et des espaces latents. Alors que la *Branch* gère la dimension dynamique et temporelle de l'exécution, le *Tree* gère la dimension structurelle et spatiale de l'information.

Ce n'est pas un document lié à un projet spécifique : c'est une **classe d'ingénierie réutilisable** (type *driven-design*), applicable à tout système nécessitant une représentation hiérarchique, fractale et réversible de l'état d'exécution.

## Caractéristiques techniques

### Topologie fractale des connaissances
Les nœuds du M3 Tree représentent des atomes sémantiques, des PRD-MOCs ou des blocs de code validés, indexés et stockés dans les couches persistantes (DuckDB / HERMES / MIMIR). Chaque nœud possède un identifiant canonique immuable, évitant la duplication et assurant la cohérence instantanée entre les environnements.

### Propagation des états et tenseurs
Le M3 Tree permet le calcul de faisabilité et la projection tensorielle (CUBE-A) en parcourant les arêtes orientées de l'arbre, reliant les objectifs macroscopiques aux micro-routines d'exécution.

### Principe de réversibilité topologique
Tout état allumé par l'agent doit pouvoir être éteint par l'agent. Tout état éteint par l'agent doit pouvoir être rallumé par l'agent. L'agent ne quitte jamais une session avec une ressource dans un état intermédiaire non documenté.

### Règle d'or : « Ce que j'éteins, je le rallume »
Si l'agent arrête un processus (Chrome, pont TCP, worker, fichier), il doit impérativement le relancer avant de déclarer la mission terminée, sauf ordre explicite contraire de l'utilisateur.

## Invariants topologiques

| État | Origine | Règle |
|------|---------|-------|
| ALLUMÉ (par l'agent) | Agent a initié l'allumage | Obligation absolue de rallumer après avoir éteint |
| ALLUMÉ (par l'utilisateur) | Utilisateur a initié | Attendre l'instruction de l'utilisateur |
| ÉTEINT (par l'agent) | Agent a initié l'arrêt | Relancer immédiatement avant clôture |
| ÉTEINT (par l'utilisateur) | Utilisateur a initié | Ne pas relancer sans ordre |

## Transitions obligatoires

| De → Vers | Condition | Action requise |
|-----------|-----------|----------------|
| ÉTEINT (par moi) → ALLUMÉ | Après tout arrêt initié par l'agent | Relance immédiate avant clôture |
| ALLUMÉ → ÉTEINT | Ordre explicite utilisateur | Arrêt documenté + hash de l'état |
| ALLUMÉ → ALLUMÉ | Itération normale | Preuve brute (CDP, logs, hash) requise |

## Mécanisme d'application

L'engine M3TREE fonctionne comme un arbre de décision qui, avant toute clôture de session, interroge :
1. Quelles ressources ai-je allumées ?
2. Les ai-je toutes rallumées après les avoir éteintes ?
3. Quel est l'état actuel de chaque ressource (allumé/éteint) ?
4. Ai-je une preuve brute (log, CDP, hash) de l'état final ?

Si la réponse à l'une de ces questions est négative, la session n'est pas closable.

## Dépendances

- Aucun (classe d'ingénierie autonome, racine de l'arbre M3)

## Références

- M3 BRANCH : `unified-design/atoms/m3-branch.md` (primitive de ramification et d'exécution contextuelle)
- M3TREE (règle de gouvernance) : `ONTOLOGY/docs/M3-TREE-TIM1G.md` (instance opérationnelle locale sur ENV2)
