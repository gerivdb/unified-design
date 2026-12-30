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

Tous les éléments du SCV sont implémentés. **Liste vide.**

### 5.1 — Consommateur CUBE-A (L0-CANON)

Le repo `gerivdb/CUBE-A` (`D:\DO\WEB\TOOLS\L0-CANON\CUBE-A`) consomme le SCV
via le module d'adaptation `cube_a/scv_adapter.py` :

- `serialize_concepts(engine)` : convertit barcodes, anti-loops et nombres de
  Betti de CUBE-A en concepts `.causal`.
- `validate_with_causal_cache(concepts, db_path)` : build + check via
  `causal_cache.py`, retourne les verdicts SCV.
- `prove_barcode(barcode, db_path)` : preuve matérielle SHA-256 + timestamp
  UTC sur le barcode CUBE-A, stockée dans la table `proofs`.
- `route_concepts(verdicts, db_path)` : règles Rhai SCV, routage N0-N4.
- `CubeAEngine.scv_integrate(db_path)` : intégration dans le pipeline
  `engine.run()` de CUBE-A.

Voir `D:\DO\WEB\TOOLS\L0-CANON\GOVERNANCE-HUB\ADR\ADR-0232-scv-cube-a-integration.md`
pour la décision d'architecture.

Le dernier élément (benchmark N0/N1/N2/N3, tranche 5 du paradigme 9) est passé
à l'état implémenté et documenté à la section 8.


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
- **Benchmark N0/N1/N2/N3 (tranche 5 du paradigme 9)** : `D:\DO\WEB\TOOLS\L4-TOOLS\CTULU\tools\scv-benchmark.py`
- **Rapport de premier benchmark** : `D:\DO\WEB\TOOLS\L4-TOOLS\CTULU\REPORTS\BENCHMARK_SCV_N0N3_20261217194306Z.md`
- **IntentHash** : `0xSCV_SPECIFICATION_20261217`

## 8. Benchmark N0/N1/N2/N3 (tranche 5 du paradigme 9)

### 8.1 Script

`D:\DO\WEB\TOOLS\L4-TOOLS\CTULU\tools\scv-benchmark.py` (IntentHash `0xSCV_BENCHMARK_N0N3_20261217`).

### 8.2 Appel sequence

```
build (causal_cache.py build <corpus> <db>)  -- prérequis L3
  → check (causal_cache.py check <db>)        -- détection cycles / refs dangling / verdicts
    → réutilisation par niveau :
        N0 (déterministe)        : reuse profondeur 1, pointeur REF, promotion autorisée
        N1 (géométrique)         : scv-embeddings (embeddings + centroïdes + clusters + stabilité)
        N2 (réemploi conditionnel): reuse profondeur 2, needs_proof avec preuve accepté
        N3 (arbitrage)           : reuse profondeur 3, needs_proof sans preuve, arbitrage
  → journalisation de chaque run (latence, tokens, verdict) dans la table `runs`
```

Le benchmark exécute 3 tâches répétées sur chacun des 4 niveaux, sur `iterations` répétitions :

1. `ref_resolution` — recherche directe d'un REF dans la table `concepts`.
2. `cycle_detection` — `causal_cache.py check` (détection de cycle, refs dangling).
3. `subgraph_reuse` — `causal_cache.py reuse <db>  --depth N` (ou couche géométrique pour N1).

### 8.3 Métriques attendues

| Métrique | Signification |
|---|---|
| Latence (mean / p50 / p99 / min / max, ms) | Temps d'exécution par (niveau, tâche) |
| Tokens estimés (moyenne) | `len(texte) // 4` par appel |
| Taux de succès (verdict `accept`) | Proportion de verdicts accept |
| Stabilité des clusters | score, variance intra-cluster, dérive de centroïde (N1) |
| Nombre d'itérations | répétitions par (niveau, tâche) |

### 8.4 Contrat Probe Budget

- Sondes parallélisées (ThreadPoolExecutor) lorsque le nombre de cibles > 3.
- Timeout ≥ 3 × p99 documenté par (niveau, tâche).
- Fail hard sur tout import manquant (règle No Silent Import Masking).
- Fenêtres console cachées sous Windows (règle Win32 Hidden Window / CREATE_NO_WINDOW).

### 8.5 Rapport de premier benchmark

- Fichier : `D:\DO\WEB\TOOLS\L4-TOOLS\CTULU\REPORTS\BENCHMARK_SCV_N0N3_20261217194306Z.md`
- JSON : `D:\DO\WEB\TOOLS\L4-TOOLS\CTULU\REPORTS\BENCHMARK_SCV_N0N3_20261217194306Z.json`
- Hash SHA-256 du rapport : `8fda5b8cbdc23927b521a82e392596d7ebbe0a4413e589aee7e09a74a20fe2b1`
- Horodatage UTC : `2026-12-17T19:43:06Z`
- Matériel : ENV2 (2× Intel Xeon E5620 @ 2.4 GHz, 24 Go DDR3 ECC, pas d'AVX2)
- Corpus : 7 refs, 6 concepts acceptés, 1 rejeté (en-tête invalide), 8 relations, 0 cycle, 0 ref dangling.

Résultat saillant : N1 (géométrique) réduit drastiquement la latence de réemploi (≈6 ms contre ≈1050 ms pour N0/N2/N3) avec un taux de succès de 100 % et une stabilité de cluster parfaite (score 1.0).
