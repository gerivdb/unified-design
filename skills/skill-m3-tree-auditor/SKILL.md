---
type: skill
version: "1.0.0"
status: proposed
date: "2026-12-16T06:09:47Z"
intent_hash: 0xSKILL_M3_TREE_AUDITOR_20261216
design_id: U-S-KILL-M3-AUDIT
layer: L0
source: ONTOLOGY/concepts/audit.md, ONTOLOGY/concepts/verification.md
---

# skill-m3-tree-auditor — Skill de gouvernance méta

## Objet

Audite la cohérence des nœuds et branches M3-TREE entre le disque et la base de données DAX. Détecte les écarts de hash SHA-256, les nœuds orphelins, les branches sans preuve.

## Règle

Tout écart disque/DAX doit bloquer le commit et journaliser une preuve dans DAX.

## Anti-patterns bloqués

- Déclaration d'état sans preuve matérielle (hash SHA-256 + timestamp UTC + destination DAX)
- Opération méta sans enregistrement dans `proofs` de DAX
- Propagation sans vérification hash SHA-256 source = cible

## Référence ADR

- **ADR** : ADR-META-ENGINEERING.md (à créer)
- **IntentHash** : 0xSKILL_M3_TREE_AUDITOR_20261216
- **Dépôt** : gerivdb/unified-design (L0-CANON)
- **Statut** : proposed
- **Màj requise si** : statut ADR passe à deprecated ou superseded
