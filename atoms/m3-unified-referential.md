---
type: M3-REFERENTIAL
name: m3-unified-env2-env3
version: "3.2.0"
status: active
intent_hash: 0xM3_UNIFIED_ENV2_ENV3_20261121
shard_id: "G"
turn_counter: "1"
timestamp: "2026-11-21T23:59:00Z"
wal_reference: "0x243"
stratum: "L0-CANON"
domain: "engineering-referential"
invariants:
  friction: 0.0
  entropy: 0.0
---

# Référentiel M3 Unifié et Partagé (ENV2 ↔ ENV3)

## 1. Préambule et Objectif de l'Harmonisation

Le présent document constitue la Source Unique de Vérité (SSoT) canonique et partagée entre les environnements ENV2 et ENV3. Son objectif est d'établir un protocole d'ingénierie horizontale synchronisé, garantissant une interopérabilité totale, un déterminisme d'exécution strict et une traçabilité cryptographique infalsifiable pour l'ensemble des agents et des dépôts du métacluster (GERIVDB, QUANTX, KEEP-X, RAGX, etc.).

## 2. Primitives M3 TREE et M3 BRANCH

### M3 TREE (Structure Spatiale & Décisionnelle)

**Définition :** Classe d'ingénierie topologique de décision formalisant la structure arborescente et fractale de la connaissance, les graphes de dépendances causales (ADMG) et les espaces latents.

**Invariant fondamental (« Ce que j'éteins, je le rallume ») :** Tout état allumé par l'agent doit être rallumé avant clôture de session, sauf ordre utilisateur explicite.

**Matrice de réversibilité :**

| État | Origine | Règle |
|------|---------|-------|
| ALLUMÉ (par l'agent) | Agent a initié l'allumage | Obligation absolue de rallumer après avoir éteint |
| ALLUMÉ (par l'utilisateur) | Utilisateur a initié | Attendre l'instruction de l'utilisateur |
| ÉTEINT (par l'agent) | Agent a initié l'arrêt | Relancer immédiatement avant clôture |
| ÉTEINT (par l'utilisateur) | Utilisateur a initié | Ne pas rallumer sans ordre |

**M3 BRANCH (Exécution & Traçabilité Contextuelle)**

**Définition :** Classe d'ingénierie de ramification isolant un flux d'exécution séquentiel sans impacter le tronc central (`main`).

**Pointeurs Merkle & WAL (0x243) :** Chaque modification effectuée sur une branche est signée par une empreinte Merkle unique, garantissant la traçabilité infalsifiable des décisions de l'agent. Chaque commit sur une branche produit un hash qui scelle l'état à cet instant.

**Règles de Fusion (CHECK / G-PROOF) :**

1. **Code de retour machine égal à zéro (`rc = 0`)** sur le nœud d'exécution (ENV2 ou équivalent)
2. **Preuve brute** (CDP, logs, hash SHA-256) du fonctionnement effectif
3. **Validation du gardien CHECK / G-PROOF** : aucun écart non documenté
4. **Écriture WAL** (hash/commit) après succès

## 3. Grille des Personas (C-P01 à C-P10)

| ID | Persona | Matheme | Section | Rôle Principal |
|----|---------|---------|---------|----------------|
| C-P01 | Poincaré | ATOM-M1-POINCARE | #archi | Géométrie, invariants, topologie des graphes MDU |
| C-P02 | Karpathy | ATOM-M4-KARPATHY | M4 | #usecase | Prototypage rapide, expérience développeur, IR lisible |
| C-P03 | Musk | ATOM-M3-MUSK | M3 | #perf | Contraintes physiques, rapport perf/ligne, bare-metal |
| C-P04 | Maxwell | ATOM-M1-MAXWELL | M1 | #grad | Thermodynamique, symétries, conservation, dissipation |
| C-P06 | LeCun | ATOM-M2-LECUN | M2 | #ml | Sémantique ML, autodiff, modèles du monde |
| C-P07 | Bellard | ATOM-M3-BELLARD | M3 | #code | Implémentation ultraminimal en C pur, émission binaire, arbitre final |
| C-P08 | Steinberger | ATOM-M4-STEINBERGER | M4 | #sdk | Architecture SDK, robustesse native (remplace Gardener) |
| C-P09 | Hassani | ATOM-M4-HASSANI | M4 | #neuro | IA bio-inspirée, plasticité locale, compétition sans rétroprop. |
| C-P10 | Gardien MDU | ATOM-M3-GARDIEN | M3 | #mdu / #keep-x | Cohérence écosystème GERIVDB, métacluster, notes causales |
| — | SideKeep-X | ATOM-M4-SIDKEEP | M4 | #keep-x | Extension Chrome MV3, scraping DOM Google Keep, tokens |

## 4. Filiation Évolutive (v1 → v3-keep-x)

### Branche v1 [SUPERSEDED] : Format séquentiel

- **E-01** : Tour à tour des points de vue
- **E-02** : Délibérations collégiales
- **E-03** : DAG ASCII synthèse style Bellard

### Branche v2 [KEEP] : Document collaboratif unique

- **E-04** : Document collaboratif unique partitionné en sections spécialisées
- **E-05** : Édition parallèle asynchrone
- **E-06** : Gardien tournant
- **E-07** : Règle d'arbitrage flash (30s)
- **E-08** : Fusion auto dans #merge

### Branche v3 [KEEP — Stable] : Dry-Run Enhanced

- **E-10** : Intelligence = Pruning Dry-Run
- **E-11** : Section #mdu (Alignement écosystème GERIVDB / métacluster / flux inter-dépôts)
- **E-12** : Gardien MDU (persona transverse)

### Branche v3-keep-x [KEEP — Actuel] : Notes Causal

- **E-13** : Section #keep-x (Notes causales DuckDB, déduplication SHA-256, merkle seal WAL-0x243)
- **E-14** : SideKeep-X collecteur (Extension Chrome MV3, scraping DOM Google Keep, injection token)
- **E-15** : Pré-prompt v3 étendu (Ajout section #keep-x, intégration NEXUS, cohérence GERIVDB)

## 5. Synapses et Connexions Transverses (NEXUS)

Le module NEXUS orchestre les interconnexions synchrones et asynchrones entre les différents sous-systèmes du métacluster :

**quantx ↔ nexus ↔ keep-x**

Propagation des états via des synapses formelles garantissant l'absence de perte de contexte lors des bascules inter-dépôts.

## 6. Sections Spécialisées du Document Collaboratif

Le document de travail partagé est partitionné en 12 sections spécialisées gérées en édition parallèle :

| Section | Persona | Rôle |
|---------|---------|------|
| `#archi` | Poincaré | Géométrie, invariants, structures fibrées, topologie graphes MDU |
| `#grad` | Maxwell | Analogies thermodynamiques, symétries, conservation, dissipation |
| `#perf` | Musk | Contraintes physiques, rapport perf/ligne, livraison rapide, bare-metal |
| `#ml` | LeCun | Sémantique ML, autodiff, modèles du monde |
| `#usecase` | Karpathy | Prototypage rapide, expérience développeur, visualisation, IR lisible |
| `#code` | Bellard | Implémentation ultraminimal en C pur, émission binaire, arbitre final |
| `#sdk` | Steinberger | Architecture SDK, robustesse native, rétrocompatibilité, livraison fiable |
| `#neuro` | Hassani | IA bio-inspirée, plasticité locale, compétition sans rétropropagation, auto-organisation |
| `#assert` | — | Validations formelles |
| `#merge` | — | Intégration et fusion |
| `#mdu` | Gardien MDU | Alignement écosystème GERIVDB / métacluster |
| `#keep-x` | Gardien MDU | Notes causales, DuckDB, déduplication SHA-256, merkle seal WAL-0x243 |

## 7. Méthodologie et Pré-Prompt v3

Avant l'exécution de toute tâche complexe, le pré-prompt v3 doit être injecté pour initialiser les rôles, activer le mode d'édition parallèle par sections et configurer le moteur de simulation.

```markdown
[PRÉ-PROMPT V3 — DRY-RUN ENHANCED]
Mode : Collaborative Parallel Engineering
Invariants : friction = 0.0, entropy = 0.0
Protocole : Pruning Dry-Run actif. Édition par sections spécialisées. Gardien MDU en charge de la cohérence. Arbitrage final par Bellard.
```

## 8. Gouvernance : Gardien MDU et Arbitrage Flash

**Gardien MDU (C-P10) :** Responsable permanent de la cohérence de l'écosystème GERIVDB, des atomes, des designs et de l'intégrité des notes causales (#keep-x).

**Arbitrage Flash (30s) & Bellard (C-P07) :** En cas de conflit d'implémentation entre sections, une délibération flash de 30 secondes est déclenchée. Si aucun consensus n'émerge instantanément, Bellard tranche de manière définitive et ultraminimale.

## 9. Principe Fondamental : « Intelligence = Pruning Dry-Run »

L'intelligence opérationnelle de l'agent réside dans sa capacité d'élagage par simulation à sec (Pruning Dry-Run) : tester mentalement ou en sandbox les trajectoires d'exécution, éliminer les branches inefficaces ou erronées avant toute concrétisation sur le dépôt cible.

## 10. Format de Preuve Brute

Toute validation de branche ou de tâche critique exige la fourniture d'une preuve brute normalisée comprenant :

| Élément | Description |
|---------|-------------|
| Type de preuve | Logs d'exécution, captures CDP, empreinte SHA-256 ou hash de commit WAL |
| Code de retour | `rc = 0` obligatoire |
| Horodatage UTC | Format ISO 8601 (`YYYY-MM-DDTHH:MM:SSZ`) |
| Référence WAL | Pointeur explicite (ex: `WAL-0x243`) |

---

Fin du Référentiel M3 Unifié et Partagé (ENV2 ↔ ENV3).
