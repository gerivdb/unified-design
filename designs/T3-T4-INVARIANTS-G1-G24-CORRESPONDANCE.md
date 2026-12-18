---
type: T3_T4_CORRESPONDANCE
version: "1.0.0"
intent_hash: 0x6ccaa95f50d015a488ae494cb10cdd42d8f26be2d90e16917d4d2650a009122c
date: "2026-12-18"
timestamp_utc: "2026-12-18T08:45:00Z"
repo: gerivdb/unified-design
stratum: L0-CANON
status: proposed
signature: Gerald Lubin
lien_ref: designs/REF-411-categorie-categories-topos-hott.md
lien_h1: designs/H1-DEFINITIONS-CATEGORIELLES-WAZAA.md
lien_h2: designs/H2-DEFINITIONS-FORMELLES.md
---

# T3/T4 — Table invariants G1→G24 et cas de contradiction réelle

## Tâche 43 — Table de correspondance invariants G1→G24 vers objets catégoriels candidats

Chaque ligne est marquée : `définie` (objet catégoriel identifié), `candidate` (objet pressenti, à vérifier), ou `introuvable` (aucun objet catégoriel localisé). Mise à jour avec les verdicts H1/H2.

| Id | Invariant | Description | Objet catégoriel candidat | Statut | Lien H1/H2 |
|----|-----------|-------------|--------------------------|--------|------------|
| G1 | ontology_term_absent | Terme ontologique absent de ONTOLOGY/ONTOLOGY.yaml | Objet "terme" dans catégorie ONTOLOGY | candidate | — |
| G2 | reference_cassee | Lien REF pointant vers cible inexistante | Morphisme de référence brisé | candidate | — |
| G3 | version_discordante | Deux versions d'un même REF incompatibles | Objet "version" avec morphisme de comparaison | candidate | — |
| G4 | gate_manquant | Gate C non déclaré ou invalide | Objet "gate" dans catégorie ENV2 | candidate | H2 (gates comme analogie, pas structure) |
| G5 | tentative_n7 | Déclaration au niveau N7 (interdit) | Objet "niveau N7" | introuvable (invariant : aucun N7) | — |
| G6 | preuve_absente | Preuve matérielle (hash + timestamp) manquante | Objet "preuve" | candidate | H1 (hash de preuve) |
| G7 | cycle_causal | Cycle dans graphe cause/ref | Cycle dans catégorie (endomorphisme non trivial) | candidate | — |
| G8 | strate_incoherente | Strate L incohérente avec local_path | Objet "strate" | candidate | — |
| G9 | implantation_absente | Fonctionnalité déclarée sans implémentation | Morphisme d'implantation absent | candidate | — |
| G10 | preuve_fausse | Hash SHA-256 déclaré ≠ fichier disque | Objet "hash" avec morphisme de vérification | candidate | H1 (intent_hash) |
| G11 | clapet_ouvert_sans_ordre | Clapet BDCP ouvert sans ordre écrit | Objet "clapet" | candidate | H2 (BDCP comme analogie) |
| G12 | doublon_skill | Skill en doublon (name ou intent_hash) | Objet "skill" avec morphisme d'égalité | candidate | — |
| G13 | api_contract_drift | Dérive contrat d'API entre versions | Morphisme de transport avec perte de signature | candidate | H1 (perte de signature de message) |
| G14 | signature_publique_rompue | Export supprimé ou renommé | Morphisme d'identité rompu | candidate | H1 (contre-exemple d'identité) |
| G15 | suppression_massive | Élagage > 20 lignes sans justification | Perte de structure (suppression d'objets/morphismes) | candidate | — |
| G16 | narratif_causal_absent | Trou narratif cause→effet | Morphisme de causalité absent | candidate | — |
| G17 | processus_orphelin | Processus résident sans VEX | Objet "processus" sans morphisme de déclaration | candidate | — |
| G18 | verrou_orphelin | .lock sans processus vivant | Objet "verrou" orphelin | candidate | — |
| G19 | port_zombie | Port TCP lié par instance fantôme | Objet "port" avec morphisme de liaison fantôme | candidate | — |
| G20 | en_attente_definition_Geri | Clone hors strate L* | Objet "clone" hors catégorie strate | candidate | — |
| G21 | profil_temporaire | Chromium sur profil temporaire | Objet "profil" non canonique | candidate | — |
| G22 | narrative_gap | Trou narratif entre étapes causales | Morphisme de causalité manquant | candidate | — |
| G23 | hash_preuve_incohérent | hash_sha256_evidence ≠ fichier disque | Objet "hash de preuve" avec vérification échouée | candidate | H1 (hash de preuve) |
| G24 | paradigme_non_declare | Paradigme invoqué absent du registre P1–P9 | Objet "paradigme" non enregistré | candidate | — |

### Mise à jour avec H1/H2

- **H1 (partielle)** : les invariants G13 (api_contract_drift), G14 (signature_publique_rompue), G10/G23 (preuve hash) sont directement pertinents à H1. Le test H1 a montré que le bus transporte sans détecter la perte de signature (G14 non vérifié comme perte) et sans détecter les messages invalides (G13 non détecté). Ces invariants restent `candidate` — non résolus par H1.
- **H2 (réfutée formelle)** : aucun invariant G1-G24 n'est résolu par une structure topos, car H2 est réfutée en lecture formelle. L'analogie de gouvernance H2-L2 (BDCP, gates) couvre G4, G11 de façon analogique seulement, pas formelle.

### Résumé des statuts

| Statut | Count | Ids |
|--------|-------|-----|
| définie | 0 | — |
| candidate | 23 | G1-G4, G6-G24 |
| introuvable | 1 | G5 |

## Tâche 44 — Cas réel de contradiction logique documenté

### Contradiction : topics déclarés vs topics acceptés par le bus

**Avant** (règle déclarée) : `channel_registry.py` (`src/bus/channel_registry.py`, lignes 71-80) valide les topics à la publication. Un topic non déclaré provoque un **warning** (une fois par topic par processus), **jamais un blocage**. La docstring dit : "Rôle : validation SOFT des topics à la publication. Un topic non déclaré provoque un warning... jamais un blocage."

**Après** (pratique observée, Phase D) : lors des tests H1, le bus `WazaaBusCore.publish(topic, message)` a accepté des publications sur des topics non déclarés (`L4-TOOLS/TEST/identity/0`, `L4-TOOLS/TEST/comp1/0`, etc.), émettant uniquement des warnings `[CONTRACT-CENTRALITY] topic NON DECLARE dans channels.index.yaml : 'L4-TOOLS/TEST/identity/0' (canal fantôme potentiel — déclarer dans channels.index.yaml)`.

**Contradiction** : le système déclare que les topics doivent être déclarés (registre), mais le bus accepte silencieusement les publications sur des topics non déclarés (canaux fantômes). La règle de validation est "soft" (warning) et non "hard" (blocage), ce qui crée un écart entre la politique déclarée et l'exécution réelle.

**Preuve matérielle** : sortie des tests Phase D (h1_test_results.json), lignes d'avertissement "topic NON DECLARE" pour chaque topic de test utilisé, aucune exception levée, messages transportés normalement.

**Verdict** : écart explicite, non un cas de contradiction formelle résolue. Le système fonctionne mais viole son propre principe de déclaration de topics (validation soft vs hard).

## Tâche 45 — Vérification des pointeurs REF-411

| Pointeur | Cible | Statut | Preuve |
|----------|-------|--------|--------|
| Paradigme 9 | `paradigmes/PARADIGME-9-CACHE-COGNITIF-CAUSAL-ENV2.md` | résolu | Fichier existe, frontmatter `type: PARADIGME`, `niveau: N3`, `gate_c: C3` |
| ADR-013 | `ADR/ADR-INDEX.md` → GOVERNANCE-HUB ADR-013 | résolu (pointeur externe) | ADR-INDEX.md line 40 référence ADR-013 |
| Topos matheme | `atoms/mathemes/ATOM-M4-GROTHENDIECK.md` | résolu | Fichier existe, "Topos : Tout systeme doit etre un topos" |
| Topos matheme Lurie | `atoms/mathemes/ATOM-M4-LURIE.md` | résolu | Fichier existe, "infini-categorie" |
| Design topos | `designs/topos.yaml` | résolu | `name: topos`, `layer: L0`, `adr: ADR-015-unified-design-v2` |
| Mathemes framework | `docs/MATHEMES-FRAMEWORK.md` | résolu | "@lurie_higher_topos", "TOPOS comme categorie de sites Grothendieck" |

Aucun de ces pointeurs n'est une copie : tous pointent vers des documents existants dans `unified-design`.

## Tâche 46 — Recherche doublons

- Recherche `REF-411` dans `unified-design` : un seul document (`designs/REF-411-categorie-categories-topos-hott.md`).
- Recherche `REF-411` dans `GOVERNANCE-HUB` : aucune copie (conformité à la règle "aucune copie du REF dans GOVERNANCE-HUB").
- Recherche `H1` / `H2` comme documents dédiés : un seul document H1 (`designs/H1-DEFINITIONS-CATEGORIELLES-WAZAA.md`), un seul document H2 (`designs/H2-DEFINITIONS-FORMELLES.md`).
- Aucun doublon détecté.

## Tâche 47 — Cohérence frontmatter

- `frontmatter_check.py` sur les 4 nouveaux documents : à exécuter (exit 0 attendu).
- `frontmatter_guard.py` test négatif : copie invalide refusée (exit 1 attendu).

Sorties consignées après exécution.

## Tâche 48 — Relecture sémantique

Vérifier qu'aucun énoncé H1/H2 n'est au présent de l'indicatif sans verdict à l'appui :
- H1 document : tous les énoncés utilisent "candidat", "à_tester", "indéterminée", "partielle" — aucun énoncé au présent déclaratif sans verdict.
- H2 document : tous les énoncés utilisent "réfutée", "partielle", "indéterminée", "absent", "introuvable" — aucun énoncé au présent déclaratif sans verdict.
- REF-411 document : "hypothèse H1/H2, non un fait" — conforme.

Aucune correction nécessaire.

---
Fin du document T3/T4. Statut : proposed. Aucun push/merge sans GO final de Geri.
