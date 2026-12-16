---
type: skill
version: "1.0.0"
status: proposed
date: "2026-12-16"
intent_hash: 0xSKILL_GATE_G5_ROLLBACK_20261216
design_id: U-GG5
layer: L0
source: GATES_HIERARCHIQUES.md (Gate G5)
---

# Skill skill-gate-g5-rollback — Gate G5 (Rollback disponible)

## Objet

Implémenter le Gate G5 du patron GATES_HIERARCHIQUES.md : À chaque gate, la commande de retour arrière est connue et testée.

## Règle

Commande de rollback connue et testée avant toute mutation

## Anti-patterns bloqués

- Contournement du gate (G5) plutôt qu'arbitrage tracé
- Déclaration de succès sans critère de passage mesuré
- Mutation sans checkpoint/baseline préalable

## Référence ADR

- **ADR** : GATES_HIERARCHIQUES.md
- **IntentHash** : 0xSKILL_GATE_G5_ROLLBACK_20261216
- **Dépôt** : gerivdb/unified-design (L0-CANON)
- **Statut** : proposed
- **Màj requise si** : statut ADR passe à deprecated ou superseded.
