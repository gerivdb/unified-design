---
type: skill
version: "1.0.0"
status: proposed
date: "2026-12-16"
intent_hash: 0xSKILL_GATE_G7_WATCHER_20261216
design_id: U-GG7
layer: L0
source: GATES_HIERARCHIQUES.md (Gate G7)
---

# Skill skill-gate-g7-watcher — Gate G7 (Watcher ≠ Guardian)

## Objet

Implémenter le Gate G7 du patron GATES_HIERARCHIQUES.md : La détection continue est non-bloquante ; seuls les points de décision bloquent.

## Règle

Détection continue non-bloquante, points de décision bloquants uniquement

## Anti-patterns bloqués

- Contournement du gate (G7) plutôt qu'arbitrage tracé
- Déclaration de succès sans critère de passage mesuré
- Mutation sans checkpoint/baseline préalable

## Référence ADR

- **ADR** : GATES_HIERARCHIQUES.md
- **IntentHash** : 0xSKILL_GATE_G7_WATCHER_20261216
- **Dépôt** : gerivdb/unified-design (L0-CANON)
- **Statut** : proposed
- **Màj requise si** : statut ADR passe à deprecated ou superseded.
