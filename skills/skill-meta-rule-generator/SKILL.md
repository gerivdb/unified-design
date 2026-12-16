---
type: skill
version: "1.0.0"
status: proposed
date: "2026-12-16"
intent_hash: "0xSKILL_META_RULE_GENERATOR_20261216"
design_id: "U-S-KILL-META-RULE-GEN"
layer: L0
source: ONTOLOGY/concepts/meta-concept.md, ONTOLOGY/concepts/meta.md
---

# skill-meta-rule-generator — Skill de gouvernance méta

## Objet

Génère des méta-règles qui régulent la création, la modification et la suppression de règles dans RULES/.kilocode/rules/. Une méta-règle est une règle qui opère sur d'autres règles.

## Règle

Chaque méta-règle générée doit être enregistrée dans DAX. La règle générée doit respecter le format frontmatter de RULES (type, version, status, intent_hash).

## Anti-patterns bloqués

- Déclaration d'état sans preuve matérielle (hash SHA-256 + timestamp UTC + destination DAX)
- Opération sans enregistrement dans proofs de DAX
- Modification sans vérification du hash SHA-256 du fichier cible

## Référence ADR

- **ADR** : ADR-META-ENGINEERING.md (à créer)
- **IntentHash** : 0xSKILL_META_RULE_GENERATOR_20261216
- **Dépôt** : gerivdb/unified-design (L0-CANON)
- **Statut** : proposed
- **Màj requise si** : statut ADR passe à deprecated ou superseded
