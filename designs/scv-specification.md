---
type: SPEC
version: 1.0.0
status: active
intent_hash: 0xSCV_SPECIFICATION_20261217
---

# SCV — Principe de Sublation Causal Vertical

Spécification du principe SCV (Sublation Causal Vertical) formalisé par ADR-0232.
Définit les 7 étages de sublation causale, les artefacts associés, et le mapping vers les dépôts gerivdb.

## 1. Vue d'ensemble

Le SCV organise la connaissance causale de l'écosystème gerivdb en 7 étages (N0→N6), chacun correspondant à un paradigme d'abstraction et à un ensemble d'artectifacts concrets (binaires, sources, règles, spécifications).

Chaque étage possède :
- Un nom de paradigme
- Un niveau d'abstraction (N0 à N6)
- Des artefacts de référence (binaires, sources, configs)
- Des règles de gouvernance associées

## 2. Table de mapping des étages

| Étage | Paradigme | Niveau | Artefacts | Dépôt | Statut |
|-------|-----------|--------|-----------|-------|--------|
| Étage 0 | Socle causal | N0 | `causal_cache.py` | gerivdb/CTULU | ✅ Actif |
| Étage 1 | Chargement Q243 | N1 | `q243_loader.zig` | gerivdb/LLUX | ✅ Actif |
| Étage 2 | Binaire LLUX | N2 | `llux.exe` (binaire) + `q243_loader.zig` (source) | gerivdb/LLUX | ✅ Actif |
| Étage 3 | Règles géométrie | N3 | `RULES-ENV2-GEOMETRIE.md` | gerivdb/unified-design | ⏳ Plan 2 |
| Étage 4 | Taxonomie gaps | N4 | Taxonomie G1→G24 | gerivdb/unified-design | ⏳ Plan 3 |
| Étage 5 | Moteur de réparation | N5 | `meta_repair_engine` | gerivdb/CTULU | ⏳ Plan 4 |
| Étage 6 | Règles Rhai | N6 | Règles promotion/réemploi/routage | gerivdb/CTULU | ⏳ Plan 5 |

## 3. Références cassées — correction

### 3.1 llux.exe

**Avant correction** : `llux.exe` marqué comme ❌ Absent dans le spec historique.

**Après correction** : `llux.exe` ✅ Existe → `D:\DO\WEB\TOOLS\L3-CITIZENS\LLUX\zig-out\bin\llux.exe` → lié à l'Étage 2.

Preuve : fichier présent dans `zig-out/bin/` du dépôt `gerivdb/LLUX` (chemin canonique : `D:\DO\WEB\TOOLS\L3-CITIZENS\LLUX\zig-out\bin\llux.exe`). Entrée SOT active dans `L3-CITIZENS.yaml` (repo: gerivdb/LLUX, local_path: `D:\DO\WEB\TOOLS\L3-CITIZENS\LLUX`, status: active).

### 3.2 q243_loader.zig

Source associée à l'Étage 2, présente à `D:\DO\WEB\TOOLS\L3-CITIZENS\LLUX\src\q243_loader.zig`.

## 4. À implémenter

Les éléments suivants restent à implémenter (hors llux.exe, déjà présent) :

- RULES-ENV2-GEOMETRIE.md (Plan 2)
- Taxonomie gaps G1→G24 (Plan 3)
- meta_repair_engine (Plan 4)
- Règles Rhai promotion/réemploi/routage (Plan 5)
- Embeddings / centroïdes / clusters incrémentaux (Plan 6)
- Benchmark N0/N1/N2/N3 (Plan 7)

## 5. Dépendances

Plan 1 (correction llux.exe) est la dépendance critique : il valide que l'artefact binaire de l'Étage 2 existe avant d'implémenter les étages supérieurs qui en dépendent.

## 6. Références

- ADR-0232 : Principe SCV — Sublation Causal Vertical
- `causal_cache.py` : `D:\DO\WEB\TOOLS\L4-TOOLS\CTULU\tools\causal_cache.py`
- `q243_loader.zig` : `D:\DO\WEB\TOOLS\L3-CITIZENS\LLUX\src\q243_loader.zig`
- `llux.exe` : `D:\DO\WEB\TOOLS\L3-CITIZENS\LLUX\zig-out\bin\llux.exe`
- SOT L3-CITIZENS : `D:\DO\WEB\TOOLS\L0-CANON\GOVERNANCE-HUB\sot\L3-CITIZENS.yaml`
