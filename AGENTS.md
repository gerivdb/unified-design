# AGENTS.md — unified-design (L0-CANON)

## Rôle de la strate

unified-design est le dépôt des invariants architecturaux et des contrats d'interface de l'écosystème ENV2. Il définit les contraintes de design que tous les repos doivent respecter.

## Chemins critiques (à utiliser tels quels — pas de substitution)

| Élément | Chemin absolu | Rôle |
|---------|---------------|------|
| unified-design repo | `D:\DO\WEB\TOOLS\L0-CANON\unified-design` | Racine du repo unified-design |
| ADR | `D:\DO\WEB\TOOLS\L0-CANON\unified-design\ADR` | Décisions d'architecture |
| api | `D:\DO\WEB\TOOLS\L0-CANON\unified-design\api` | Contrats d'API |
| atoms | `D:\DO\WEB\TOOLS\L0-CANON\unified-design\atoms` | Atomes de design |
| bridges | `D:\DO\WEB\TOOLS\L0-CANON\unified-design\bridges` | Ponts de design |
| catalog | `D:\DO\WEB\TOOLS\L0-CANON\unified-design\catalog` | Catalogue des composants |
| config | `D:\DO\WEB\TOOLS\L0-CANON\unified-design\config` | Configuration |
| contracts | `D:\DO\WEB\TOOLS\L0-CANON\unified-design\contracts` | Contrats d'interface |
| conventions | `D:\DO\WEB\TOOLS\L0-CANON\unified-design\conventions` | Conventions de design |

## 🔍 Recherche rapide (Règle L20)

**Compétences disponibles :**

| Skill | Chemin | Statut ENV2 | Mécanisme |
|-------|--------|-------------|-----------|
| `windows-search-skill` | `D:\DO\WEB\TOOLS\L4-TOOLS\SKILLS\windows-search-skill\run.py` | actif (WSearch Running) | COM Windows Search / SystemIndex |
| `everything-search-skill` | `D:\DO\WEB\TOOLS\L4-TOOLS\SKILLS\everything-search-skill\run.py` | dégradé (Everything.exe en indexation) | Everything.exe MFT NTFS |
| `rules-unifieddesign-skill` | `D:\DO\WEB\TOOLS\L4-TOOLS\SKILLS\rules-unifieddesign-skill\run.py` | draft | Vérification cohérence RULES ↔ unified-design |

**Règle L20 :** Aucun script, citizen ou agent ne doit effectuer `Get-ChildItem -Recurse` sur `D:\DO\WEB\` sans avoir d'abord tenté les skills `windows-search-skill` ou `everything-search-skill`. L'index MFT NTFS (Everything) et l'index système (Windows Search) sont les seules sources autorisées pour la localisation rapide de fichiers sur ENV2.

**Exemple d'appel :**
```powershell
python D:\DO\WEB\TOOLS\L4-TOOLS\SKILLS\windows-search-skill\run.py --aqs "llux.exe"
```

## Contraintes ENV2

- Hardware : dual Xeon E5620, SSE4.2, pas d'AVX2, pas de GPU, 24 Go DDR3
- BDCP : pas de mode FREE, accès réseau uniquement via CDP (port 9222)

## Références

- `GOVERNANCE-HUB/AGENTS.md` : protocole de souveraineté ENV2 et gates ADR
- `VEX/AGENTS.md` : gestionnaire de daemons citoyens
- `known_repositories.yaml` : source de vérité des dépôts (local_path unified-design : `D:\DO\WEB\TOOLS\L0-CANON\unified-design`)
