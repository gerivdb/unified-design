---
type: rule
version: "1.0.0"
status: proposed
date: "2026-12-16"
intent_hash: 0xRULE_DESIGN_ENGINEERING_COHERENCE_20261216
---

# Règle KiloCode — Cohérence design ↔ engineering

## Objectif

Garantir qu'un design dans `unified-design/designs/` possède toujours une spécification d'ingénierie correspondante dans `unified-design/engineering/`, et vice-versa. Un design sans engineering associé est considéré comme non conforme.

## Déclencheur

Toute création, modification ou suppression d'un fichier dans `unified-design/designs/` ou `unified-design/engineering/`.

## Règles obligatoires

### R-1 — Design nécessite engineering

Pour chaque fichier `.yaml` ou `.md` dans `unified-design/designs/`, un fichier de spécification correspondant doit exister dans `unified-design/engineering/` avec le même `intent_hash`.

### R-2 — Engineering nécessite design

Pour chaque fichier dans `unified-design/engineering/`, un fichier de design correspondant doit exister dans `unified-design/designs/` avec le même `intent_hash`.

### R-3 — Intent hash cohérent

L'`intent_hash` déclaré dans le frontmatter du design doit correspondre à l'`intent_hash` déclaré dans le frontmatter de l'ingénierie associée.

### R-4 — Preuve matérielle

Toute déclaration de cohérence design ↔ engineering doit être accompagnée de :
- Hash SHA-256 du fichier design
- Hash SHA-256 du fichier engineering
- Horodatage UTC ISO-8601 de la vérification

## Anti-patterns bloqués

- Créer un design sans spécification d'ingénierie associée
- Créer une spécification d'ingénierie sans design associé
- Déclarer des intent_hash différents entre design et engineering
- Déclarer "cohérent" sans hash SHA-256 des deux fichiers

## Référence ADR

- **ADR** : ADR-DESIGN-ENGINEERING-COHERENCE.md (à créer)
- **IntentHash** : 0xRULE_DESIGN_ENGINEERING_COHERENCE_20261216
- **Dépôt** : gerivdb/unified-design (L0-CANON)
- **Statut** : proposed
- **Màj requise si** : statut ADR passe à deprecated ou superseded
