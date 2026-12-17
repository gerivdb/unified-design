---
name: PRD-MOC-GIT-PR-REVIEW-MERGE
version: "1.0.0"
status: proposed
date: "2026-12-11"
intent_hash: 0xPRD_MOC_GIT_PR_REVIEW_MERGE_20261211
layer: L0
---

# PRD MOC — PR Review / Merge / Conflict-Resolver (repo SKILLS)

## 1. Contexte

Le repo `gerivdb/SKILLS` (`D:\DO\WEB\TOOLS\L4-TOOLS\SKILLS`) comporte 28 branches feature divergentes vs `origin/main` (ahead=67–590, behind=643–1166). Aucune n'est prête à merger directement. Politique décidée : **PR merge** (jamais rebase forcé), chaque branche fait l'objet d'une PR individuelle sur GitHub via API directe (interdiction de `gh CLI` — mode BDCP).

## 2. Objectifs

- Zéro perte de code : chaque branche feature fait l'objet d'une PR puis d'un merge sur `main`.
- Zéro rebase forcé : résolution de conflits par merge `origin/main` dans la feature, pas par rebase.
- Traçabilité complète : chaque action PR (open, review, merge) enregistrée avec hash SHA-256 + timestamp UTC dans DAX (`git_proofs`).
- Séparation des rôles : review (inspection diffs), merge (API GitHub PUT /merges), résolution de conflits (un par un sur la feature).
- Conformité ALFRED : taxonomie des branches respectée, pas de push direct sur `main`.

## 3. Périmètre

**Inclus :**
- Ouverture de PR via API GitHub directe (token keyring, pas `gh CLI`).
- Inspection des diffs avant merge.
- Merge PR sur `main` via API GitHub (`PUT /repos/gerivdb/SKILLS/pulls/<N>/merge`).
- Enregistrement de preuves DAX pour chaque action (pr-create, pr-review, pr-merge).
- Dirty state vérifié avant toute opération.
- Taxonomie ALFRED validée sur chaque branche.

**Exclus :**
- Push direct sur `main` (interdit).
- Rebase forcé (interdit).
- Suppression de branche sans push préalable vers `origin`.
- Utilisation de `gh CLI` (interdit, mode BDCP).

## 4. Compétences L4

| Skill | Unified-Design | L4-TOOLS/SKILLS |
|-------|---------------|-----------------|
| `git-pr-reviewer` | `skills/git-pr-reviewer/SKILL.md` | `git-pr-reviewer/SKILL.md` |
| `git-pr-merger` | `skills/git-pr-merger/SKILL.md` | `git-pr-merger/SKILL.md` |
| `git-pr-conflict-resolver` | `skills/git-pr-conflict-resolver/SKILL.md` | `git-pr-conflict-resolver/SKILL.md` |

## 5. Citizens VEX (L3-CITIZENS\CITIZENS)

| Citizen | Chemin | Rôle |
|---------|--------|------|
| `git-push-sentinel` | `git-push-sentinel/validate.py` | Validation avant push (remote, divergence, secrets, PR ouverte) |
| `git-repo-guardian` | `git-repo-guardian/scan.py` | Protection de la branche principale `main` |
| `git-sync-daemon` | `git-sync-daemon/monitor.py` | Surveillance dépôts, déclenche auto-commit |

Optionnel : `git-pr-sentinel` pour surveiller les PR ouvertes.

## 6. Prérequis techniques

- Token GitHub extrait du keyring : `python -c "import keyring; print(keyring.get_password('gh:github.com','user'))"`
- API GitHub accessible : `curl -H "Authorization: token <TOKEN>" https://api.github.com/user`
- Branches conformes à la taxonomie ALFRED (fait).
- Upstreams configurés (fait).
- `main` synchronisé (fait).
- Dirty state propre (fait, sauf `interception-log.txt` ignoré).

## 7. Preuves DAX

Table `git_proofs` dans `D:\DO\WEB\TOOLS\L1-INFRA\DAX\data\skills_database.db` (WAL 0x243).

Champs : `repo`, `branch`, `action`, `sha256`, `timestamp_utc`, `skill`, `citizen`, `status`, `details`.

Actions : `pr-create`, `pr-review`, `pr-merge`.

Script : `record_git_proof.py --repo SKILLS --branch <branche> --action <action> --sha256 <hash> --timestamp-utc <ISO-8601> --skill <skill> --citizen <citizen> --status ok --details <JSON>`

## 8. Garde-fous (6)

1. **Pas de push direct sur `main`** : toute intégration passe par une PR puis un merge via API.
2. **Pas de rebase forcé** : résolution des conflits par merge `origin/main` dans la feature.
3. **Pas de suppression sans push** : une branche ne doit pas être supprimée sans avoir été poussée vers `origin`.
4. **Dirty state bloquant** : opération bloquée si `git status --short` non vide (sauf `interception-log.txt`).
5. **Taxonomie ALFRED** : branches non conformes bloquées par Guard 6 au pre-push.
6. **Preuve DAX obligatoire** : toute action PR doit être enregistrée (SHA-256 + timestamp UTC).

## 9. Designs parents

- `git-upstream-remediation`
- `git-push-orchestrator`
- `git-branch-lifecycle`
- `git-remote-sync-manager`
- `pr-review-resolver-design`
- `pr-merge-strategy`

## 10. Règles transversales

- `git-remote-safety` : vérifier remote URL, branche, historique distant avant push.
- `git-atomic-commit` : max 3 fichiers par commit, message conventional.
- `zero-manual-proper-name` : noms propres depuis `known_repositories.yaml` uniquement.
- `adr-governance-gate` : ADR requis si impact transverse (création de skills PR).
- `no-silent-import-masking` : fail hard sur import manquant (pas de try/except silencieux).

## 11. Plan de rollout (28 branches)

Traiter séquentiellement, une PR à la fois, par `ahead` croissant :

1. `feat/s8-biz-scan-phase2-001` (ahead=67)
2. `feat/skills-mistral-001` (ahead=69)
3. `feat/p15-skills-sync-001` (ahead=107)
4. `feat/env-capability-probe-001` (ahead=95)
5. … jusqu'à `feat/r-rapide-recherche-env2-20261202` (ahead=590)

Par branche :
1. `git checkout <branche>` → `git fetch origin` → `git merge origin/main` (résoudre conflits)
2. `git push origin <branche>`
3. Ouvrir PR via API GitHub (token keyring, pas `gh CLI`)
4. Review PR (inspection diffs)
5. Merger PR sur `main` via API GitHub
6. Enregistrer preuve DAX (action=`pr-merge`)

## 12. Critères de validation (Definition of Done)

- [ ] PRD MOC `PRD-MOC-GIT-PR-REVIEW-MERGE-20261211.md` créé dans `unified-design/PRD-MOC/`
- [ ] Skill `git-pr-reviewer` créé dans `unified-design/skills/` et `L4-TOOLS/SKILLS/`
- [ ] Skill `git-pr-merger` créé dans `unified-design/skills/` et `L4-TOOLS/SKILLS/`
- [ ] Skill `git-pr-conflict-resolver` créé dans `unified-design/skills/` et `L4-TOOLS/SKILLS/`
- [ ] Citizens VEX `git-push-sentinel`, `git-repo-guardian`, `git-sync-daemon` vérifiés dans `L3-CITIZENS/CITIZENS/`
- [ ] Preuves DAX enregistrées pour chaque action PR (pr-create, pr-review, pr-merge)
- [ ] 28 branches feature ont une PR ouverte et mergeée sur `main`
- [ ] `main` reste synchronisé (ahead=0, behind=0 après tous les merges)
- [ ] Aucune branche supprimée sans push préalable vers `origin`
- [ ] Hash SHA-256 + timestamp UTC pour chaque preuve DAX

## 13. Risques et atténuation

| Risque | Atténuation |
|--------|-------------|
| 28 PRs parallèles | Traitement séquentiel, une PR à la fois |
| Token manquant | Vérification keyring avant démarrage (prérequis) |
| Conflits non résolus | `git-pr-conflict-resolver` un par un sur la feature |
| Push bloqué | `git-remote-safety` (vérifier remote + historique distant) |
| Dirty state | Vérification bloquante avant chaque opération |

## 14. Références

- ADR Chromium Profile2 (`ADR-2026-12-07-001-CHROMIUM-PROFILE2-AGENTIQUE.md`)
- ADR DAX coordination (`ADR-0218-strate-coordination-dax.md`)
- PRD MOC Git Flow
- PRD MOC Close-out
- Règle `git-remote-safety`
- Règle `zero-manual-proper-name`
