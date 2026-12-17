---
type: ATOM
name: m3-browser-branch
version: "1.0.0"
status: active
intent_hash: 0xATOM_M3_BROWSER_BRANCH_20261121
shard_id: "G"
turn_counter: "1"
timestamp: "2026-11-21T23:25:00Z"
wal_reference: "0x243"
stratum: "L0-CANON"
domain: "engineering-class"
invariants:
  friction: 0.0
  entropy: 0.0
---

# Atome M3 BROWSER BRANCH — Classe d'ingénierie de ramification pour le choix du navigateur

## Définition

M3 BROWSER BRANCH est une classe d'ingénierie de ramification et d'exécution contextuelle pour le choix du mode de navigation. Elle représente un flux d'exécution isolé et séquentiel associé à un mode de navigation spécifique (Kilo Playwright headless ou Chromium CDP profil 2).

Ce n'est pas un document lié à un projet spécifique : c'est une **classe d'ingénierie réutilisable** (type *driven-design*), applicable à tout agent qui doit choisir entre plusieurs modes de navigation.

## Caractéristiques techniques

### Branche M3 BROWSER — Kilo Playwright headless

| Caractéristique | Valeur |
|-----------------|--------|
| Visibilité | Invisible (headless) |
| Profil utilisateur | Non (pas de cookies, pas d'extensions) |
| CDP | Non (contrôle direct via Playwright) |
| Vitesse | Rapide |
| Consommation | Faible |
| Cas d'usage | Scan rapide, génération de contenu, test automatisé, tâche en arrière-plan |

### Branche M3 BROWSER — Chromium CDP profil 2

| Caractéristique | Valeur |
|-----------------|--------|
| Visibilité | Visible (fenêtre Chromium ouverte) |
| Profil utilisateur | Oui (profil 2, cookies, extensions) |
| CDP | Oui (port 9222) |
| Vitesse | Plus lente |
| Consommation | Plus élevée |
| Cas d'usage | Intervention humaine, supervision, scraping avec authentification, SideKeep-X, Google Keep |

## Cycle de vie d'une branche M3 BROWSER

| État | Description | Transition autorisée |
|------|-------------|---------------------|
| Créée | Branche instanciée, vide | → En cours |
| En cours | Exécution active, navigation en cours | → Testée / Abandonnée |
| Testée | Action validée, résultat obtenu | → Prête à merger |
| Prête à merger | Attend validation | → Mergée / Rejetée |
| Mergée | Résultat intégré dans le contexte global | → Archivée |
| Rejetée | Conflit ou erreur, abandon | → Corrigée / Supprimée |
| Archivée | Branche fermée, historique conservé | — (terminal) |

## Règles de changement de branche

1. **Détection du besoin de visibilité** : Si une tâche nécessite une interaction humaine (saisie de mot de passe, clic sur bouton de confirmation, lecture de CAPTCHA), basculer vers Chromium CDP profil 2.
2. **Détection de l'automatisation possible** : Si une tâche peut être exécutée sans intervention humaine, basculer vers Kilo Playwright headless.
3. **Préservation de l'état** : Lors du changement de branche, l'état actuel (cookies, session, onglets ouverts) doit être préservé ou transféré.

## Dépendances

- M3 BROWSER TREE : `unified-design/atoms/m3-browser-tree.md` (structure arborescente parent)

## Références

- M3 BROWSER TREE : `unified-design/atoms/m3-browser-tree.md` (primitive hiérarchique et arborescente)
- M3 TREE : `unified-design/atoms/m3-tree.md` (primitive topologique de décision globale)
- M3 BRANCH : `unified-design/atoms/m3-branch.md` (primitive de ramification globale)
