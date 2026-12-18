---
type: CRITERES_VERDICT
version: "1.0.0"
intent_hash: 0x21affc706c8aafcbbe5dfc167651bca35111d1015e7dabbe177697025e049c48
date: "2026-12-18"
timestamp_utc: "2026-12-18T06:45:00Z"
repo: gerivdb/unified-design
stratum: L0-CANON
status: proposed
signature: Gerald Lubin
lien_ref: designs/REF-411-categorie-categories-topos-hott.md
---

# Critères de verdict gelés — H1 (WAZAA foncteur) et H2 (QUANTX/ENV2 topos)

Document pré-enregistré AVANT tout test. Aucun critère ne peut être modifié
silencieusement après exécution ; tout amendement est daté et hashé (tâche 12).

## Échelle de verdict (commune H1 et H2)

| Valeur | Définition |
|--------|------------|
| confirmée | Tous les critères obligatoires satisfaits, preuve hashée à l'appui |
| partielle | Sous-ensemble des critères satisfaits, écarts nommés et chiffrés |
| réfutée | Au moins un critère bloquant échoué, contre-exemple joint |
| indéterminée | Preuves insuffisantes ou données introuvables, écart motivé |

Statuts interdits : "avérée", "faite", "établie", "confirmée par construction".
Seuls les quatre statuts ci-dessus sont autorisés.

## Tâche 7 — Critères de verdict H1 (WAZAA comme foncteur)

### Critères obligatoires (tous requis pour "confirmée")

H1-O1. Catégorie source définie : objets, morphismes, identité, composition, citations chemin:ligne.
H1-O2. Catégorie cible définie : objets, morphismes, identité, composition, citations chemin:ligne.
H1-O3. Application objets WAZAA définie (mapping source → cible).
H1-O4. Application morphismes WAZAA définie (mapping source → cible).
H1-O5. Préservation de l'identité vérifiée : F(id_X) = id_{F(X)} sur l'ensemble du jeu de test.
H1-O6. Préservation de la composition vérifiée : F(g∘f) = F(g)∘F(f) sur toutes les paires composables du jeu.
H1-O7. Test négatif : message invalide / invariant cassé détecté comme perte, non transporté en silence.
H1-O8. Seuil de perte de sémantique : taux de perte = 0 sur tous les invariants transportés (tâche 9).

### Critères de seuil chiffré (H1)

H1-S1. Taux de perte d'identité : 0 / N objets testés (N ≥ 5).
H1-S2. Taux de perte de composition : 0 / M paires composables testées (M ≥ 5).
H1-S3. Taux de perte d'invariants : 0 % sur chaque invariant listé (tâche 17).
H1-S4. Détection des messages invalides : 100 % des cas invalides détectés comme perte (N ≥ 3 cas).

### Verdict H1

- confirmée : H1-O1 à H1-O8 toutes satisfaites ET H1-S1 à H1-S4 aux seuils.
- partielle : sous-ensemble satisfait, écarts nommés par critère, seuils partiels.
- réfutée : contre-exemple d'identité (H1-O5 échoué sur un objet) OU de composition (H1-O6 échoué sur une paire) — un seul suffit.
- indéterminée : WAZAA/CLAWX/QUANTX introuvables ou données insuffisantes pour appliquer H1-O1 à H1-O4.

### Date et hash de gel H1

Gelé le 2026-12-18T06:45:00Z. Hash du présent bloc critères H1 :
à calculer après écriture définitive (tâche 12).

## Tâche 8 — Critères de verdict H2 (QUANTX/ENV2 comme topos)

### Critères obligatoires (tous requis pour "confirmée" en lecture formelle)

H2-O1. Catégorie de sites définie (objets, couvertures, topologie de Grothendieck).
H2-O2. Classificateur de sous-objets (objectif de vérité Ω) identifié et testé.
H2-O3. Exponentielles démontrées (fermété par exponentiation).
H2-O4. Logique interne intuitionniste documentée et testée.
H2-O5. Aucun énoncé au présent de l'indicatif sans preuve de structure.

### Critères de seuil chiffré (H2)

H2-S1. Classificateur de sous-objets : présent et fonctionnel sur N ≥ 3 sous-objets testés, OU absent avec écart nommé.
H2-S2. Exponentielles : présentes sur M ≥ 3 paires d'objets testées, OU absentes avec écart nommé.
H2-S3. Logique interne : règles de vérité explicites listées et cohérentes, OU écart nommé.

### Trois lectures H2 (verdict séparé pour chacune, tâche 35)

H2-L1. Lecture formelle : structure réelle satisfait les axiomes topos.
H2-L2. Lecture analogique : BDCP/gates/invariants REF comme analogie de topos (distincte de la structure).
H2-L3. Lecture programmatique : ce qu'il faudrait construire pour satisfaire les axiomes.

### Verdict H2 (par lecture)

- confirmée : lecture satisfait tous ses critères obligatoires.
- partielle : sous-ensemble satisfait, écarts nommés.
- réfutée : absence de classificateur de sous-objets OU d'exponentielles dans la structure réelle (un seul suffit pour réfuter la lecture formelle).
- indéterminée : QUANTX/ENV2 introuvables ou structure insuffisamment documentée.

### Date et hash de gel H2

Gelé le 2026-12-18T06:45:00Z. Hash du présent bloc critères H2 :
à calculer après écriture définitive (tâche 12).

## Tâche 9 — Définition de perte de sémantique (mesurable)

### Taxonomie des pertes

| Type de perte | Définition mesurable | Test |
|---------------|----------------------|------|
| Perte d'identité | F(id_X) ≠ id_{F(X)} pour un objet X | Comparaison chemin:ligne avant/après |
| Perte de composition | F(g∘f) ≠ F(g)∘F(f) pour une paire composable | Comparaison des morphismes résultants |
| Perte de champ | Champ présent dans la source absent dans la cible | Diff des schémas de données |
| Perte de type | Type de donnée altéré lors du transport | Comparaison des signatures de type |
| Perte d'ordre | Séquence d'événements réordonnée dans la cible | Comparaison des horodatages/ordinals |
| Perte de causalité | Lien cause→effet rompu dans le transport | Vérification des références causales |
| Perte de provenance | Métadonnées de source perdues ou altérées | Comparaison des champs de provenance |

### Mesure

Taux de perte = (nombre de pertes observées) / (nombre total de cas testés), par type de perte.
Seuil acceptable : 0 % pour tous les types (critère H1-O8).

## Tâche 10 — Ce qui réfuterait H1

Un contre-exemple d'identité suffit : un objet X tel que F(id_X) ≠ id_{F(X)}.
Un contre-exemple de composition suffit : une paire composable (f, g) telle que F(g∘f) ≠ F(g)∘F(f).
Un seul contre-exemple, cité chemin:ligne, réfute H1 (lecture fonctorielle).

## Tâche 11 — Ce qui réfuterait H2 (lecture formelle)

- Absence de classificateur de sous-objets dans la structure réelle QUANTX/ENV2.
OU
- Absence d'exponentielles dans la structure réelle QUANTX/ENV2.
Un seul de ces deux éléments absent réfute la lecture formelle H2.
L'analogie de gouvernance (BDCP, gates) ne peut pas tenir lieu de classificateur ou d'exponentielle.

## Tâche 12 — Gel des critères et amendements

Ce document est gelé à la date/heure du frontmatter. Tout changement ultérieur aux
critères (tâches 7 à 11) est consigné comme amendement daté avec hash, jamais
comme réécriture silencieuse. Le hash de ce document est recomputé après toute
modification et consigné ci-dessous.

Hash du document (après écriture définitive) : à calculer (tâche 12).
Amendements : aucun à ce jour.

---
Fin des critères gelés. Statut : proposed. Aucun push/merge sans GO final de Geri.
