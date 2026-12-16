---
type: skill
version: "1.0.0"
status: proposed
date: "2026-12-16"
intent_hash: "0xSKILL_BLUEPRINT_GENERATOR_20261216"
design_id: "U-S-KILL-BLUEPRINT-GEN"
layer: L0
source: ONTOLOGY/concepts/meta-concept.md, ONTOLOGY/concepts/elevation-abstraction.md
---

# skill-blueprint-generator — Skill de gouvernance méta

## Objet

Génère des designs, engineering, citoyens, règles à partir de templates de blueprint. Sert d'interface entre l'intention utilisateur et la création matérielle de fichiers dans l'écosystème ENV2.

## Règle

Chaque génération doit produire une preuve DAX (hash SHA-256 + timestamp UTC). Le blueprint utilisé doit être enregistré dans DAX avant exécution.

## Anti-patterns bloqués

- Déclaration d'état sans preuve matérielle (hash SHA-256 + timestamp UTC + destination DAX)
- Opération sans enregistrement dans proofs de DAX
- Modification sans vérification du hash SHA-256 du fichier cible

## Référence ADR

- **ADR** : ADR-META-ENGINEERING.md (à créer)
- **IntentHash** : 0xSKILL_BLUEPRINT_GENERATOR_20261216
- **Dépôt** : gerivdb/unified-design (L0-CANON)
- **Statut** : proposed
- **Màj requise si** : statut ADR passe à deprecated ou superseded
