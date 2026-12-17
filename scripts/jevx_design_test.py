#!/usr/bin/env python3
"""
jevx_design_test.py — Outil de test de métacohérence des designs via JEVX Engine.

Principe : un design est valide si et seulement si son arborescence M3TREE est
entièrement parcourable par JEVX. Aucun état ne doit être une impasse. Les
anticoncepts doivent être détectés. Les échecs doivent être désignés.

Usage:
    python jevx_design_test.py <chemin_design.yaml> [--strict]
    python jevx_design_test.py --all-unified-design [--strict]

Sortie:
    PASS / FAIL avec gradient de confiance (0-100%), liste des impasses,
    anticoncepts détectés, états sans issue, chemins non résolus.
"""

from __future__ import annotations

import argparse
import json
import sys
import yaml
from pathlib import Path
from typing import Any


UNIFIED_DESIGN_ROOT = Path(r"D:\DO\WEB\TOOLS\L0-CANON\unified-design")


def load_design(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    if text.startswith("---"):
        parts = text.split("---", 2)
        yaml_text = parts[1] if len(parts) >= 3 and parts[1].strip() else text
    else:
        yaml_text = text
    return yaml.safe_load(yaml_text) or {}


def compute_gradient(design: dict, issues: list[dict]) -> float:
    """
    Calcule un gradient de confiance 0-100%.
    Pénalités : impasse (-25), anticoncept non détecté (-20), état sans gate (-15),
                cross_reference manquante (-10), invariant absent (-10).
    """
    score = 100.0
    for issue in issues:
        sev = issue.get("severity", "medium")
        if sev == "critical":
            score -= 25
        elif sev == "high":
            score -= 20
        elif sev == "medium":
            score -= 15
        elif sev == "low":
            score -= 10
    return max(0.0, round(score, 1))


def test_design(path: Path, strict: bool = False) -> dict:
    design_path = path.resolve()
    if not design_path.exists():
        return {
            "design": str(design_path),
            "result": "FAIL",
            "reason": "file not found",
            "gradient": 0.0,
            "issues": [{"severity": "critical", "description": f"Fichier introuvable: {design_path}"}],
        }

    design = load_design(design_path)
    name = design.get("name", design_path.stem)
    status = design.get("status", "unknown")
    intent_hash = design.get("intent_hash", "")
    layer = design.get("layer", "unknown")

    issues: list[dict] = []

    # --- 1. Vérifier que les états existent et sont cohérents ---
    states = design.get("states", [])
    if not states:
        issues.append({
            "severity": "critical",
            "description": "Aucun état défini dans le design (impasse totale)",
            "loc": "states",
        })

    state_names = {s.get("name") for s in states if isinstance(s, dict)}
    terminal_states = {"DONE", "BLOCKED", "FAIL", "IDLE"}

    for s in states:
        if not isinstance(s, dict):
            issues.append({
                "severity": "high",
                "description": f"État mal formé (non-dict): {s}",
                "loc": "states",
            })
            continue

        sname = s.get("name", "INCONNU")
        gate = s.get("gate_to_next")

        # État sans gate et non terminal = impasse
        if not gate and sname not in terminal_states:
            issues.append({
                "severity": "critical",
                "description": f"État '{sname}' sans gate_to_next → impasse M3TREE",
                "loc": f"states.{sname}",
            })

        # gate_to_next pointe vers un état inexistant
        if gate and gate not in state_names and gate not in terminal_states:
            # Gérer les séparateurs " | " (chemins alternatifs) et " → "
            alternatives = [a.strip() for a in gate.replace("→", "|").split("|")]
            unresolved = [a for a in alternatives if a not in state_names and a not in terminal_states]
            if unresolved:
                issues.append({
                    "severity": "high",
                    "description": f"État '{sname}' pointe vers '{gate}' dont certains états n'existent pas: {unresolved}",
                    "loc": f"states.{sname}.gate_to_next",
                })

        # Pas de question de décision = pas de chemin parcouruble
        if not s.get("question"):
            issues.append({
                "severity": "medium",
                "description": f"État '{sname}' sans question de décision",
                "loc": f"states.{sname}.question",
            })

    # --- 2. Vérifier les anticoncepts ---
    anticoncepts = design.get("anticoncepts", [])
    if not anticoncepts:
        issues.append({
            "severity": "high",
            "description": "Aucun anticoncept défini → pas de détection des impensés/conflits",
            "loc": "anticoncepts",
        })

    # --- 3. Vérifier les invariants ---
    invariant = design.get("invariant", "")
    if not invariant:
        issues.append({
            "severity": "medium",
            "description": "Aucun invariant défini → pas de garantie de traversabilité",
            "loc": "invariant",
        })

    # --- 4. Vérifier les cross_references ---
    xrefs = design.get("cross_references", [])
    if not xrefs:
        issues.append({
            "severity": "low",
            "description": "Aucune cross_reference → design orphelin, non lié au méta-design",
            "loc": "cross_references",
        })

    # --- 5. Déterminer le résultat ---
    critical = any(i.get("severity") == "critical" for i in issues)
    high = any(i.get("severity") == "high" for i in issues)

    if critical:
        result = "FAIL"
    elif high and strict:
        result = "FAIL"
    elif high:
        result = "WARN"
    else:
        result = "PASS"

    gradient = compute_gradient(design, issues)

    return {
        "design": name,
        "path": str(design_path.relative_to(UNIFIED_DESIGN_ROOT))
            if design_path.is_relative_to(UNIFIED_DESIGN_ROOT)
            else str(design_path),
        "intent_hash": intent_hash,
        "layer": layer,
        "status": status,
        "result": result,
        "gradient": gradient,
        "nb_states": len(states),
        "nb_anticoncepts": len(anticoncepts),
        "issues": issues,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="JEVX Design Test — test de métacohérence des designs via l'arborescence M3TREE"
    )
    parser.add_argument("paths", nargs="*", help="Chemins vers les fichiers design.yaml à tester")
    parser.add_argument("--all-unified-design", action="store_true",
                        help="Tester tous les designs dans unified-design/designs/")
    parser.add_argument("--strict", action="store_true",
                        help="Mode strict : les avertissements de haut niveau échouent aussi")
    args = parser.parse_args()

    targets: list[Path] = []

    if args.all_unified_design:
        designs_dir = UNIFIED_DESIGN_ROOT / "designs"
        if designs_dir.exists():
            targets = sorted(designs_dir.rglob("design.yaml"))
    else:
        for p in args.paths:
            targets.append(Path(p))

    if not targets:
        print("Aucun design à tester.", file=sys.stderr)
        return 1

    results: list[dict] = []
    for t in targets:
        r = test_design(t, strict=args.strict)
        results.append(r)

    # Rapport
    print("=" * 72)
    print("JEVX DESIGN TEST — Rapport de métacohérence")
    print("=" * 72)
    print()

    nb_pass = 0
    nb_fail = 0
    nb_warn = 0

    for r in results:
        icon = "PASS" if r["result"] == "PASS" else ("WARN" if r["result"] == "WARN" else "FAIL")
        print(f"[{icon}] {r['design']}  (gradient={r['gradient']}%, intent={r['intent_hash']})")
        print(f"       couche={r['layer']}  états={r['nb_states']}  anticoncepts={r['nb_anticoncepts']}")
        if r["issues"]:
            for iss in r["issues"]:
                print(f"       • [{iss['severity'].upper()}] {iss['description']}  ({iss['loc']})")
        print()

        if r["result"] == "PASS":
            nb_pass += 1
        elif r["result"] == "FAIL":
            nb_fail += 1
        else:
            nb_warn += 1

    print("-" * 72)
    print(f"Total: {len(results)}  PASS={nb_pass}  WARN={nb_warn}  FAIL={nb_fail}")
    print("-" * 72)

    if nb_fail > 0:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
