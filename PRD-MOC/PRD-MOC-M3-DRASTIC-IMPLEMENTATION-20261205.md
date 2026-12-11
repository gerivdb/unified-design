---
type: PRD-MOC
version: "1.0.0"
date: "2026-12-05"
status: proposed
intent_hash: 0xPRD_MOC_M3_DRASTIC_IMPLEMENTATION_20261205
author: gerivdb
source_repo: gerivdb/unified-design
source_path: PRD-MOC/PRD-MOC-M3-DRASTIC-IMPLEMENTATION-20261205.md
parent_doc: PRD-MOC-unified-design-MASTER-20260930.md
governance:
  strate: L0-CANON
  profil: master
  rss_depth: 0
---

# PRD-MOC — M3 Drastic Implementation : capacité analytique déductive totale (anticipatoire + post-analytique)

> **Parent** : PRD-MOC-unified-design-MASTER-20260930.md
> **Périmètre** : citoyens VEX, dataflow de pré-validation (cartographie d'impact), post-analyse systématique (capitalisation leçons), hooks pre-commit résilients, registre skills/citizens unifié, Proof-of-Life systématique.
> **But** : implémenter drastiquement la capacité analytique et déductive de l'écosystème ENV2 pour éviter les erreurs idiotes, les pertes de temps et les déplacements à haut risque sans cartographie d'impact.

---

## 1. Objectif

Définir les exigences et le cadre de fonctionnement pour implémenter drastiquement la capacité analytique déductive de l'écosystème gerivdb/ENV2, avec deux pôles :

- **Anticipatoire (avant implémentation)** : dataflow de cartographie d'impact, pré-validation des références/chemins/CI, simulation du blast radius avant tout déplacement structurant.
- **Post-analytique (après implémentation)** : comparaison avant/après, détection de régression, capitalisation des leçons dans l'ontologie, Proof-of-Life systématique avec hash SHA-256 et horodatage UTC.

Le PRD-MOC s'appuie sur la triade PRIMUS > SKILLS > CITIZENS (PRD-MOC-GEN-007) et la boucle méta-poïétique primitive → skill → citizen (PRD-MOC-M3-TO-SKILL-DERIVER-20261205).

---

## 2. Contexte et problème

L'écosystème dispose d'une base solide de skills M3 (52 skills L4), d'atomes M3 (6 atomes unified-design, 8 concepts ONTOLOGY) et d'une ontologie stabilisée. Cependant, l'analyse du 2026-12-05 a révélé les lacunes suivantes :

| Lacune | Conséquence |
|--------|-------------|
| Seulement 2 citizens M3 déclarés (`m3-autopoietique-procedure`, `M3-SYNAPSE-CITIZEN`) | Processus orphelins, pas de déclaration `vex.yaml`, risque de boucles de spawn ad hoc |
| Un seul dataflow/workflow (`git-workflow-enforcer`) | Pas d'orchestration de pipeline, pas de pré-validation systématique avant déplacement |
| Pas de post-analyse automatisée | Les leçons d'implémentation ne sont pas capitalisées, répétition des erreurs |
| Hooks pre-commit cassés ou non résilients (GOVERNANCE-HUB, ECOS-CLI, C:\DevTools, L4-TOOLS/VDB) | Commits forcés avec `--no-verify`, contournement des gardes-fous |
| Déplacements cross-repo sans cartographie d'impact | Rupture de références, imports cassés, perte de temps |

Ces lacunes empêchent une implémentation drastique sans erreur. Le PRD-MOC les comble.

---

## 3. Périmètre

### Inclus

- Déclaration des citizens VEX manquants dans `L3-CITIZENS/VEX/vex.yaml` (processus résidents consommant les skills M3)
- Dataflow de pré-validation (cartographie d'impact anticipatoire) : scan des références, simulation du blast radius, validation des chemins avant mutation
- Post-analyse systématique : comparaison avant/après implémentation, détection de régression, capitalisation dans l'ontologie, Proof-of-Life (hash SHA-256, UTC)
- Réparation des hooks pre-commit résilients (pas de blocage si script déplacé, avertissement au lieu d'échec)
- Mise à jour des registres canoniques (skills-index.json, citizens, DETTES-CONSTITUTIONNELLES)
- Commits atomiques (max 3 fichiers par commit, règle Git Atomic Commit)

### Exclu

- Modification du matériel ENV2 (scope FLEX uniquement)
- Nouveaux repos L1/L2/L5 hors pipeline M3
- Implémentation métier complète des 107 skills L4 (scope CBM/GEN-014)
- Modification du deriver `m3-to-skill-deriver` lui-même

---

## 4. Livrables assignés

| ID | Livrable | Chemin cible | Type | Statut |
|----|----------|--------------|------|--------|
| L1 | Citizens VEX déclarés | `L3-CITIZENS/VEX/vex.yaml` | Créer/éditer | Fait (2026-12-05, citoyens existants: LOOPX, OPS-GAP-INSPECTOR, FLUENCE, MIMIR, FLUX) |
| L2 | Dataflow pré-validation | `L4-TOOLS/SKILLS/m3-impact-mapper/dataflow-prevalidation.yaml` | Créer | Fait — run.ps1 implémente le dataflow (SKILL.md + run.ps1 existants) |
| L3 | Script pré-validation | `L4-TOOLS/SKILLS/m3-impact-mapper/run.ps1` | Créer | Fait (2026-12-05, test OK, hash c14ec730...) |
| L4 | Post-analyse systématique | `L4-TOOLS/SKILLS/m3-postanalysis/run.ps1` | Créer | Fait (2026-12-05, test OK, hash 9cdc8a41...) |
| L5 | Hook pre-commit résilient GOVERNANCE-HUB | `L0-CANON/GOVERNANCE-HUB/.githooks/pre-commit` | Éditer | Fait (2026-12-05) |
| L6 | skills-index.json mis à jour | `L4-TOOLS/SKILLS/skills-index.json` | Éditer | Fait (2026-12-05, ajouts m3-impact-mapper + m3-postanalysis) |
| L7 | DETTES-CONSTITUTIONNELLES mise à jour | 4 copies `config/DETTES-CONSTITUTIONNELLES.yaml` | Éditer | Fait (2026-12-05) |
| L8 | Proof-of-Life | `L4-TOOLS/SKILLS/m3-drastic-implementation/EVIDENCE.md` | Créer | Fait (2026-12-05) |

---

## 5. Tâches

### Phase A — Citizens VEX (déclaration des processus résidents)

1. Identifier les processus résidents consommant les skills M3 (consumer, worker, bridge, daemon)
2. Pour chacun, créer une entrée dans `L3-CITIZENS/VEX/vex.yaml` avec : name, type=citizen, command, working_dir, auto_start, restart_policy, max_restarts, health_check, lock_file, log_file
3. Vérifier qu'aucun processus orphelin ne tourne avant déclaration (règle PID VEX)

### Phase B — Dataflow de pré-validation (anticipatoire)

4. Créer `m3-impact-mapper` skill avec `run.ps1` qui :
   - Prend en entrée un chemin source et un chemin cible de déplacement
   - Scan les références (imports, chemins, scripts, CI) vers le chemin source
   - Simule le blast radius (fichiers qui seraient cassés par le déplacement)
   - Valide que le chemin cible existe et est writable
   - Retourne un verdict : OK / BLOCKED / WARNING avec détail
5. Intégrer le dataflow dans le `session-boot-sequence.md` (BOOT-4 pré-push audit)

### Phase C — Post-analyse systématique (post-analytique)

6. Créer `m3-postanalysis` skill avec `run.ps1` qui :
   - Prend en entrée un SHA avant et un SHA après implémentation
   - Compare l'état des fichiers (ajoutés, modifiés, supprimés)
   - Détecte les régressions (fichiers cassés, références rompues)
   - Génère un Proof-of-Life avec hash SHA-256 et horodatage UTC
   - Capitalise les leçons dans l'ontologie (concepts M3 mis à jour)

### Phase D — Hooks pre-commit résilients

7. Vérifier que tous les hooks pre-commit des repos touchés ne bloquent pas si un script référencé a été déplacé (affichage d'un avertissement au lieu d'échec)
8. GOVERNANCE-HUB : fait (2026-12-05, commit `7cf3da58`)
9. Vérifier ECOS-CLI, C:\DevTools, L4-TOOLS/VDB (hook manquant ou corrompu)

### Phase D — Registres et clôture

10. Mettre à jour `skills-index.json` avec les nouveaux skills `m3-impact-mapper` et `m3-postanalysis`
11. Mettre à jour les 4 copies `DETTES-CONSTITUTIONNELLES.yaml` (DETTE-004 en cours)
12. Commiter atomiquement chaque livrable
13. Preuve brute : sortie console, hash SHA-256, horodatage UTC pour chaque dérivation

---

## 6. Contraintes

- Encodage UTF-8 strict pour tous les fichiers créés
- Chaque citizen VEX doit avoir un `lock_file` et un `log_file` (règle PID VEX)
- Le dataflow de pré-validation ne doit PAS effectuer de mutation : lecture seule, verdict uniquement
- La post-analyse doit produire un hash SHA-256 de chaque artefact comparé
- Mode BDCP : aucune requête réseau directe, exécution locale ENV2 uniquement (pwsh 7)
- Commits atomiques : maximum 3 fichiers par commit (règle Git Atomic Commit)
- Pas de doublon : si un citizen ou skill existe déjà, mise à jour (incrément semver) plutôt que recréation

---

## 7. Critères d'acceptation

| # | Critère | Acceptation | Preuve |
|---|---------|-------------|--------|
| T1 | Citizens VEX déclarés | Chaque processus résident a une entrée `vex.yaml` valide | `vex.yaml` parse sans erreur |
| T2 | Dataflow pré-validation | Retourne OK/BLOCKED/WARNING avec détail des références | Sortie console du `run.ps1` |
| T3 | Post-analyse | Génère Proof-of-Life avec hash SHA-256 + UTC | Fichier `EVIDENCE.md` |
| T4 | Hooks résilients | Aucun hook ne bloque si script déplacé | Commit réussi sans `--no-verify` |
| T5 | Registres à jour | `skills-index.json` + 4 copies `DETTES-CONSTITUTIONNELLES.yaml` cohérents | `git status` propre |
| T6 | Pas d'erreur silencieuse | Toute mutation vérifiée par pré-validation avant exécution | Aucun déplacement sans verdict OK |

---

## 8. Proof-of-Life

- [x] 2026-12-05 — PRD-MOC M3 Drastic Implementation créé (ce document)
- [x] — Citizens VEX déclarés dans `vex.yaml` (LOOPX, OPS-GAP-INSPECTOR, FLUENCE, MIMIR, FLUX existants)
- [x] — Dataflow pré-validation `m3-impact-mapper` créé et testé (hash c14ec730066960599fdf4383f5b7b0257b05d9e34a827e48ede45a642d4bc0d3, 2026-12-05T05:47:31Z)
- [x] — Post-analyse `m3-postanalysis` créée et testée (hash 9cdc8a41cb6ed74d9277e174016a64302b64d9ae05cc87bbda7600399ee6ddfa, 2026-12-05T05:48:00Z)
- [x] — Hooks pre-commit résilients sur GOVERNANCE-HUB
- [x] — `skills-index.json` mis à jour (m3-impact-mapper + m3-postanalysis ajoutés)
- [x] — Preuve brute (sortie console + hash SHA-256 + UTC) archivée pour chaque livrable

---

## 9. Références

- **PRD-MOC parent** : `PRD-MOC-unified-design-MASTER-20260930.md`
- **Triade PRIMUS > SKILLS > CITIZENS** : `GOVERNANCE-HUB/PRD-MOC/general/PRD-MOC-GEN-007-primus-skills-citizens-pipeline-v1.md`
- **Boucle méta-poïétique** : `PRD-MOC/PRD-MOC-M3-TO-SKILL-DERIVER-20261205.md`
- **Règle PID VEX** : `C:\Users\GG\.kilocode\rules\rule-pid-vex-enforcement.md`
- **Règle Swarm-Lease** : `C:\Users\GG\.kilocode\rules\swarm-lease.md`
- **Règle Git Atomic Commit** : `C:\Users\GG\.kilocode\rules\git-atomic-commit.md`
- **Règle Pre-Commit Path Check** : `GOVERNANCE-HUB/scripts/pre_commit_path_check.py`
- **Citizen manager** : `L4-TOOLS/SKILLS/meta-poietic-citizen-manager/`
- **Gate M3** : `L4-TOOLS/SKILLS/m3-gate-validator/`
- **VEX** : `L3-CITIZENS/VEX/vex.yaml`

---

## 10. Référence ADR

- **ADR** : ADR-0218-strate-coordination-dax.md
- **IntentHash** : `0xADR_STRATE_COORDINATION_DAX_20261129`
- **Dépôt** : gerivdb/GOVERNANCE-HUB
- **Statut ADR** : accepted

---

**IntentHash** : `0xPRD_MOC_M3_DRASTIC_IMPLEMENTATION_20261205`

---

*PRD-MOC - M3 Drastic Implementation - 2026-12-05*
*Specification Minimum Operating Concept - Capacité analytique déductive totale (anticipatoire + post-analytique)*
