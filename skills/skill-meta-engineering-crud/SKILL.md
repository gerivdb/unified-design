---
type: skill
version: "1.0.0"
status: proposed
date: "2026-12-16"
intent_hash: "0xSKILL_META_ENGINEERING_CRUD_20261216"
design_id: "U-S-KILL-META-ENG-CRUD"
layer: L0
source: ONTOLOGY/concepts/meta-concept.md, ONTOLOGY/concepts/aufhebung.md
---

# skill-meta-engineering-crud — Skill de gouvernance méta

## Objet

CRUD complet des opérations de méta-engineering. Crée, lit, met à jour et supprime des opérations méta qui opèrent sur d'autres opérations d'ingénierie comme objets.

## Règle

L'Aufhebung doit être appliquée (aufhebung_applied=true). Chaque opération méta doit produire une preuve DAX.

## Anti-patterns bloqués

- Déclaration d'état sans preuve matérielle (hash SHA-256 + timestamp UTC + destination DAX)
- Opération sans enregistrement dans proofs de DAX
- Modification sans vérification du hash SHA-256 du fichier cible

## Référence ADR

- **ADR** : ADR-META-ENGINEERING.md (à créer)
- **IntentHash** : 0xSKILL_META_ENGINEERING_CRUD_20261216
- **Dépôt** : gerivdb/unified-design (L0-CANON)
- **Statut** : proposed
- **Màj requise si** : statut ADR passe à deprecated ou superseded
