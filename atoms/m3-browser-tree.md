---
type: ATOM
name: m3-browser-tree
version: "1.0.0"
status: active
intent_hash: 0xATOM_M3_BROWSER_TREE_20261121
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

# Atome M3 BROWSER TREE — Classe d'ingénierie de décision de navigateur

## Définition

M3 BROWSER TREE est une classe d'ingénierie topologique de décision pour le choix du navigateur. Elle détermine quel environnement de navigation utiliser selon le contexte de travail (tâche en arrière-plan invisible vs tâche avec supervision humaine visible).

Ce n'est pas un document lié à un projet spécifique : c'est une **classe d'ingénierie réutilisable** (type *driven-design*), applicable à tout agent qui doit choisir entre plusieurs modes de navigation.

## Caractéristiques techniques

### Topologie de décision

Le M3 BROWSER TREE structure l'arbre de décision pour choisir entre les modes de navigation disponibles :

```
ÉTAT DU SYSTÈME (besoin de visibilité ?)
│
├─ VISIBLE (l'utilisateur doit voir, intervenir, vérifier)
│  └─ M3 BRANCH : Chromium CDP (port 9222, profil 2, SideKeep-X, Google Keep ouvert)
│      ├── Avantages : visible, profil utilisateur, cookies, extensions, interventions humaines
│      └── Inconvénients : plus lent, consomme plus de ressources, nécessite écran
│
└─ INVISIBLE (tâche en arrière-plan, automatisée, sans supervision)
   └─ M3 BRANCH : Kilo Playwright headless
       ├── Avantages : rapide, léger, scriptable, pas d'affichage nécessaire
       └── Inconvénients : invisible pour l'utilisateur, pas de profil utilisateur, pas de cookies persistant, pas d'extensions
```

### Invariants topologiques

| État | Utilisation | Règle |
|------|-------------|-------|
| VISIBLE (Chromium CDP) | Intervention humaine, supervision, scraping avec authentification, side panel SideKeep-X | L'agent doit afficher ce qu'il fait, l'utilisateur peut intervenir à tout moment |
| INVISIBLE (Kilo Playwright) | Tâche en arrière-plan, scan rapide, test automatisé, génération de contenu | L'agent travaille en arrière-plan, l'utilisateur n'a pas besoin de voir |

### Principe de réversibilité

L'agent doit pouvoir passer d'un mode à l'autre sans perdre l'état. Si une tâche commence en mode invisible et nécessite une intervention humaine, elle doit basculer en mode visible. Si une tâche en mode visible peut être automatisée, elle doit basculer en mode invisible.

## Dépendances

- Aucun (classe d'ingénierie autonome, racine de l'arbre M3 pour le choix du navigateur)

## Références

- M3 BRANCH : `unified-design/atoms/m3-browser-branch.md` (primitive de ramification pour le choix du navigateur)
