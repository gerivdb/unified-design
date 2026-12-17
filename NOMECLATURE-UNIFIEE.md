# Nomenclature unifiée des outils gerivdb

**Version :** 1.0.0  
**Statut :** Actif  
**Dépôt :** unified-design (L0-CANON)  
**Date :** 2026-12-11

## 1. Objectif

Définir un pattern de nommage unifié pour tous les outils de l'écosystème gerivdb, afin d'éviter les collisions sémantiques (ex: `CLAWX-Validator` vs `CLAW-X`) et garantir une résolution sans ambiguïté par JEVX et DAX.

## 2. Préfixes réservés

| Préfixe | Domaine | Exemple | Interdit ailleurs |
|---------|---------|---------|-------------------|
| `dax-` | Base de vérité DAX (validation, requête, registre) | `dax-rule-validator`, `dax-query`, `dax-register` | Extensions Chromium |
| `claw-x-` | Extension Chromium MV3 (navigateur, CDP 9222, Profil 2) | `claw-x-core`, `claw-x-dom`, `claw-x-wal` | Validateurs Rust, scripts hors navigateur |
| `kilo-` | Agents KiloCode (mode, agent, skill) | `kilo-config-guardian`, `kilo-rule-check`, `kilo-mode-bdcp` | — |
| `citizen-` | Citizens L3 (ENV2, ENV3) | `citizen-m3-driver`, `citizen-cline-dev`, `citizen-merge-keeper` | — |
| `skill-` | Skills L4 (wrapper, intégration) | `skill-cline-citizen`, `skill-dax-query`, `skill-m3-loop` | — |
| `env-` | Environnements (ENV2, ENV3, ENV6) | `env2-config`, `env6-interface` | — |

## 3. Règles de nommage

1. **Un outil = un nom unique** dans tout l'écosystème gerivdb
2. **Préfixe obligatoire** selon le domaine (dax-, claw-x-, kilo-, citizen-, skill-, env-)
3. **Pas de collision** entre extension navigateur et validateur hors navigateur
4. **Casse** : kebab-case pour les noms d'outils, CamelCase pour les crates Rust
5. **Enregistrement** : tout nouvel outil doit être enregistré dans DAX avant utilisation

## 4. Exemple de correction

| Ancien nom | Nouveau nom | Raison |
|------------|-------------|--------|
| `CLAWX-Validator` | `dax-rule-validator` | Préfixe `dax-` = appartient à DAX ; `rule-validator` = valide les règles invariantes ; pas de lien avec CLAW-X |
| `clawx-validator` (binaire) | `dax-rule-validator` | Même raison |
| `CLAWX-Validator/` (dossier) | `dax-rule-validator/` | Même raison |

## 5. Référentiels

- **DAX** : Table `tools_registry` — enregistrement canonique des noms d'outils
- **JEVX** : Résolution sans ambiguïté au runtime via le registre DAX
- **TOPOS** : Registre topologique des noms d'outils et de leur territoire
- **ONTOLOGY** : Désambiguïsation role/responsabilité (validateur vs exécuteur)
- **REPO-STANDARDS** : Règle d'ingénierie — interdiction de collision de noms
- **RULES** : Règle de gouvernance — interdiction de noms d'outils ambigus

## 6. Référence ADR

À créer : `ADR-NOMENCLATURE-UNIFIEE` dans `GOVERNANCE-HUB/ADR/`

---