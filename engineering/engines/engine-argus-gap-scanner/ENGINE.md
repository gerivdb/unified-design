---
type: engine
version: "1.0.0"
status: proposed
date: "2026-12-16T06:09:47Z"
intent_hash: 0xENGINE_ARGUS_GAP_SCANNER_20261216
design_id: U-E-ARGUS-GAP
layer: L0
source: ONTOLOGY/concepts/audit.md, ONTOLOGY/concepts/verification.md
---

# engine-argus-gap-scanner — Engine de gouvernance méta

## Objet

Scanne tous les repos du méta-cluster ENV2 et détecte les écarts de registre, de citoyen, de M3, de bridge, de hash SHA-256. Produit des rapports d'écart structurés pour le système ARGUS.

## Règle

Tout écart détecté doit être enregistré dans DAX avec preuve matérielle.

## Anti-patterns bloqués

- Déclaration d'état sans preuve matérielle (hash SHA-256 + timestamp UTC + destination DAX)
- Opération moteur sans enregistrement dans `proofs` de DAX
- Propagation sans vérification hash SHA-256 source = cible

## Référence ADR

- **ADR** : ADR-META-ENGINEERING.md (à créer)
- **IntentHash** : 0xENGINE_ARGUS_GAP_SCANNER_20261216
- **Dépôt** : gerivdb/unified-design (L0-CANON)
- **Statut** : proposed
- **Màj requise si** : statut ADR passe à deprecated ou superseded
