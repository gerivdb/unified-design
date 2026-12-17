---
type: SPEC
status: proposed
date: "2026-12-17"
intent_hash: 0xSCV_SPECIFICATION_20261217
repo: gerivdb/unified-design
stratum: L0-CANON
---

# SCV — Spécification compagnon du Principe de Sublation Causal Vertical

## 1. Objet

Document de spécification compagnon de l'ADR-0232. Il établit le mapping opérateurs ternaires (+/–/↔) vers les fichiers réels existants du codebase, corrige les références cassées de la suggestion initiale, et liste explicitement ce qui est « à implémenter ».

## 2. Mapping étages → fichiers réels → preuve matérielle

| Étage | Nom | Opérateur | Fichier réel (chemin absolu) | Preuve matérielle |
|---|---|---|---|---|
| E1 | LLU brut / corpus `.causal` | `+` capture | Corpus `.causal` (fichiers `REF-... vX.Y.Z`) à construire | En-tête `REF-XXXX Titre vX.Y.Z`, champs `lclock`/`version` obligatoires |
| E2 | Binaire LLUX / extraction vectorielle | `+` matière | `D:\DO\WEB\TOOLS\L3-CITIZENS\LLUX\zig-out\bin\llux.exe` (binaire) + `D:\DO\WEB\TOOLS\L3-CITIZENS\LLUX\src\q243_loader.zig` (source) | Binaire LLUX existant ; source `q243_loader.zig` lit conteneur `.q243` v1/v2, déquantisation, `readSourceTensor` |
| E3 | Tabularisation / clustering | `+` indexation | `D:\DO\WEB\TOOLS\L4-TOOLS\CTULU\tools\causal_cache.py` (`build`) | SQLite `concepts`/`relations`/`proofs`/`runs` + FTS5 `concepts_fts` |
| E4 | Graphe relationnel | `–` réduction | `D:\DO\WEB\TOOLS\L4-TOOLS\CTULU\tools\causal_cache.py` (`check`) | Détection cycles DFS, refs dangling, verdicts par concept |
| E5 | Couche symbolique | `↔` émergence | `D:\DO\WEB\TOOLS\L4-TOOLS\CTULU\tools\causal_cache.py` (`reuse`) | Sous-graphe compact par REF, profondeur bornée, verdict `accept` |
| E6 | Invariants mathématiques | `–` / `↔` régulation | `D:\DO\WEB\TOOLS\L4-TOOLS\CTULU\tools\causal_cache.py` (verdicts) | `accept` / `reject_capture` / `reject_cycle_or_dangling` / `needs_proof` |

## 3. Cartographie opérateurs ternaires → code réel

| Opérateur | Sens SCV | Fonction / classe / fichier réel | Verdict associé |
|---|---|---|---|
| `+` | Capture / matière / indexation | `build()` — `causal_cache.py:138` | concepts écrits, `proofs` exit_code=0 |
| `–` | Réduction / validation / rejet | `check()` — `causal_cache.py:248` | `reject_capture`, `reject_cycle_or_dangling` |
| `↔` | Transition / émergence / réemploi | `reuse()` — `causal_cache.py:315` | `accept` / `needs_proof` |
| `+` | Extraction vectorielle | `Q243File.open()` / `readSourceTensor()` — `q243_loader.zig:101`/`350` | tensor chargé, CRC validé |

### Lois ternaires implémentées

- L1 `+` → `–` : `build` doit être suivi de `check` avant tout `reuse` (pas de build sans check).
- L2 `–` → `↔` : `check` produit un verdict ; `needs_proof` / `reject_*` bloquent la réutilisation.
- L3 `↔` → `+` : `reuse` exporte un sous-graphe borné qui alimente une nouvelle capture.

### Séquence d'appel avec réparation métacognitive

`build` → `check` → (si rejet) `meta_repair_engine` → `rebuild` → `check`

Le moteur `meta_repair_engine` intercepte les verdicts `reject_capture`, `reject_cycle_or_dangling` et `needs_proof`, applique la réparation correspondante sur les fichiers `.causal` source, relance le build, puis ré-exécute le check jusqu'à acceptation ou rejet définitif (seuil de tentatives configurable, défaut 3).

### 4.1 — Séquence d'appel avec règles Rhai (promotion / réemploi / routage)

L'appel sequence SCV avec les règles Rhai est la suivante :

```
check → verdict → règles Rhai (decide) → routage (route_level) → promotion/réemploi/arbitrage
```

1. `causal_cache.py check <db>` produit un verdict par concept : `accept` / `reject_capture` / `reject_cycle_or_dangling` / `needs_proof`.
2. Le verdict est transmis à `decide(verdict, ref, has_proof)` dans `rhai-scv-rules.rhai`, qui retourne une action + niveau de routage (N0-N4) + hash SHA-256 + timestamp UTC.
3. `route_level(level, ref)` oriente vers le niveau correspondant :
   - `accept` → N0 (déterministe) : promotion autorisée, réemploi par pointeur REF.
   - `reject_capture` → N0 : blocage de la capture, pas de réemploi, signalement.
   - `reject_cycle_or_dangling` → N0 : blocage, réparation via `meta_repair_engine`, signalement.
   - `needs_proof` (sans preuve) → N3 : routage vers N3/N4 pour arbitrage.
   - `needs_proof` (avec preuve) → N2 : réemploi conditionnel accepté.
4. Chaque décision est journalisée avec hash SHA-256 et timestamp UTC via `log_decision()`.

Intégration avec `causal_cache.py` : lecture des tables `runs` et `proofs` pour déterminer `has_proof` (existence d'une preuve `exit_code=0` pour le ref).

### 4.2 — Séquence d'appel : couche géométrique (embeddings / centroïdes / clusters incrémentaux)

La couche géométrique (tranche 3 du paradigme 9) s'appuie sur `D:\DO\WEB\TOOLS\L4-TOOLS\CTULU\tools\scv-embeddings.py` et s'insère après `build` dans le pipeline SCV :

```
build (concepts dans causal_cache.py)
  → compute_embeddings(concepts, model)        # embeddings réduits (dim 64, L2, SHA-256)
  → compute_centroids(clusters, embeddings)    # centroïde = moyenne L2 normalisée
  → incremental_cluster(concept, clusters)     # assignation ou création de cluster
  → stability_metrics(clusters, previous_state)# variance intra-cluster, dérive de centroïde
  → routage N1 (niveau d'abstraction 1)
```

- **Format des embeddings réduits** : vecteur de dimension 64, dérivé déterministe du SHA-256 de `ref || def || ctx`, normalisation L2. Modèle `scv-hash-v1` v1.0.0.
- **Algorithme de centroïde** : moyenne des embeddings des membres du cluster, puis normalisation L2.
- **Algorithme de clustering incrémental** : un nouveau concept est assigné au centroïde le plus proche si la similarité cosinus ≥ seuil de fusion (0.85) ; sinon un nouveau cluster est créé (pas de recalcul complet).
- **Métriques de stabilité** : variance intra-cluster, dérive de centroïde (vs état précédent), score de stabilité, versioning du modèle (`model.name`/`model.version`).
- **Seuil de fusion/splitting** : `FUSION_THRESHOLD = 0.85` (assignation), `SPLIT_VARIANCE_THRESHOLD = 0.15` (détection de cluster instable).
- **Intégration causal_cache.py** : lecture des concepts via la table `concepts` (SQL) ; journalisation de chaque run dans la table dédiée `scv_embedding_runs` (`run_id`, `task`, `model_name`, `dimension`, `n_concepts`, `n_clusters`, `intra_variance`, `centroid_drift`, `stability_score`, `created_utc`).

## 4. Références cassées — correction

La suggestion initiale référençait des éléments absents du codebase. Ils sont listés ci-dessous avec leur statut réel et ne doivent pas être invoqués comme existants.

| Référence suggérée | Statut | Chemin réel | Décision |
|---|---|---|---|
| `meta_repair_engine` | ✅ Implémenté | `D:\DO\WEB\TOOLS\L4-TOOLS\CTULU\tools\meta_repair_engine.py` | Fonctions `repair()` et `rebuild_after_repair()` |
| `llux.exe` | ✅ Existe | `D:\DO\WEB\TOOLS\L3-CITIZENS\LLUX\zig-out\bin\llux.exe` | Lié à l'Étage 2 (binaire compilé, présent sur disque) |
| `RULES-ENV2-GEOMETRIE.md` | ✅ Existe | `D:\DO\WEB\TOOLS\L0-CANON\unified-design\RULES-ENV2-GEOMETRIE.md` | Règles de géométrie causale ENV2 (Plan 2) |
| `can_reuse` / `can_promote_symbol` | ⚠️ Partiel | `causal_cache.py` : chaînes de verdict `accept`/`reject_capture`/`reject_cycle_or_dangling`/`needs_proof` | Pas de nouvelle fonction ; utiliser les verdicts existants |
| 24 classes de gaps G1→G24 | ✅ Déclaré | `D:\DO\WEB\TOOLS\L0-CANON\unified-design\designs\taxonomie-gaps-G1-G24.md` | Lié au paradigme P5 (Plan 3) |

## 5. À implémenter

Les éléments suivants sont absents du codebase et doivent être implémentés avant que le SCV soit considéré complet :

1. `meta_repair_engine` — ✅ Spécifié/Implémenté → `D:\DO\WEB\TOOLS\L4-TOOLS\CTULU\tools\meta_repair_engine.py`
2. Règles Rhai de promotion / réemploi / routage (tranche 4 du paradigme 9) — ✅ Déclaré/Implémenté → `D:\DO\WEB\TOOLS\L4-TOOLS\CTULU\tools\rhai-scv-rules.rhai`
3. Embeddings réduits / centroïdes / clusters incrémentaux (tranche 3 du paradigme 9) — ✅ Déclaré/Implémenté → `D:\DO\WEB\TOOLS\L4-TOOLS\CTULU\tools\scv-embeddings.py`
4. Benchmark N0/N1/N2/N3 sur tâches répétées (tranche 5 du paradigme 9).

## 6. Preuve fraiche

Conforme au paradigme P9 (`niveau_N: 3`, `strate_L: 0`, `gate_C: 3`) de `D:\DO\WEB\TOOLS\L0-CANON\unified-design\designs\paradigmes-abstraction-levels.yaml`. Invariant `aucun_paradigme_n7` respecté.

## 7. Références

- **ADR** : `D:\DO\WEB\TOOLS\L0-CANON\GOVERNANCE-HUB\ADR\ADR-0232-scv-principle-vertical-essentialisant.md`
- **Prototype** : `D:\DO\WEB\TOOLS\L4-TOOLS\CTULU\tools\causal_cache.py`
- **Extraction vectorielle** : `D:\DO\WEB\TOOLS\L3-CITIZENS\LLUX\src\q243_loader.zig`
- **Règles géométrie ENV2** : `D:\DO\WEB\TOOLS\L0-CANON\unified-design\RULES-ENV2-GEOMETRIE.md`
- **Taxonomie des gaps G1→G24** : `D:\DO\WEB\TOOLS\L0-CANON\unified-design\designs\taxonomie-gaps-G1-G24.md`
- **Paradigme 9** : `D:\DO\WEB\TOOLS\L0-CANON\unified-design\paradigmes\PARADIGME-9-CACHE-COGNITIF-CAUSAL-ENV2.md`
- **Niveaux d'abstraction** : `D:\DO\WEB\TOOLS\L0-CANON\unified-design\designs\paradigmes-abstraction-levels.yaml`
- **Schéma SQL** : `D:\DO\WEB\TOOLS\L1-INFRA\DAX\data\causal_cache_schema.sql`
- **Moteur de réparation métacognitif** : `D:\DO\WEB\TOOLS\L4-TOOLS\CTULU\tools\meta_repair_engine.py`
- **Règles Rhai promotion / réemploi / routage** : `D:\DO\WEB\TOOLS\L4-TOOLS\CTULU\tools\rhai-scv-rules.rhai`
- **Couche géométrique (embeddings / centroïdes / clusters)** : `D:\DO\WEB\TOOLS\L4-TOOLS\CTULU\tools\scv-embeddings.py`
- **IntentHash** : `0xSCV_SPECIFICATION_20261217`
