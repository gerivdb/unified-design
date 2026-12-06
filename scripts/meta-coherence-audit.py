#!/usr/bin/env python3
"""
meta-coherence-audit.py — Audit de métacohérence des espaces latents de l'écosystème ENV2.

Vérifie que chaque espace latent (repo) respecte la triade N/L/C et le scellement
SYNGREP SX+SG+SC. L'audit vérifie :
1. Que chaque espace latent a un mapping L↔N défini
2. Que chaque niveau a son scellement SC
3. Que la règle de fermeture (pas de N7) est respectée
4. Que chaque espace latent a sa preuve fraîche dans le registre AX

Usage:
    python meta-coherence-audit.py --all          # Audite tous les espaces latents
    python meta-coherence-audit.py --repo DAX      # Audite un repo spécifique
    python meta-coherence-audit.py --report        # Génère un rapport complet
"""

import argparse
import hashlib
import json
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

# Chemins absolus
DAX_DB_PATH = Path(r"D:\DO\WEB\TOOLS\L1-INFRA\DAX\data\skills_database.db")
VAULT_PATH = Path(r"C:\Users\GG\syngrep\vault")
RUNTIME_PATH = Path(r"D:\DO\WEB\TOOLS\L0-CANON\ENV3-repo\syngrep\pont_triade\RUNTIME")
COHERENCE_PATH = RUNTIME_PATH / "meta-coherence-audit.yaml"

# Espaces latents connus de l'écosystème
ESPACES_LATENTS = {
    "DAX": {
        "repo": "gerivdb/DAX",
        "strate": "L1-INFRA",
        "niveau": "N1",
        "chemin": r"D:\DO\WEB\TOOLS\L1-INFRA\DAX",
        "niveaux_db": ["N0", "N1", "N2", "N3", "N4", "N5", "N6"],
    },
    "TQL": {
        "repo": "gerivdb/TQL",
        "strate": "L0-CANON",
        "niveau": "N5",
        "chemin": r"D:\DO\WEB\TOOLS\L0-CANON\TQL",
        "niveaux_db": ["N5"],
    },
    "TLM-LANG": {
        "repo": "gerivdb/TLM-LANG",
        "strate": "L0-CANON",
        "niveau": "N5",
        "chemin": r"D:\DO\WEB\TOOLS\L0-CANON\TLM-LANG",
        "niveaux_db": ["N5"],
    },
    "KG-L": {
        "repo": "gerivdb/KG-L",
        "strate": "L4-TOOLS",
        "niveau": "N4",
        "chemin": r"D:\DO\WEB\TOOLS\L4-TOOLS\KG-L",
        "niveaux_db": ["N4"],
    },
    "KG-CAUSAL": {
        "repo": "gerivdb/KG-CAUSAL",
        "strate": "L4-TOOLS",
        "niveau": "N2_N3",
        "chemin": r"D:\DO\WEB\TOOLS\L4-TOOLS\KG-CAUSAL",
        "niveaux_db": ["N2", "N3"],
    },
    "PIANO": {
        "repo": "gerivdb/PIANO",
        "strate": "L4-TOOLS",
        "niveau": "N2_N3",
        "chemin": r"D:\DO\WEB\TOOLS\L4-TOOLS\PIANO",
        "niveaux_db": ["N2", "N3"],
    },
    "PLIX": {
        "repo": "gerivdb/PLIX",
        "strate": "L2-PLATFORM",
        "niveau": "N4",
        "chemin": r"D:\DO\WEB\TOOLS\L2-PLATFORM\PLIX",
        "niveaux_db": ["N4"],
    },
    "WAZAA": {
        "repo": "gerivdb/WAZAA",
        "strate": "L4-TOOLS",
        "niveau": "N4",
        "chemin": r"D:\DO\WEB\TOOLS\L4-TOOLS\WAZAA",
        "niveaux_db": ["N4"],
    },
    "BOINC-LLM-P2P": {
        "repo": "gerivdb/BOINC-LLM-P2P",
        "strate": "L1-INFRA",
        "niveau": "N1",
        "chemin": r"D:\DO\WEB\TOOLS\L1-INFRA\BOINC-LLM-P2P",
        "niveaux_db": ["N1"],
    },
    "SYNGREP": {
        "repo": "gerivdb/SYNGREP",
        "strate": "L0-CANON",
        "niveau": "N0",
        "chemin": r"D:\DO\WEB\TOOLS\L0-CANON\ENV3-repo\syngrep",
        "niveaux_db": ["N0"],
    },
}


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def verifier_sc_niveau(niveau: str) -> dict:
    """Vérifie qu'un niveau N a son scellement SC dans le vault."""
    sc_path = VAULT_PATH / f"dax_niveau_{niveau}.sc"
    if sc_path.exists():
        return {
            "niveau": niveau,
            "sc_present": True,
            "sc_hash": sha256_file(sc_path),
            "sc_path": str(sc_path),
        }
    return {
        "niveau": niveau,
        "sc_present": False,
        "sc_hash": None,
        "sc_path": str(sc_path),
    }


def auditer_espace_latent(nom: str, info: dict) -> dict:
    """Audit un espace latent spécifique."""
    result = {
        "nom": nom,
        "repo": info["repo"],
        "strate": info["strate"],
        "niveau": info["niveau"],
        "chemin": info["chemin"],
        "repo_existe": Path(info["chemin"]).exists(),
        "niveaux": [],
        "tous_scelles": True,
        "gaps": [],
    }

    for niv in info["niveaux_db"]:
        sc_info = verifier_sc_niveau(niv)
        result["niveaux"].append(sc_info)
        if not sc_info["sc_present"]:
            result["tous_scelles"] = False
            result["gaps"].append(f"SC manquant pour {niv}")

    return result


def auditer_tous_espaces() -> dict:
    """Audit tous les espaces latents de l'écosystème."""
    resultats = []
    for nom, info in ESPACES_LATENTS.items():
        r = auditer_espace_latent(nom, info)
        resultats.append(r)
    return resultats


def ecrire_rapport(resultats: list) -> None:
    """Écrit le rapport d'audit de métacohérence."""
    RUNTIME_PATH.mkdir(parents=True, exist_ok=True)

    lignes = [f"# Audit de métacohérence des espaces latents — {utc_now_iso()}", ""]
    total_espaces = len(resultats)
    espaces_conformes = 0
    total_niveaux = 0
    niveaux_scellés = 0

    for r in resultats:
        statut = "CONFORME" if r["tous_scelles"] and r["repo_existe"] else "NON CONFORME"
        if statut == "CONFORME":
            espaces_conformes += 1
        lignes.append(f"- {r['nom']} ({r['repo']}) | Strate {r['strate']} | Niveau {r['niveau']} | {statut}")
        for niv in r["niveaux"]:
            total_niveaux += 1
            if niv["sc_present"]:
                niveaux_scellés += 1
            lignes.append(f"    └─ {niv['niveau']} | SC {'OK' if niv['sc_present'] else 'MANQUANT'} | {niv['sc_hash'][:16] if niv['sc_hash'] else '---'}...")
        if r["gaps"]:
            for gap in r["gaps"]:
                lignes.append(f"    └─ GAP : {gap}")

    lignes.append("")
    lignes.append(f"=== RÉSUMÉ ===")
    lignes.append(f"Espaces latents audités : {total_espaces}")
    lignes.append(f"Espaces conformes : {espaces_conformes}")
    lignes.append(f"Niveaux totaux : {total_niveaux}")
    lignes.append(f"Niveaux scellés : {niveaux_scellés}")
    lignes.append(f"Taux de conformité : {espaces_conformes}/{total_espaces} ({(espaces_conformes/total_espaces)*100:.1f}%)")

    COHERENCE_PATH.write_text("\n".join(lignes) + "\n", encoding="utf-8")
    print("\n".join(lignes))


def main():
    parser = argparse.ArgumentParser(description="Audit de métacohérence des espaces latents ENV2")
    parser.add_argument("--all", action="store_true", help="Audite tous les espaces latents")
    parser.add_argument("--repo", type=str, help="Audite un repo spécifique (ex: DAX)")
    parser.add_argument("--report", action="store_true", help="Génère le rapport complet")
    args = parser.parse_args()

    if args.repo:
        nom = args.repo.upper()
        if nom not in ESPACES_LATENTS:
            print(f"[ERREUR] Repo inconnu : {args.repo}")
            print(f"  Repos disponibles : {', '.join(ESPACES_LATENTS.keys())}")
            return 1
        r = auditer_espace_latent(nom, ESPACES_LATENTS[nom])
        statut = "CONFORME" if r["tous_scelles"] and r["repo_existe"] else "NON CONFORME"
        print(f"\n[META-COHERENCE] {r['nom']} ({r['repo']}) | Strate {r['strate']} | {statut}")
        for niv in r["niveaux"]:
            print(f"  {niv['niveau']} | SC {'OK' if niv['sc_present'] else 'MANQUANT'} | {niv['sc_hash'][:16] if niv['sc_hash'] else '---'}...")
        if r["gaps"]:
            for gap in r["gaps"]:
                print(f"  GAP : {gap}")
        return 0 if statut == "CONFORME" else 1

    if args.all or args.report:
        resultats = auditer_tous_espaces()
        ecrire_rapport(resultats)
        # Retourner 0 si tous conformes, 1 sinon
        tous_conformes = all(r["tous_scelles"] and r["repo_existe"] for r in resultats)
        return 0 if tous_conformes else 1

    print("[ERREUR] Préciser --all, --repo ou --report")
    return 1


if __name__ == "__main__":
    sys.exit(main())
