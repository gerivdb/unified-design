---
type: rule
version: "1.0.0"
status: proposed
date: "2026-12-17"
intent_hash: 0xRULES_ENV2_GEOMETRIE_20261217
repo: gerivdb/unified-design
stratum: L0-CANON
---

# RULES-ENV2-GEOMETRIE — Règles de géométrie causale ENV2

## 1. Objectif

Définir les règles de géométrie causale pour ENV2, socle des plans 3-7 du SCV (Sublation Causal Vertical). Trois opérateurs ternaires régissent l'espace causal :

- `+` capture : ajout de matière conceptuelle (points, arêtes, indexation)
- `–` réduction : validation, rejet, fermeture de cycles, suppression d'arêtes
- `↔` émergence : transition, réemploi de sous-graphe borné, réexpansion

## 2. Déclencheur

Toute opération de géométrie causale ENV2 : capture de concepts `.causal`, réduction de graphe de relations, émergence par réemploi (`reuse`), vérification de proximité, gestion de centroïdes et de clusters stables.

## 3. Mapping ternaire +/–/↔ vers opérations géométriques

| Opérateur | Sens SCV | Opération géométrique | Fichier réel (chemin absolu) | Fonction |
|---|---|---|---|---|
| `+` | Capture / matière / indexation | Ajout d'un point conceptuel et de ses arêtes dans l'espace causal | `D:\DO\WEB\TOOLS\L4-TOOLS\CTULU\tools\causal_cache.py:138` | `build()` |
| `–` | Réduction / validation / rejet | Suppression/validation d'arêtes, détection cycles, refs dangling | `D:\DO\WEB\TOOLS\L4-TOOLS\CTULU\tools\causal_cache.py:248` | `check()` |
| `↔` | Transition / émergence / réemploi | Réexpansion d'un sous-graphe borné par REF | `D:\DO\WEB\TOOLS\L4-TOOLS\CTULU\tools\causal_cache.py:315` | `reuse()` |
| `+` | Extraction vectorielle | Chargement tenseur `.q243`, déquantisation | `D:\DO\WEB\TOOLS\L3-CITIZENS\LLUX\src\q243_loader.zig:101` / `:350` | `Q243File.open()` / `readSourceTensor()` |

### Lois ternaires implémentées

- L1 `+` → `–` : `build` doit être suivi de `check` avant tout `reuse`.
- L2 `–` → `↔` : `check` produit un verdict ; `needs_proof` / `reject_*` bloquent la réutilisation.
- L3 `↔` → `+` : `reuse` exporte un sous-graphe borné qui alimente une nouvelle capture.

## 4. Règles de proximité, centroïde, cluster stable

### R-1 — Proximité causale

Deux concepts sont proches s'ils partagent une arête directe (`cause`, `effet`, `ref`) ou un chemin de longueur ≤ 2 dans le graphe de relations.

### R-2 — Centroïde

Le centroïde d'un cluster est le concept de plus haut degré (somme des poids entrants + sortants). Un centroïde ne peut pas être rejeté par `reject_capture`.

### R-3 — Cluster stable

Un cluster est stable s'il ne contient aucun cycle détecté par DFS et aucune référence dangling (pointe vers un concept absent du registre).

## 5. Règles de rejet (alignées sur verdicts causal_cache.py)

### R-4 — Rejet capture

Un concept dont `status == "capture"` → verdict `reject_capture`. Interdit d'ajouter ce concept à un cluster sans résolution préalable de son statut.

### R-5 — Rejet cycle

Un concept appartenant à un cycle détecté par DFS → verdict `reject_cycle_or_dangling`.

### R-6 — Rejet dangling

Une référence pointant vers un concept absent du registre des concepts → verdict `reject_cycle_or_dangling`.

### R-7 — Accept / needs_proof

Un concept avec preuve matérielle (`proofs.exit_code = 0`) → verdict `accept`. Sans preuve → verdict `needs_proof`, bloquant tout `reuse`.

## 6. Invariants

### I-1 — Aucun paradigme n7

`aucun_paradigme_n7` : aucun concept ne peut opérer au niveau d'abstraction 7. Fermeture à 6 niveaux maximum.

### I-2 — Fermeture à 6 niveaux

Toute chaîne de réemploi `↔` (`reuse()`) est bornée à 6 niveaux de profondeur (paramètre `depth` de `reuse()`, défaut 2).

## 7. Preuves et liens

- **causal_cache.py** : `D:\DO\WEB\TOOLS\L4-TOOLS\CTULU\tools\causal_cache.py`
- **Schéma SQL DAX** : `D:\DO\WEB\TOOLS\L1-INFRA\DAX\data\causal_cache_schema.sql`
- **scv-specification.md** : `D:\DO\WEB\TOOLS\L0-CANON\unified-design\designs\scv-specification.md`
- **ADR-0232** : `D:\DO\WEB\TOOLS\L0-CANON\GOVERNANCE-HUB\ADR\ADR-0232-scv-principle-vertical-essentialisant.md`

## 8. Preuve matérielle

Hash SHA-256 du document + timestamp UTC (calculés à l'écriture finale).

Hash SHA-256 : 8528F56D8E178DA59AE95A8D99D1CFBF9B83A2737446463193EB31D852682627
Timestamp UTC : 2026-12-17T19:17:01Z

## Anti-patterns bloqués

- Ajouter un concept `reject_capture` à un cluster.
- Créer un cycle dans le graphe de relations.
- Référencer un concept absent (dangling).
- Dépasser 6 niveaux de réemploi `↔`.
- Déclarer un cluster stable sans vérification de proximité / centroïde.
- Déclarer "propagé" sans hash SHA-256 identique source/cible.

## Référence ADR

- **ADR** : ADR-0232-scv-principle-vertical-essentialisant.md
- **IntentHash** : 0xRULES_ENV2_GEOMETRIE_20261217
- **Dépôt** : gerivdb/unified-design (L0-CANON)
- **Statut** : proposed
- **Màj requise si** : statut ADR passe à deprecated ou superseded
