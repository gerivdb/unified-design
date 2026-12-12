---
type: PRD-MOC
version: "1.0.0"
date: "2026-12-05"
status: proposed
intent_hash: 0xPRD_MOC_M3_TO_SKILL_DERIVER_20261205
author: gerivdb
source_repo: gerivdb/unified-design
source_path: PRD-MOC/PRD-MOC-M3-TO-SKILL-DERIVER-20261205.md
parent_doc: PRD-MOC-unified-design-MASTER-20260930.md
governance:
  strate: L0-CANON
  profil: master
  rss_depth: 0
---

# PRD-MOC — M3-to-Skill Deriver : dérivation de skills L4 depuis les primitives M3

> **Parent** : PRD-MOC-unified-design-MASTER-20260930.md
> **Périmètre** : skill `m3-to-skill-deriver` (L4-TOOLS/SKILLS), primitives M3 (TREE, DRIVER, BRANCH, SYNAPSE), atomes M3 dans `unified-design/atoms/` et `ONTOLOGY/concepts/`, citoyen VEX associé, boucle méta-poïétique.

---

## 1. Objectif

Définir les exigences et le cadre de fonctionnement du skill `m3-to-skill-deriver`, qui dérive automatiquement des skills L4 à partir de primitives M3 déclarées dans le design (unified-design/atoms/ et ONTOLOGY/concepts/). Chaque primitive M3 devient un skill exécutable avec SKILL.md, run.ps1, enregistrement dans skills-index.json, et création d'un citoyen VEX via meta-poietic-citizen-manager. C'est la boucle fermée : primitive → skill → citizen → exécution → nouvelle primitive.

---

## 2. Contexte et problème

Le skill `m3-to-skill-deriver` existe déjà (`D:\DO\WEB\TOOLS\L4-TOOLS\SKILLS\m3-to-skill-deriver/`) mais présente **0 usage effectif** car les atomes M3 sources cibles sont absents ou incomplets :

- `m3-synapse.md` existe dans `unified-design/atoms/` ✅
- `m3-driver.md` existe dans `ONTOLOGY/concepts/` ✅
- `m3-tree.md` : **absent** des deux répertoires cibles
- `m3-branch.md` : **absent** des deux répertoires cibles
- `m3-synapse.md` : **absent** dans `ONTOLOGY/concepts/` (seulement dans `unified-design/atoms/`)

Le deriver cherche `m3-<primitive>.md` dans `unified-design/atoms/` et `ONTOLOGY/concepts/`. Sans ces atomes, `Invoke-DeriveAllMissing` émet un avertissement et ignore chaque primitive manquante. Aucun skill L4 n'est généré, aucun citoyen VEX n'est créé, la boucle méta-poïétique ne se ferme pas.

---

## 3. Périmètre

### Inclus
- Création des atomes M3 manquants : `m3-tree.md`, `m3-branch.md`, `m3-synapse.md` (dans `ONTOLOGY/concepts/` et/ou `unified-design/atoms/`)
- Test du deriver sur chaque primitive M3 pour vérifier la génération de skill L4 valide (SKILL.md + run.ps1)
- Mise à jour de `skills-index.json` après dérivation
- Passage du gate M3 (`m3-gate-validator`) sur les skills dérivés
- Documentation de l'acceptation utile du deriver

### Exclu
- Implémentation métier des skills dérivés (le run.ps1 généré contient des TODO)
- Création de citoyens VEX au-delà du périmètre de test (la boucle méta-poïétique est documentée mais pas exécutée en production)
- Modification du deriver lui-même (le script existe et est fonctionnel)

---

## 4. Livrables assignés

| ID | Livrable | Chemin cible | Type | Statut |
|---|---|---|---|---|
| L1 | Atome M3 TREE | `ONTOLOGY/concepts/m3-tree.md` | Créer | À faire |
| L2 | Atome M3 BRANCH | `ONTOLOGY/concepts/m3-branch.md` | Créer | À faire |
| L3 | Atome M3 SYNAPSE | `ONTOLOGY/concepts/m3-synapse.md` | Créer | À faire |
| L4 | Atome M3 TREE | `unified-design/atoms/m3-tree.md` | Créer | À faire |
| L5 | Atome M3 BRANCH | `unified-design/atoms/m3-branch.md` | Créer | À faire |
| L6 | Skill dérivé m3-tree | `L4-TOOLS/SKILLS/m3-tree-skill/SKILL.md` | Généré | À faire |
| L7 | Skill dérivé m3-driver | `L4-TOOLS/SKILLS/m3-driver-skill/SKILL.md` | Généré | À faire |
| L8 | Skill dérivé m3-branch | `L4-TOOLS/SKILLS/m3-branch-skill/SKILL.md` | Généré | À faire |
| L9 | Skill dérivé m3-synapse | `L4-TOOLS/SKILLS/m3-synapse-skill/SKILL.md` | Généré | À faire |
| L10 | Mise à jour skills-index.json | `L4-TOOLS/SKILLS/skills-index.json` | Éditer | À faire |
| L11 | Validation gate M3 sur les 4 skills | `L4-TOOLS/SKILLS/m3-gate-validator/` | Vérifier | À faire |

---

## 5. Tâches

### Phase A — Création des atomes M3 manquants
1. Créer `ONTOLOGY/concepts/m3-tree.md` avec frontmatter canonique (type: ATOM, name: m3-tree, version, intent_hash, stratum: L0-CANON)
2. Créer `ONTOLOGY/concepts/m3-branch.md` avec frontmatter canonique (type: ATOM, name: m3-branch, version, intent_hash, stratum: L0-CANON)
3. Créer `ONTOLOGY/concepts/m3-synapse.md` avec frontmatter canonique (type: ATOM, name: m3-synapse, version, intent_hash, stratum: L0-CANON)
4. Créer `unified-design/atoms/m3-tree.md` (miroir ou référence vers ONTOLOGY)
5. Créer `unified-design/atoms/m3-branch.md` (miroir ou référence vers ONTOLOGY)

### Phase B — Dérivation des skills L4
6. Lancer le deriver avec `-Action derive-all-missing -M3Primitives @("m3-tree","m3-driver","m3-branch","m3-synapse")`
7. Vérifier que chaque skill généré contient SKILL.md + run.ps1 avec frontmatter canonique
8. Mettre à jour `skills-index.json` avec les 4 nouveaux skills

### Phase C — Validation et acceptation
9. Passer `m3-gate-validator` sur chacun des 4 skills dérivés
10. Documenter le résultat (0 faux positif attendu, compétences valides)
11. Clôturer le PRD-MOC avec Proof-of-Life

---

## 6. Contraintes

- Encodage UTF-8 strict pour tous les fichiers créés
- Chaque atome M3 doit avoir un frontmatter YAML valide avec `type: ATOM`
- Le deriver respecte le mode BDCP : aucune requête réseau directe, exécution locale ENV2 uniquement (pwsh 7)
- Commits atomiques : maximum 3 fichiers par commit (règle Git Atomic Commit)
- Pas de doublon : si un skill existe déjà pour une primitive M3, le deriver met à jour (incrément semver) plutôt que de recréer (R4)
- Le deriver ne modifie pas lui-même : il génère des skills dérivés, il n'est pas modifié par ce PRD-MOC

---

## 7. Critères d'acceptation

1. [ ] Les 4 atomes M3 (tree, driver, branch, synapse) existent dans `ONTOLOGY/concepts/` ou `unified-design/atoms/` avec frontmatter valide
2. [ ] Le deriver génère 4 skills L4 valides (SKILL.md + run.ps1 chacun)
3. [ ] `skills-index.json` est mis à jour avec les 4 nouveaux skills
4. [ ] `m3-gate-validator` passe sur chacun des 4 skills dérivés (0 faux positif)
5. [ ] Preuve de fonctionnement brute (sortie console, hash SHA-256, horodatage UTC) pour chaque dérivation
6. [ ] Le deriver passe de "0 usage" à "usage vérifié" avec au moins un skill dérivé avec succès

---

## 8. Proof-of-Life

- [ ] 2026-12-05T03:44:00Z — PRD-MOC M3-to-Skill Deriver créé (ce document)
- [ ] — Atome m3-tree.md créé
- [ ] — Atome m3-branch.md créé
- [ ] — Atome m3-synapse.md créé (ONTOLOGY/concepts/)
- [ ] — Dérivation skill m3-tree réussie
- [ ] — Dérivation skill m3-driver réussie
- [ ] — Dérivation skill m3-branch réussie
- [ ] — Dérivation skill m3-synapse réussie
- [ ] — skills-index.json mis à jour
- [ ] — m3-gate-validator passe sur les 4 skills dérivés
- [ ] — Preuve brute (sortie console + hash SHA-256) archivée

---

## 9. Références

- **Skill deriver** : `D:\DO\WEB\TOOLS\L4-TOOLS\SKILLS\m3-to-skill-deriver\SKILL.md`
- **Script deriver** : `D:\DO\WEB\TOOLS\L4-TOOLS\SKILLS\m3-to-skill-deriver\scripts\m3-to-skill-deriver.ps1`
- **Atome M3 SYNAPSE existant** : `D:\DO\WEB\TOOLS\L2-PLATFORM\unified-design\atoms\m3-synapse.md`
- **Atome M3 DRIVER existant** : `D:\DO\WEB\TOOLS\L0-CANON\ONTOLOGY\concepts\m3-driver.md`
- **Index des primitives M3** : `D:\DO\WEB\TOOLS\L1-INFRA\TOPOS\m3-primitives-topos-index.md`
- **Architecture méta-poïétique** : `D:\DO\WEB\TOOLS\L1-INFRA\GATEWAY-MANAGER\ARCHITECTURE-META-POIETIC.md`
- **Citizen manager** : `D:\DO\WEB\TOOLS\L4-TOOLS\SKILLS\meta-poietic-citizen-manager\`
- **Gate M3** : `D:\DO\WEB\TOOLS\L4-TOOLS\SKILLS\m3-gate-validator\`
- **GOVERNANCE-HUB** : PRD-MOC-ECOSYSTEME-MASTER-20260930

---

**IntentHash** : `0xPRD_MOC_M3_TO_SKILL_DERIVER_20261205`
