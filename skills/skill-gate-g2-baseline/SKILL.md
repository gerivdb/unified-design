---
type: skill
version: "1.0.0"
status: proposed
date: "2026-12-16"
intent_hash: 0xSKILL_GATE_G2_BASELINE_20261216
design_id: U-GG2
layer: L0
source: GATES_HIERARCHIQUES.md (Gate G2)
---

# Skill skill-gate-g2-baseline — Gate G2 (Baseline)

## Objet

Implémenter le Gate G2 du patron GATES_HIERARCHIQUES.md : L'outil de mesure existe ET tourne sur l'état initial avant la première mutation.

## Règle

On ne déplace rien sans l'outil qui mesure

## Anti-patterns bloqués

- Contournement du gate (G2) plutôt qu'arbitrage tracé
- Déclaration de succès sans critère de passage mesuré
- Mutation sans checkpoint/baseline préalable

## Référence ADR

- **ADR** : GATES_HIERARCHIQUES.md
- **IntentHash** : 0xSKILL_GATE_G2_BASELINE_20261216
- **Dépôt** : gerivdb/unified-design (L0-CANON)
- **Statut** : proposed
- **Màj requise si** : statut ADR passe à deprecated ou superseded.
