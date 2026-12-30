# ADR-2026-12-19-001 — Méta-engineering des blueprints, hiérarchie 7 niveaux

Statut : proposed, non figé, non canonique. Date : 2026-12-19. Niveau : L2 PLATFORM, parent L1 INFRA, cap L0 Geri.

---
## Contexte
- Trois blueprints proposed de unified-design (design-blueprint-meta-engineering.yaml ea92ca1e, design-blueprint-engineering.yaml 3869b8e3, design-blueprint-crud.yaml dc3592ea, tree main e97e747d627d1bf93970aeb1ab70ee0fd7ef615b) référencent ADR-META-ENGINEERING.md (à créer), introuvable dans ADR/ (55 fichiers, aucun ADR-2026-12-* au tree audité).
- Ces blueprints portent un intent_hash symbolique 0x… non recalculable et traitent delete comme CRUD ordinaire (BP-ENG-03, BP-CRUD-03), contraire à la règle gate irréversible Geri.
- Aucun blueprint hiérarchie conversations 7 niveaux n'existe au tree audité ; la charte v2 et la formule option B adoptée par Geri le 2026-12-19 01:54 CET demandent un modèle proposed vérifiable ENV2.
- PR unified-design #157 (pointeur ADR GOVERNANCE-HUB) et PR GOVERNANCE-HUB #413 (promotion blueprint vers norme) sont ouvertes, non mergées.

---
## Décision proposée
- Créer, en proposed, ADR/ADR-2026-12-19-001-meta-engineering-blueprints.md dans unified-design comme résolution du pointeur ADR-META-ENGINEERING ; numérotation libre dans unified-design au tree audité, distincte de GOVERNANCE-HUB ADR-2026-12-19-001 (PR #413), homonymie inter-repo à arbitrer par Geri avant publication.
- Instancier en proposed blueprint-hierarchie-conversations-7-niveaux et blueprint-meta-engineering-hierarchie-7-niveaux, intent_hash SHA-256 réel de la demande (sha256:a897adc513a2119ea5745ab4432ffde7eac088ffda4e2d716028c0ebfb6a42b3).
- Delete = gate irréversible Geri, jamais CRUD ordinaire ; amendement minimal proposé du blueprint engineering (CRU + delete-gate, BP-ENG-03 réécrit, pointeur ADR remplacé par le présent ADR proposed).
- Promotion en norme seulement par ADR accepté et gate Geri, après vérification ENV2 et review indépendante producteur ≠ checkeur ; preuve PROUVÉ > ATTESTÉ > DÉCRIT, seul PROUVÉ clôt.

---
## Conséquences
- Positives : pointeur ADR résolu en proposition traçable, intent recalculable, delete aligné sur les vetos, engineering associé testable (schéma, contrat, validateur, pilote).
- Coûts et risques : homonymie de numérotation avec GOVERNANCE-HUB, stock engineering 11 contre designs 430 non résorbé, blueprints meta générique et CRUD encore à intent symbolique et delete ordinaire (écarts restants nommés, hors périmètre de cet ADR).
- Aucune conséquence ENV0 tant que le gate Geri de publication n'est pas franchi : ce fichier vit en proposition ENV7.

---
## Gate
- Canonisation, publication ENV0, promotion norme, figé : gate Geri unique, dossier synthétique, veto et révocation conservés.
- Tant que le gate n'est pas franchi : statut proposed, non canonique, réversible sans perte.
