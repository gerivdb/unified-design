# Primitive M3 — sot_manifest_entry

## Identifiant
`m3-sot-manifest-entry`

## Version
1.0.0

## Date
2026-12-09

## Rôle
Brique primitive M3 représentant une entrée de sous-manifeste SOT (known_repositories.yaml). Sert d'atome de base pour la construction du graphe N243 et l'autopoïèse du registre de dépôts.

## Champs

| Champ | Type | Obligatoire | Description |
|-------|------|-------------|-------------|
| `name` | string | Oui | Nom du dépôt (ex: `gerivdb/GOVERNANCE-HUB`) |
| `full_name` | string | Oui | Nom complet du dépôt |
| `local_path` | string | Oui | Chemin absolu local du dépôt |
| `remote` | string | Oui | URL distante du dépôt |
| `strate` | string | Oui | Strate L0-CANON à L6-WORK |
| `layer` | string | Oui | Couche logique N+1 à N+4 |
| `status` | string | Oui | active / dormant / archived |
| `entity_type` | string | Oui | REPO / FORK / ARCHIVE / ENV_REG / SOT_REG |
| `source_file` | string | Oui | Fichier sous-manifeste source (ex: `sot/L4-TOOLS.yaml`) |

## Invariants M3

- Un `name` ne peut apparaître qu'une seule fois dans l'ensemble des sous-manifestes
- Un `local_path` ne peut apparaître qu'une seule fois
- Le `strate` doit correspondre à une strate L* valide
- Le `local_path` doit commencer par le préfixe de la strate déclarée (sauf exceptions documentées)

## Usage

Cette primitive est consommée par :
- `sot-manifest-aggregator` (production des atomes)
- `sot-integrity-validator` (validation des invariants)
- `sot-propagation-engine` (propagation des atomes vers les pairs)
- `m3-to-skill-deriver` (dérivation de skills L4 depuis la primitive)

## Serialisation (bead M3)

```json
{
  "m3_primitive": "m3-sot-manifest-entry",
  "name": "gerivdb/GOVERNANCE-HUB",
  "full_name": "gerivdb/GOVERNANCE-HUB",
  "local_path": "D:\\DO\\WEB\\TOOLS\\L0-CANON\\GOVERNANCE-HUB",
  "remote": "https://github.com/gerivdb/GOVERNANCE-HUB.git",
  "strate": "L0-CANON",
  "layer": "N+1",
  "status": "active",
  "entity_type": "REPO",
  "source_file": "sot/L0-CANON.yaml",
  "utc": "2026-12-09T00:00:00Z",
  "hash_sha256": "<hash du contenu>"
}
```

## Lien avec le graphe N243

Chaque `sot_manifest_entry` devient un nœud dans le graphe N243 avec des edges de dépendance (`depends_on`, `bridges`, `inherits`) vers d'autres entrées SOT.
