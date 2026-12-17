---
type: skill
version: "1.0.0"
status: proposed
date: "2026-12-16"
intent_hash: "0xSKILL_ENGINEERING_CRUD_20261216"
design_id: "U-S-KILL-ENG-CRUD"
layer: L0
source: ONTOLOGY/concepts/meta-concept.md, ONTOLOGY/concepts/elevation-abstraction.md
---

# skill-engineering-crud — Skill de gouvernance méta

## Objet

CRUD complet des fichiers d'ingénierie dans unified-design/engineering/. Opérations : create, read, update, delete sur contrats, schémas, flux, spécifications M3.

## Règle

Chaque opération CRUD engineering doit être enregistrée dans DAX. Le hash SHA-256 du fichier doit être vérifié avant déclaration de succès.

## Anti-patterns bloqués

- Déclaration d'état sans preuve matérielle (hash SHA-256 + timestamp UTC + destination DAX)
- Opération sans enregistrement dans proofs de DAX
- Modification sans vérification du hash SHA-256 du fichier cible

## Référence ADR

- **ADR** : ADR-META-ENGINEERING.md (à créer)
- **IntentHash** : 0xSKILL_ENGINEERING_CRUD_20261216
- **Dépôt** : gerivdb/unified-design (L0-CANON)
- **Statut** : proposed
- **Màj requise si** : statut ADR passe à deprecated ou superseded
