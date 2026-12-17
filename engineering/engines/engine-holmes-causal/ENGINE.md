---
type: engine
version: "1.0.0"
status: proposed
date: "2026-12-16T06:09:47Z"
intent_hash: 0xENGINE_HOLMES_CAUSAL_20261216
design_id: U-E-HOLMES-CAUSAL
layer: L0
source: ONTOLOGY/concepts/aufhebung.md, ONTOLOGY/concepts/elevation-abstraction.md
---

# engine-holmes-causal — Engine de gouvernance méta

## Objet

Génère des récits causaux à partir des écarts détectés par REA et ARGUS. Transforme les anomalies de registre, de citoyen, de M3 en récits causaux structurés pour post-mortem.

## Règle

Chaque récit causal doit être accompagné d'une preuve DAX (hash SHA-256 + timestamp UTC).

## Anti-patterns bloqués

- Déclaration d'état sans preuve matérielle (hash SHA-256 + timestamp UTC + destination DAX)
- Opération moteur sans enregistrement dans `proofs` de DAX
- Propagation sans vérification hash SHA-256 source = cible

## Référence ADR

- **ADR** : ADR-META-ENGINEERING.md (à créer)
- **IntentHash** : 0xENGINE_HOLMES_CAUSAL_20261216
- **Dépôt** : gerivdb/unified-design (L0-CANON)
- **Statut** : proposed
- **Màj requise si** : statut ADR passe à deprecated ou superseded
