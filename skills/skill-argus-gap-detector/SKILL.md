---
type: skill
version: "1.0.0"
status: proposed
date: "2026-12-16T06:09:47Z"
intent_hash: 0xSKILL_ARGUS_GAP_DETECTOR_20261216
design_id: U-S-KILL-ARGUS-GAP
layer: L0
source: ONTOLOGY/concepts/audit.md, ONTOLOGY/concepts/verification.md
---

# skill-argus-gap-detector — Skill de gouvernance méta

## Objet

Détecte les écarts de registre, de citoyen, de M3, de bridge entre tous les repos du méta-cluster ENV2. Produit des rapports d'écart structurés pour le système ARGUS.

## Règle

Tout écart détecté doit être enregistré dans DAX avec preuve matérielle (hash SHA-256 + timestamp UTC).

## Anti-patterns bloqués

- Déclaration d'état sans preuve matérielle (hash SHA-256 + timestamp UTC + destination DAX)
- Opération méta sans enregistrement dans `proofs` de DAX
- Propagation sans vérification hash SHA-256 source = cible

## Référence ADR

- **ADR** : ADR-META-ENGINEERING.md (à créer)
- **IntentHash** : 0xSKILL_ARGUS_GAP_DETECTOR_20261216
- **Dépôt** : gerivdb/unified-design (L0-CANON)
- **Statut** : proposed
- **Màj requise si** : statut ADR passe à deprecated ou superseded
