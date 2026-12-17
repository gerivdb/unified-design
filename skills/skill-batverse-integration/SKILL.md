---
type: skill
version: "1.0.0"
status: proposed
date: "2026-12-16T06:09:47Z"
intent_hash: 0xSKILL_BATVERSE_INTEGRATION_20261216
design_id: U-S-KILL-BATVERSE
layer: L0
source: ONTOLOGY/concepts/aufhebung.md
---

# skill-batverse-integration — Skill de gouvernance méta

## Objet

Lie HOLMES (verse de BATVERSE) aux autres repos du méta-cluster. Orchestre la publication des récits causaux dans BATVERSE et leur corrélation avec les preuves techniques dans DAX.

## Règle

Toute intégration BATVERSE doit être enregistrée dans DAX avec preuve matérielle.

## Anti-patterns bloqués

- Déclaration d'état sans preuve matérielle (hash SHA-256 + timestamp UTC + destination DAX)
- Opération méta sans enregistrement dans `proofs` de DAX
- Propagation sans vérification hash SHA-256 source = cible

## Référence ADR

- **ADR** : ADR-META-ENGINEERING.md (à créer)
- **IntentHash** : 0xSKILL_BATVERSE_INTEGRATION_20261216
- **Dépôt** : gerivdb/unified-design (L0-CANON)
- **Statut** : proposed
- **Màj requise si** : statut ADR passe à deprecated ou superseded
