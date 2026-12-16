---
type: skill
version: "1.0.0"
status: proposed
date: "2026-12-16"
intent_hash: 0xSKILL_GATE_G3_EXPLICIT_GATES_20261216
design_id: U-GG3
layer: L0
source: GATES_HIERARCHIQUES.md (Gate G3)
---

# Skill skill-gate-g3-explicit-gates — Gate G3 (Gates explicites)

## Objet

Implémenter le Gate G3 du patron GATES_HIERARCHIQUES.md : Chaque phase se termine par une décision continue / ajuster / rollback, avec critères de passage écrits à l'avance.

## Règle

Critères de passage définis avant l'exécution, pas après

## Anti-patterns bloqués

- Contournement du gate (G3) plutôt qu'arbitrage tracé
- Déclaration de succès sans critère de passage mesuré
- Mutation sans checkpoint/baseline préalable

## Référence ADR

- **ADR** : GATES_HIERARCHIQUES.md
- **IntentHash** : 0xSKILL_GATE_G3_EXPLICIT_GATES_20261216
- **Dépôt** : gerivdb/unified-design (L0-CANON)
- **Statut** : proposed
- **Màj requise si** : statut ADR passe à deprecated ou superseded.
