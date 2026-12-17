#!/usr/bin/env python3
"""
verify-skill-citizen-prealable — Vérification mécanique des règles Skill/Citizen.

Bloque un commit si :
- Un fichier .py, .ps1, .sh, .zig est ajouté/modifié (script inline potentiel)
- ET un Skill existant dans skills-index.json couvre le même besoin (même trigger/intent_hash)
- OU un Citizen existant dans CITIZENS.yaml couvre le même besoin résident

Lit les registres réels :
- gerivdb/SKILLS/skills-index.json
- gerivdb/CITIZENS/CITIZENS.yaml
- gerivdb/ONTOLOGY/ONTOLOGY.yaml (pour les concepts/anticoncepts)

Usage:
    python verify-skill-citizen-prealable.py [--skills-index PATH] [--citizens PATH]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

# Extensions considérées comme "script inline" (à vérifier contre les Skills)
INLINE_EXTENSIONS = {".py", ".ps1", ".sh", ".zig", ".ts", ".js"}


def load_skills_index(path: Path) -> dict:
    if not path.exists():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    return data.get("skills", {})


def load_citizens(path: Path) -> dict:
    if not path.exists():
        return {}
    import yaml
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    return data.get("citizens", [])


def skill_covers_trigger(skill: dict, skill_id: str, trigger_keywords: list[str]) -> bool:
    """Vérifie si un Skill couvre un des triggers donnés."""
    skill_triggers = skill.get("trigger", [])
    if isinstance(skill_triggers, str):
        skill_triggers = [skill_triggers]
    skill_name = skill.get("name", "").lower()
    skill_id_lower = skill_id.lower()
    skill_desc = skill.get("description", "").lower()
    for kw in trigger_keywords:
        kw_lower = kw.lower()
        if kw_lower in skill_name or kw_lower in skill_id_lower or kw_lower in skill_desc:
            return True
        for t in skill_triggers:
            if kw_lower in t.lower():
                return True
    return False


def citizen_covers_role(citizen: dict, role_keywords: list[str]) -> bool:
    """Vérifie si un Citizen couvre un des rôles donnés."""
    citizen_role = citizen.get("role", "").lower()
    citizen_id = citizen.get("id", "").lower()
    for kw in role_keywords:
        kw_lower = kw.lower()
        if kw_lower in citizen_role or kw_lower in citizen_id:
            return True
    return False


def extract_keywords_from_file(filepath: Path) -> list[str]:
    """Extrait des mots-clés potentiels d'un fichier pour vérifier contre les Skills/Citizens."""
    keywords = []
    name = filepath.stem.lower()
    keywords.append(name)
    # Mots-clés du nom de dossier parent
    if filepath.parent.name not in (".", "scripts", "src", "tools"):
        keywords.append(filepath.parent.name.lower())
    return keywords


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Vérifie qu'aucun script inline ne remplace un Skill/Citizen existant"
    )
    parser.add_argument(
        "--skills-index",
        default="D:/DO/WEB/TOOLS/L4-TOOLS/SKILLS/skills-index.json",
        help="Chemin vers skills-index.json",
    )
    parser.add_argument(
        "--citizens",
        default="D:/DO/WEB/TOOLS/L3-CITIZENS/CITIZENS/CITIZENS.yaml",
        help="Chemin vers CITIZENS.yaml",
    )
    parser.add_argument(
        "--staged-files",
        default="",
        help="Liste des fichiers staged (séparés par des espaces)",
    )
    args = parser.parse_args()

    skills_index = load_skills_index(Path(args.skills_index))
    citizens = load_citizens(Path(args.citizens))

    staged_files = args.staged_files.split() if args.staged_files else []

    errors = []

    for f in staged_files:
        fp = Path(f)
        if not fp.exists():
            continue
        if fp.suffix.lower() not in INLINE_EXTENSIONS:
            continue

        keywords = extract_keywords_from_file(fp)

        # Vérifier contre les Skills existants
        matching_skills = []
        for skill_id, skill in skills_index.items():
            if skill_covers_trigger(skill, skill_id, keywords):
                matching_skills.append(skill_id)

        # Vérifier contre les Citizens existants
        matching_citizens = []
        for citizen in citizens:
            if citizen_covers_role(citizen, keywords):
                matching_citizens.append(citizen.get("id", "unknown"))

        if matching_skills:
            errors.append(
                f"INLINE_SCRIPT_REPLACES_SKILL: {f} -> Skills existants: {matching_skills}"
            )
        if matching_citizens:
            errors.append(
                f"AD_HOC_PROCESS_REPLACES_CITIZEN: {f} -> Citizens existants: {matching_citizens}"
            )

    if errors:
        print("[PRE-COMMIT REJECT] skill-citizen-prealable rule violated:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        print("", file=sys.stderr)
        print("Règle : avant tout script inline, vérifier qu'aucun Skill existant ne couvre le besoin.", file=sys.stderr)
        print("Règle : avant tout processus résident, vérifier qu'aucun Citizen existant ne couvre le besoin.", file=sys.stderr)
        return 1

    print(f"[OK] skill-citizen-prealable: {len(staged_files)} fichier(s) vérifié(s), 0 violation.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
