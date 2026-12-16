---
type: skill
version: "1.0.0"
status: proposed
date: "2026-12-16"
intent_hash: 0xSKILL_GATE_G4_SUB_GATES_20261216
design_id: U-GG4
layer: L0
source: GATES_HIERARCHIQUES.md (Gate G4)
---

# Skill skill-gate-g4-sub-gates — Gate G4 (Sous-gates)

## Objet

Implémenter le Gate G4 du patron GATES_HIERARCHIQUES.md : Aucun segment de travail ne dépasse ~2h sans point de décision.

## Règle

Point de décision obligatoire toutes les 2h maximum

## Anti-patterns bloqués

- Contournement du gate (G4) plutôt qu'arbitrage tracé
- Déclaration de succès sans critère de passage mesuré
- Mutation sans checkpoint/baseline préalable

## Référence ADR

- **ADR** : GATES_HIERARCHIQUES.md
- **IntentHash** : 0xSKILL_GATE_G4_SUB_GATES_20261216
- **Dépôt** : gerivdb/unified-design (L0-CANON)
- **Statut** : proposed
- **Màj requise si** : statut ADR passe à deprecated ou superseded.
