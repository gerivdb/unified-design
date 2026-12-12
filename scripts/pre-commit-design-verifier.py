#!/usr/bin/env python3
"""
pre-commit-design-verifier.py — Hook de pré-commit pour la vérification des designs d'entité.

Vérifie qu'un design/modification respecte l'invariant boot_verified et
que le contrat entity-startup-contract.yaml est cohérent avec le standard entity-startup-standard.json.

Usage (pre-commit) :
    python pre-commit-design-verifier.py --design <chemin_design> --contract <chemin_contract>
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


REQUIRED_FIELDS = [
    "entity.name",
    "entity.layer",
    "entity.repo",
    "entity.local_path",
    "triad.manager.declared",
    "triad.manager.path",
    "triad.manager.role",
    "triad.citizen.declared",
    "triad.citizen.vex_file",
    "triad.citizen.dax_table",
    "triad.citizen.auto_start",
    "triad.citizen.restart_policy",
    "triad.citizen.max_restarts",
    "triad.citizen.lock_file",
    "triad.citizen.log_file",
    "triad.design_engineering.declared",
    "triad.design_engineering.design_path",
    "triad.design_engineering.contract_path",
    "healthcheck.required",
    "healthcheck.type",
    "healthcheck.endpoint",
    "healthcheck.timeout_sec",
    "healthcheck.expected_status",
    "healthcheck.boot_verified",
    "activation.gate",
    "activation.condition",
    "activation.status_transition",
    "proof.dax_table",
    "proof.dax_db",
    "proof.required_fields",
    "proof.recording_mode",
]


def load_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def load_yaml(path: Path) -> dict:
    try:
        import yaml  # type: ignore
    except ImportError:
        print("ERREUR: PyYAML requis pour parser le contrat YAML.", file=sys.stderr)
        sys.exit(2)
    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def check_standard(standard: dict) -> list[str]:
    errors: list[str] = []
    missing = [f for f in REQUIRED_FIELDS if f not in standard.get("required_fields", [])]
    if missing:
        errors.append(f"Champs obligatoires manquants dans le standard: {missing}")
    if not standard.get("invariant"):
        errors.append("Invariant manquant dans entity-startup-standard.json")
    if standard.get("status") != "active":
        errors.append("Le standard doit avoir status=active")
    return errors


def check_contract(contract: dict, standard: dict) -> list[str]:
    errors: list[str] = []
    if contract.get("version") != standard.get("contract_version"):
        errors.append(f"Version contrat {contract.get('version')} != standard {standard.get('contract_version')}")
    if contract.get("ontological_term") != "Lifecycle.Start":
        errors.append("Le contrat doit déclarer ontological_term=Lifecycle.Start")
    if contract.get("healthcheck", {}).get("boot_verified") is not True:
        errors.append("healthcheck.boot_verified doit être true dans le contrat de démarrage")
    if not contract.get("activation", {}).get("condition"):
        errors.append("activation.condition manquant")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Vérifie la cohérence d'un design d'entité avec le standard boot_verified.")
    parser.add_argument("--standard", required=True, type=Path, help="Chemin vers entity-startup-standard.json")
    parser.add_argument("--contract", required=True, type=Path, help="Chemin vers entity-startup-contract.yaml")
    args = parser.parse_args()

    if not args.standard.exists():
        print(f"ERREUR: standard introuvable: {args.standard}", file=sys.stderr)
        return 2
    if not args.contract.exists():
        print(f"ERREUR: contrat introuvable: {args.contract}", file=sys.stderr)
        return 2

    standard = load_json(args.standard)
    contract = load_yaml(args.contract)

    errors: list[str] = []
    errors += check_standard(standard)
    errors += check_contract(contract, standard)

    if errors:
        print("PRE-COMMIT-DESIGN-VERIFIER: ÉCHEC", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    print("PRE-COMMIT-DESIGN-VERIFIER: OK — boot_verified invariant respecté.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
