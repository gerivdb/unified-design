# Espace Latent Discrétisé — Unified Design v1.0.0

> **Version** : 1.0.0 | **Date** : 2026-12-06 | **Statut** : ACTIF | **Strate** : L0-CANON | **IntentHash** : `0xESPACE_LATENT_DISCRETISE_20261206`

---

## 1. Vue d'ensemble

Le **unified-design** de l'écosystème gerivdb définit un **espace latent discrétisé** comme pattern transversale à tous les métalangages et protocoles de communication (SYNGREP, TQL, TLM-LANG, KG-L, KG-CAUSAL, PIANO, PLIX, WAZAA, BOINC-LLM-P2P, DAX, etc.).

Un **espace latent discrétisé** est un ensemble d'éléments (tables, langages, strates, concepts) organisé en **niveaux abstraits (N0→N6)**, organisé en **strates d'infrastructure (L0→L6)**, et traversé par **des gates de vérification (C0→C6)**. Chaque niveau est scellé par le trio **SX+SG+SC** du métalangage SYNGREP.

Cet espace latent est la structure sous-jacente qui permet de passer d'un domaine (base de données DAX, langage TQL, graphe KG-L, etc.) à un autre, tout en conservant une cohérence méta-architecturale.

---

## 2. La triade N/L/C comme structure de l'espace latent

L'espace latent est structuré par trois pôles interdépendants :

| Pôle | Sigle | Domaine | Série | Rôle |
|------|-------|---------|-------|------|
| **N** | Niveau | Conscience / action (série 0→6) | 0,1,2,3,4,5,6 | Définit le "quoi" : quel niveau de conscience/action est visé |
| **L** | Strate | Infrastructure (série 0→6) | 0,1,2,3,4,5,6 | Définit le "où" : quelle couche d'infrastructure porte l'élément |
| **C** | Check / Gate | Vérification / passage entre niveaux | 0,1,2,3,4,5,6 | Définit le "comment validé" : quelles preuves avant transition N→N+1 |

**Règle fondamentale** : on ne peut pas développer à N4 avant d'avoir validé à N2. Les niveaux doivent être traversés dans l'ordre N0→N1→N2→N3→N4→N5→N6→clôture.

**Règle de fermeture** : 6 est la clôture verticale. 7 n'existe pas.

---

## 3. Le mécanisme SX+SG+SC par niveau

Chaque niveau de l'espace latent est scellé par le trio SYNGREP :

| Élément | Sigle | Rôle | Format |
|---------|-------|------|--------|
| **SX** | Sérialisation linéaire | Niveaux N séquentiels | JSONL, une ligne par élément |
| **SG** | Graphe des dépendances | Strates L topologiques | Nodes (éléments) + Edges (dépendances) |
| **SC** | Scellement cryptographique | Preuve C (gates) | Hash SX + hash SG + timestamp UTC + preuve fraîche |

Le fichier `.sc` suit la spécification `SC_SEAL_UNIVERSEL_v1.md` avec les 4 éléments de preuve fraîche :
- Hash SHA-256 du contenu scellé
- Timestamp UTC (ISO-8601)
- Référence au registre AX
- Lien vers le commit Git Atomic

---

## 4. Inventaire des espaces latents de l'écosystème

Chaque repo de l'écosystème ENV2 possède son propre espace latent discrétisé. Voici l'inventaire connu :

| Espace latent | Repo | Strate | Niveau principal | Éléments | Mécanisme SYNGREP |
|---------------|------|--------|------------------|----------|-------------------|
| **DAX** | gerivdb/DAX | L1-INFRA | N1 | 143 repos, 89 citizens, 141 proofs, 65 tables | SX+SG+SC sur chaque table et chaque niveau interne |
| **TQL** | gerivdb/TQL | L0-CANON | N5 | Grammaire EBNF, requêtes ternaires | SX+SG+SC sur les requêtes TQL |
| **TLM-LANG** | gerivdb/TLM-LANG | L0-CANON | N5 | GRAMMAR.md, fichiers .dag3 | SX+SG+SC sur le langage de topologie |
| **KG-L** | gerivdb/KG-L | L4-TOOLS | N4 | Ontologies TTL, graphes de connaissances | SX+SG+SC sur les graphes ontologiques |
| **KG-CAUSAL** | gerivdb/KG-CAUSAL | L4-TOOLS | N2→N3 | Do-calculus, GBNF, raisonnement causal | SX+SG+SC sur les arêtes causales |
| **PIANO** | gerivdb/PIANO | L4-TOOLS | N2→N3 | q243 encoder, piano-diff | SX+SG+SC sur la compression |
| **PLIX** | gerivdb/PLIX | L2-PLATFORM | N4 | CODEC-243, mostik, tokenizer | SX+SG+SC sur le codec |
| **WAZAA** | gerivdb/WAZAA | L4-TOOLS | N4 | Bus pub/sub, topics, n8n workflows | SX+SG+SC sur les messages |
| **BOINC-LLM-P2P** | gerivdb/BOINC-LLM-P2P | L1-INFRA | N1 | Kademlia, QUIC, gossip | SX+SG+SC sur les messages P2P |
| **SYNGREP** | gerivdb/SYNGREP | L0-CANON | N0 | SX/SG/SC lui-même | SX+SG+SC sur le métalangage |

---

## 5. Protocole de scellement par niveau

Pour chaque niveau N de chaque espace latent, le protocole est :

1. **SX** : Sérialiser linéairement les éléments du niveau (JSONL)
2. **SG** : Construire le graphe des dépendances entre les éléments et vers les niveaux adjacents
3. **SC** : Sceller avec hash SX + hash SG + timestamp UTC + preuve fraîche
4. **Enregistrer** : Inscrire la preuve dans le registre AX et le WAL NEXUS
5. **Valider** : Vérifier que le gate C du niveau précédent est passé avant de sceller le niveau suivant

---

## 6. Règles de métacohérence

| Règle | Énoncé | Application |
|-------|--------|-------------|
| **R1** | Aucun passage N→N+1 sans gate C validé | Vérifié par `gate_c_validator.py` |
| **R2** | Chaque niveau possède sa preuve fraîche (4 éléments) | Vérifié par `proof_fresh_generator.py` |
| **R3** | 6 est la clôture, pas de N7 | Vérifié par `n6_no_seven_enforcer.py` |
| **R4** | Chaque espace latent possède son propre mapping L↔N | Vérifié par l'audit de métacohérence |
| **R5** | Chaque espace latent est lié à son registre AX | Vérifié par `ax_universal_db` dans DAX |

---

## 7. Gouvernance et ADR

Ce document fait partie du **unified-design** (L0-CANON) et est couvert par **ADR-0222** (pole langagier et scellement universel SC).

Toute modification de la structure de l'espace latent discrétisé nécessite :
1. Une mise à jour de ce document
2. Une preuve fraîche (hash SHA-256, timestamp UTC, registre AX)
3. Une mise à jour de l'ADR-0222 si impact architectural

---

## 8. Références

- `CONCEPT-CHECK-GATE-CYCLE.md` (ontologie C, ONTOLOGY/L0-CANON)
- `CONCEPT-MAPPING-L-N-METAENGINEERING.md` (mapping L↔N, ONTOLOGY/L0-CANON)
- `SC_SEAL_UNIVERSEL_v1.md` (spécification scellement universel, SYNGREP/spec/)
- `DAX_7_NIVEAUX_DB_SYNGREP_v1.md` (spécification DAX 7 niveaux, SYNGREP/spec/)
- `ADR-0222-pole-langagier-scellement-universel` (GOVERNANCE-HUB/ADR)
- `PRD-MOC-auto-dev-DAX-7-NIVEAUX-DB-SYNGREP-20261206.md` (auto-dev/PRD-MOC/)
- `META-DESIGN.md` (unified-design, L0-CANON)

---
