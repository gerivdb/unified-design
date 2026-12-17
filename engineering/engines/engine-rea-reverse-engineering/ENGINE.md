---
type: engine
version: "1.0.0"
status: proposed
date: "2026-12-16T06:09:47Z"
intent_hash: 0xENGINE_REA_REVERSE_ENGINEERING_20261216
design_id: U-E-REA-RE
layer: L0
source: ONTOLOGY/concepts/aufhebung.md, ONTOLOGY/concepts/elevation-abstraction.md
---

# engine-rea-reverse-engineering — Engine de gouvernance méta

## Objet

Utilise le citizen REA pour reverse-engineer les écarts structuraux détectés par ARGUS. Produit des hypothèses causales Observation → Cause → Effet pour la boucle bijective TALEX → ROOTX → KG-CAUSAL → LOOPX → DAG-3 → CURX.

## Règle

Zéro écriture directe dans L0-CANON et NEXUS. Zéro auto-promotion. Validation ROOTX + DAG-3 fail-closed + HITL avant toute injection.

## Anti-patterns bloqués

- Déclaration d'état sans preuve matérielle (hash SHA-256 + timestamp UTC + destination DAX)
- Opération moteur sans enregistrement dans `proofs` de DAX
- Propagation sans vérification hash SHA-256 source = cible

## Référence ADR

- **ADR** : ADR-META-ENGINEERING.md (à créer)
- **IntentHash** : 0xENGINE_REA_REVERSE_ENGINEERING_20261216
- **Dépôt** : gerivdb/unified-design (L0-CANON)
- **Statut** : proposed
- **Màj requise si** : statut ADR passe à deprecated ou superseded
