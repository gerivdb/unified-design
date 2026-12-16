---
type: skill
version: "1.0.0"
status: proposed
date: "2026-12-16"
intent_hash: "0xSKILL_DESIGN_CRUD_20261216"
design_id: "U-S-KILL-DESIGN-CRUD"
layer: L0
source: ONTOLOGY/concepts/meta-concept.md, ONTOLOGY/concepts/elevation-abstraction.md
---

# skill-design-crud — Skill de gouvernance méta

## Objet

CRUD complet des fichiers de design dans unified-design/designs/. Opérations : create, read, update, delete. Chaque opération produit une preuve DAX avec hash SHA-256.

## Règle

Toute opération CRUD sur un design doit être enregistrée dans proofs. Le frontmatter du design doit contenir intent_hash, version, status, date.

## Anti-patterns bloqués

- Déclaration d'état sans preuve matérielle (hash SHA-256 + timestamp UTC + destination DAX)
- Opération sans enregistrement dans proofs de DAX
- Modification sans vérification du hash SHA-256 du fichier cible

## Référence ADR

- **ADR** : ADR-META-ENGINEERING.md (à créer)
- **IntentHash** : 0xSKILL_DESIGN_CRUD_20261216
- **Dépôt** : gerivdb/unified-design (L0-CANON)
- **Statut** : proposed
- **Màj requise si** : statut ADR passe à deprecated ou superseded
