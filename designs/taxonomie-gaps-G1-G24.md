---
type: TAXONOMIE
version: "1.0.0"
status: proposed
date: "2026-12-17"
intent_hash: 0xTAXONOMIE_GAPS_G1_G24_20261217
repo: gerivdb/unified-design
stratum: L0-CANON
paradigme: P5
niveau_N: 1
gate_C: 1
---

# Taxonomie des 24 classes de gaps G1→G24 (paradigme P5)

## 1. Objectif

Inventaire des 24 classes de gaps du paradigme P5 (Taxonomie des Gaps) du SCV (Sublation Causal Vertical). Chaque gap est une classe de contradiction/défaillance détectable dans l'écosystème gerivdb, rattachée à un niveau d'abstraction N (0–6), une strate L, un gate C et un paradigme P.

## 2. Invariant

`aucun_paradigme_n7` : aucun des 24 gaps n'est associé au niveau d'abstraction N7. La fermeture est bornée à 6 niveaux maximum. Vérifié dans la section 3 (tous les niveaux N ∈ {0,1,2,3,4,5,6}, aucun N7).

## 3. Taxonomie G1→G24

| Id | Nom court | Description | Niveau N | Strate L | Gate C | Paradigme | Exemple de détection ou de rejet |
|----|-----------|-------------|----------|----------|--------|-----------|----------------------------------|
| G1 | `ontology_term_absent` | Terme ontologique absent de `ONTOLOGY/ONTOLOGY.yaml`. | N0 | L0 | C1 | P5 | `ontology-term-gate --strict <doc>.md` termine en erreur (terme non déclaré). |
| G2 | `reference_cassee` | Lien REF / répertoire pointant vers une cible inexistante. | N1 | L1 | C1 | P5 | `causal_cache check` rapporte des `refs dangling` (dst_ref absente de concepts). |
| G3 | `version_discordante` | Deux versions d'un même REF incompatibles entre elles. | N1 | L1 | C2 | P5 | Hash SHA-256 de la source ≠ hash de la cible déclarée. |
| G4 | `gate_manquant` | Gate C non déclaré ou invalide sur un document gouvernant. | N2 | L2 | C1 | P5 | Frontmatter `gate_c` absent ou hors plage C1–C6. |
| G5 | `tentative_n7` | Tentative de déclaration au niveau d'abstraction N7 (interdit). | N6 | L0 | C6 | P5 | `paradigmes-abstraction-levels.yaml` déclare `niveau_N: 7`. |
| G6 | `preuve_absente` | Preuve matérielle (hash + timestamp) manquante. | N2 | L1 | C2 | P2 | `preuve_fraiche` vide dans le frontmatter du document. |
| G7 | `cycle_causal` | Cycle détecté dans le graphe de relations (`cause`/`ref`). | N3 | L2 | C3 | P4 | `causal_cache check` (DFS) détecte un cycle et rend `reject_cycle_or_dangling`. |
| G8 | `strate_incoherente` | Strate L déclarée incohérente avec le `local_path` physique. | N1 | L0 | C1 | P5 | `local_path` hors préfixe `D:\DO\WEB\TOOLS\L*`. |
| G9 | `implantation_absente` | Fonctionnalité/document déclaré sans implémentation associée. | N3 | L3 | C3 | P5 | Route/endpoint documenté absent du routeur ou du code source. |
| G10 | `preuve_fausse` | Hash SHA-256 déclaré ne correspond pas au fichier sur disque. | N2 | L1 | C2 | P2 | Recalcul SHA-256 du fichier ≠ hash déclaré dans `EVIDENCE.md`. |
| G11 | `clapet_ouvert_sans_ordre` | Clapet BDCP ouvert (`POST /clapet/open`) sans instruction écrite utilisateur. | N6 | L0 | C6 | P6 | Ouverture du clapet sans mots-clés reconnus (`ouvre le clapet`, `passe en FREE`). |
| G12 | `doublon_skill` | Skill en doublon (même `name` ou même `intent_hash`). | N2 | L4 | C2 | P8 | `validate-skill.ps1` anti-doublon rejette la promotion. |
| G13 | `api_contract_drift` | Dérive du contrat d'API entre deux versions (signature/endpoint modifié sans bump). | N3 | L3 | C3 | P5 | Signature d'un endpoint modifiée sans incrément de version (déjà nommé dans PARADIGME-9 §7). |
| G14 | `signature_publique_rompue` | Fonction, classe ou variable exportée supprimée ou renommée. | N3 | L3 | C3 | P5 | `git diff` des signatures publiques entre deux commits montre une suppression. |
| G15 | `suppression_massive` | Élagage > 20 lignes de code existant sans justification algorithmique. | N4 | L2 | C4 | P3 | `git diff --stat` lignes supprimées > 20 sans justification impérative. |
| G16 | `narratif_causal_absent` | Trou narratif entre une cause et son effet (aucun lien narratif). | N4 | L3 | C4 | P5 | Aucune étape narrative ne relie la cause à l'effet dans le récit causal. |
| G17 | `processus_orphelin` | Processus résident sans déclaration VEX (`vex.yaml`). | N3 | L2 | C3 | P4 | Aucun entry `vex.yaml` pour le PID du consumer/worker/bridge lancé. |
| G18 | `verrou_orphelin` | Fichier `.lock` sans processus détenteur vivant. | N2 | L1 | C2 | P4 | `.git/index.lock` présent, aucun processus `git` correspondant. |
| G19 | `port_zombie` | Port TCP lié par une instance fantôme (sémantique `SO_REUSEADDR` Windows). | N3 | L1 | C3 | P4 | Preflight `/health` répond avec un `build` étranger à l'instance courante. |
| G20 | `clone_illégitime` | Clone hors strate `L*` (`D:\DO\WEB\TOOLS\<NOM>` sans préfixe L). | N1 | L0 | C1 | P5 | `clone-causal-prevention` étape 5 détecte un clone illégitime hors strate. |
| G21 | `profil_temporaire` | Chromium lancé sur un profil temporaire/jetable (non Profil 2). | N5 | L0 | C5 | P6 | `--user-data-dir=C:\Temp\...` ou `--profile-directory` ≠ `Profile 2` sur CDP 9222. |
| G22 | `narrative_gap` | Trou narratif entre deux étapes causales (déjà nommé dans PARADIGME-9 §7). | N4 | L3 | C4 | P5 | Aucun lien narratif cause→effet entre deux événements consécutifs. |
| G23 | `hash_preuve_incoherent` | `hash_sha256_evidence` ne correspond pas au fichier sur disque. | N2 | L1 | C2 | P2 | Recalcul du hash du fichier ≠ `hash_sha256_evidence` du frontmatter. |
| G24 | `paradigme_non_declare` | Paradigme invoqué absent du registre P1–P9. | N1 | L0 | C1 | P5 | Id `Px` absent de `paradigmes-abstraction-levels.yaml`. |

## 4. Répartition par niveau d'abstraction

| Niveau | Gaps | Count |
|--------|------|-------|
| N0 | G1 | 1 |
| N1 | G2, G3, G8, G20, G24 | 5 |
| N2 | G4, G6, G10, G12, G18, G23 | 6 |
| N3 | G7, G9, G13, G14, G17, G19 | 6 |
| N4 | G15, G16, G22 | 3 |
| N5 | G21 | 1 |
| N6 | G5, G11 | 2 |
| N7 | — | 0 |
| **Total** | **G1→G24** | **24** |

## 5. Répartition par paradigme

| Paradigme | Gaps |
|-----------|------|
| P2 | G6, G10, G23 |
| P3 | G15 |
| P4 | G7, G17, G18, G19 |
| P5 | G1, G2, G3, G4, G5, G8, G9, G13, G14, G16, G20, G22, G24 |
| P6 | G11, G21 |
| P8 | G12 |

## 6. Preuve matérielle

Hash SHA-256 : 1BCB0C511976DEB24E612141AA30F3035470B9FD50304094F4DE13DCB2452BF8
Timestamp UTC : 2026-12-17T18:23:08Z

## 7. Références

- **Paradigme 9** : `D:\DO\WEB\TOOLS\L0-CANON\unified-design\paradigmes\PARADIGME-9-CACHE-COGNITIF-CAUSAL-ENV2.md`
- **Niveaux d'abstraction** : `D:\DO\WEB\TOOLS\L0-CANON\unified-design\designs\paradigmes-abstraction-levels.yaml`
- **RÈGLES-ENV2-GEOMETRIE** : `D:\DO\WEB\TOOLS\L0-CANON\unified-design\RULES-ENV2-GEOMETRIE.md`
- **SCV specification** : `D:\DO\WEB\TOOLS\L0-CANON\unified-design\designs\scv-specification.md`
- **IntentHash** : `0xTAXONOMIE_GAPS_G1_G24_20261217`
