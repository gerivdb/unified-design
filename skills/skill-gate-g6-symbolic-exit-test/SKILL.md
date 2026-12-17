---
type: skill
version: "1.0.0"
status: proposed
date: "2026-12-16"
intent_hash: 0xSKILL_GATE_G6_SYMBOLIC_EXIT_20261216
design_id: U-GG6
layer: L0
source: GATES_HIERARCHIQUES.md (Gate G6)
---

# Skill skill-gate-g6-symbolic-exit-test — Gate G6 (Test de sortie symbolique)

## Objet

Implémenter le Gate G6 du patron GATES_HIERARCHIQUES.md : Un livrable concret, idéalement un artefact qui a échoué avant, prouve la réussite.

## Règle

Métrique de succès = état mesuré, pas « fini »

## Anti-patterns bloqués

- Contournement du gate (G6) plutôt qu'arbitrage tracé
- Déclaration de succès sans critère de passage mesuré
- Mutation sans checkpoint/baseline préalable

## Référence ADR

- **ADR** : GATES_HIERARCHIQUES.md
- **IntentHash** : 0xSKILL_GATE_G6_SYMBOLIC_EXIT_20261216
- **Dépôt** : gerivdb/unified-design (L0-CANON)
- **Statut** : proposed
- **Màj requise si** : statut ADR passe à deprecated ou superseded.
