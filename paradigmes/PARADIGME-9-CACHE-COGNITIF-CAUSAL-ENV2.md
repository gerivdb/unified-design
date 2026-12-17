---
type: PARADIGME
version: "1.0.0"
intent_hash: 0xPARADIGME_9_CACHE_COGNITIF_ENV2_20261217
date: "2026-12-17"
repo: gerivdb/unified-design
stratum: L0-CANON
status: proposed
niveau: N3
gate_c: C3
---

# PARADIGME 9 — Cache Cognitif Causal Géométrique ENV2

## 1. Objectif

Construire un **cache cognitif causal géométrique** pour ENV2, issu de la proposition Muse
(`proposition-env2-legacy-pipeline-causal-geometrie-rhai-2026-12-17.md`,
SHA-256 `962ae740c4edf09316348e03d6eefee10e25af2ac29c0854891f64eff74fea82`).

Thèse : ne pas chercher d'abord un LLM local plus gros. Déplacer le coût de l'inférence
répétée vers l'indexation, la géométrie et la vérification déterministe.

```
capture/proposition ENV3/ENV6/Muse
→ extraction concepts candidats
→ fiche .causal REF adressable
→ tabularisation SQLite concepts/relations/preuves
→ embeddings réduits + centroïdes
→ clusters stables
→ symboles/regles candidates
→ validation formelle (Rhai prologue)
→ remplacement dans prompts/réponses suivantes par pointeurs REF
→ LLM local uniquement pour génération locale, reformulation, arbitrage borné
```

## 2. Niveaux de routage computationnel (N0–N4)

| Niveau | Nom | Rôle | Outils |
|--------|-----|------|--------|
| **N0** | Déterministe | Recherche REF, SQL, graphe, règles de validation | SQLite, Python, graphe causal |
| **N1** | Géométrique | Embeddings réduits, clusters, centroïdes, similarité | CPU léger, batch nocturne |
| **N2** | Petit LLM local | Reformulation, extraction bornée, résumé de sous-graphe | TinyLlama / BitNet |
| **N3** | Externe sub-ENV6/ENV3 | Proposition, confrontation, génération lourde | LLM externe, retour en capture ENV2 |
| **N4** | Geri | Arbitrage sémantique, gel, suppression, contradiction majeure | Humain Geri |

## 3. Fiche .causal

Chaque concept réutilisable devient une unité minimale versionnée :

```
REF-XXX TITRE vX.Y.Z
UTC 2026-12-17T03:00:00Z
ctx: domaine, environnement, statut canonicité
def: définition courte stable
status: active | capture
LCLOCK: horloge logique de version
VERSION: 1.0.0
cause: REF parents amont
effet: REF usages aval
preuve: fichier, commit, hash, test, rapport
limite: ce que le concept ne dit pas
gate: condition d'usage/promotion
ref: pointeurs vers REF voisins
```

## 4. Schéma SQLite (ternaire)

Défini dans `D:\DO\WEB\TOOLS\L1-INFRA\DAX\data\causal_cache_schema.sql` :

| Table (+) Entités | Table (–) Relations | Table (↔) Preuves & Exécution |
|-------------------|---------------------|-------------------------------|
| `concepts(ref, title, version, def, ctx, status, lclock, hash, updated_utc, source)` | `relations(src_ref, dst_ref, kind, weight, evidence)` | `proofs(ref, kind, locator, hash, exit_code, checked_utc)` |
| — | — | `runs(run_id, task, tokens_est, latency_ms, verdict, created_utc)` |

Index : `idx_rel_src`, `idx_rel_dst`, `idx_concepts_status`.
FTS5 : `concepts_fts(ref, title, def, ctx)`.

## 5. Règles de validation (validateur KG-CAUSAL)

1. En-tête obligatoire : `REF-XXXX Titre vX.Y.Z`.
2. Champs obligatoires : `lclock` et `version` (`REJECT <fichier>: missing LCLOCK` / `missing VERSION`).
3. Détection de cycles : parcours DFS sur les relations `cause` / `ref`.
4. Références dangling : toute `dst_ref` absente de `concepts` signalée.
5. Verdict `can_reuse` :
   - `accept` si `status != "capture"`, pas de cycle, preuve présente.
   - `needs_proof` si `status != "capture"` mais pas de preuve.
   - `reject_capture` si `status == "capture"`.

## 6. Prototype `causal_cache.py` (CTULU)

Implémentation stdlib Python uniquement, 4 commandes :

| Commande | Fonction |
|----------|----------|
| `build <corpus_dir> <cache.db>` | Parse `.causal`, crée SQLite, rejette invalides |
| `check <cache.db>` | Détecte cycles, refs dangling, verdicts `can_reuse` |
| `reuse <cache.db> <REF> [--depth N]` | Exporte sous-graphe compact réutilisable |

Résultat du test corpus (mesuré) : 6 concepts, 8 relations, 1 rejet (LCLOCK manquant),
0 cycles, 0 références dangling.

## 7. Intégration métacohérente avec les 8 paradigmes existants

| Paradigme | Lien |
|-----------|------|
| P1 Autopoïèse | Nouvel organe d'auto-observation (mémoire causale SQLite + centroïdes) |
| P2 Preuve Matérielle | Chaque build/check/reuse génère runs + proofs, hash SHA-256, timestamp UTC |
| P3 Pôle de Régulation | Verdict accept/reject/needs_proof = décision de régulation sur la cognition |
| P4 FFI Hybride | SQLite + Python + LLM local = strate hybride aux côtés de Zig/C/Python |
| P5 Taxonomie des Gaps | Contradiction = gap G13 (`api_contract_drift`) ou G22 (`narrative_gap`) |
| P6 Gouvernance BDCP | Appel N3/N4 nécessite ouverture clapet BDCP si modif `main` |
| P7 Dualité Matière–Esprit | concepts/relations (matière) ↔ embeddings/clusters (esprit) ↔ proofs/runs (régulation) |
| P8 Cache Cognitif (précédent) | Concré­tisation opératoire du cache cognitif causal géométrique |

## 8. Tranches d'implémentation

1. Parser `.causal` → SQLite concepts/relations/proofs, hash, FTS5 (fait — CTULU)
2. Export sous-graphe prompt compact par REF et voisins bornés (fait — CTULU)
3. Embeddings réduits/centroïdes, clusters incrémentaux, métriques stabilité (à venir)
4. Règles Rhai promotion/réemploi/routage, journal verdicts (à venir)
5. Benchmark N0/N1/N2/N3 sur tâches répétées (à venir)
6. Invariants topologiques plus riches (à venir)

## 9. Risques

- Cluster stable mais faux : exiger preuve et contradiction check.
- Symbolisation prématurée : statut candidat, jamais canonique par fréquence seule.
- Embedding drift : versionner modèle, dim, normalisation, date.
- `.causal` trop verbeux : def courte, détails par pointeurs.
- Rhai confondu avec preuve sémantique : Rhai valide conditions, ENV2/Geri arbitrent sens.

## 10. Références

- **Prototype** : `D:\DO\WEB\TOOLS\L4-TOOLS\CTULU\tools\causal_cache.py`
- **Tests** : `D:\DO\WEB\TOOLS\L4-TOOLS\CTULU\tests\test_causal_cache.py`
- **Documentation** : `D:\DO\WEB\TOOLS\L4-TOOLS\CTULU\docs\causal-cache-env2.md`
- **Schéma SQL** : `D:\DO\WEB\TOOLS\L1-INFRA\DAX\data\causal_cache_schema.sql`
- **Proposition Muse** : SHA-256 `962ae740c4edf09316348e03d6eefee10e25af2ac29c0854891f64eff74fea82`
- **IntentHash** : `0xPARADIGME_9_CACHE_COGNITIF_ENV2_20261217`
