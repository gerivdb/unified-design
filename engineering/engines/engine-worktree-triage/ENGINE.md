---
type: engine
version: "1.0.0"
status: proposed
date: "2026-12-31"
intent_hash: 0xINTENT_WORKTREE_LIFECYCLE_20261231
design_id: U-E-WORKTREE-TRIAGE
layer: L0
source: "classify_worktrees.py ; register_unresolved.py ; reconcile_diverged.py"
---

# engine-worktree-triage — Engine de triage des working trees

## Objet
Consomme un inventaire (JSON de `classify_worktrees.py`) et émet, par repo, une action
unique : `commit-vert` (≤3 fichiers), `ignore-artifact`, `ff-only` (si `behind==0`),
ou `registre+HITL` (si rouge/divergence). Ne jamais supprimer ni forcer.

## Règle
Mapping `classify → action` :
- `modified/untracked_real` ≤3 et pas de suppression → `commit-vert` (M1) puis `push-ff` (M2/M6).
- artefacts seuls → `ignore-artifact` (.gitignore).
- `behind>0` et `ahead==0` → `ff-only` (`merge --ff-only`, jamais rebase/force).
- `diverged` ou `>3 fichiers` ou suppression → `registre` (nature divergence/red) + `batch HITL` (M7).

## Entrées / Sorties
- Entrée : inventory JSON `{repos:[{path,branch,ahead,behind,staged,modified,untracked_real,untracked_artifact,diverged,real_files}]}`.
- Sortie : actions JSON `[{repo,action,target,reason}]` + entrées de registre.

## Anti-patterns bloqués
Auto-action sur rouge · `--force` · commit >3 fichiers · push si `behind>0` ·
ignorer une divergence · action sans preuve.

## Preuves
SHA-256 + UTC par émission ; DAX pour preuves matérielles ; 7/7 tests.

## Référence ADR
- **ADR** : ADR-2026-12-30-003-WORKTREE-LIFECYCLE.md (GOVERNANCE-HUB)
- **IntentHash** : 0xINTENT_WORKTREE_LIFECYCLE_20261231
- **Dépôt** : gerivdb/unified-design (L0-CANON)
- **Statut** : proposed
