---
type: design
version: "1.0.0"
status: proposed
date: "2026-12-31"
intent_hash: 0xINTENT_WORKTREE_LIFECYCLE_20261231
design_id: U-D-WORKTREE-LIFECYCLE
layer: L0
source: "LLUX/scripts/{classify_worktrees,register_unresolved,reconcile_diverged,commit_green,push_green,gate_push,batch_hitl}.py ; PLAN_WORKTREES_TREATMENT.md"
---

# worktree-lifecycle — Design du cycle de vie des working trees

## Objet
Décrire et automatiser le cycle de vie des working trees non résolus : inventaire,
classification réel/artefact, décision (vert/rouge), exécution verte (≤3 fichiers,
fast-forward, jamais `--force`), preuve (SHA-256+UTC), registre M5, batchage HITL M7.

## Périmètre
- In : les 18 repos à travail réel, PLIX (artefacts seuls), auto-dev (pilote vert).
- Out : suppressions massives, réécriture d'historique, modèles >1 Mo (L16 séparé).

## Règles
- R1 Vert (auto, sans HITL) : additif, ≤3 fichiers, pas de suppression, checks verts,
  remote `gerivdb/*`, fast-forward seul.
- R2 Rouge (HITL batché M7) : suppression, divergence, décision (modèles/branches/.kilo), >3 fichiers.
- R3 Jamais `--force` ; rejet non-fast-forward → `pull` puis push.
- R4 Tout élément non auto-résolu → registre M5 (owner, échéance, revue).
- R5 Preuve : SHA-256 + UTC par action ; DAX pour les preuves matérielles.

## DAG canonique
`inventaire (classify)` → `classification (réel/artefact)` → `décision (vert/rouge)` →
[vert] `commit(≤3)` → `push(ff)` → `preuve` ;
[rouge] `registre` → `batch HITL` → `(décision humaine)` → exécution.
Boucle d'amélioration : `track`/`improve`.

## Invariants
I-1 acyclique (KEEL) · I-2 preuve SHA-256+UTC · I-3 fail hard sur dépendance manquante ·
I-5 intégrité homologique · I-6 BDCP port local · I-7 fluidité · I-8 ancrage regex `^` ·
L4 ≤3 fichiers/commit.

## Mapping M1–M7
M1 `commit_green` · M2 `push_green` · M3 `classify` + plan de traitement ·
M4 `reconcile_diverged` · M5 `register_unresolved` · M6 `gate_push` · M7 `batch_hitl`.

## Anti-patterns
`--force` · `git add .` · commit >3 fichiers · push si `behind>0` · action auto sur rouge ·
registre sans échéance · preuve sans hash/timestamp.

## Référence ADR
- **ADR** : ADR-2026-12-30-003-WORKTREE-LIFECYCLE.md (GOVERNANCE-HUB, à créer)
- **IntentHash** : 0xINTENT_WORKTREE_LIFECYCLE_20261231
- **Dépôt** : gerivdb/unified-design (L0-CANON)
- **Statut** : proposed

## Preuves
- 7/7 tests (`tests/test_worktree_tools.py`) · pilote auto-dev (M1→M6→M2) ·
  gate block/pass · classify sur LLUX (preuve SHA-256+UTC).
