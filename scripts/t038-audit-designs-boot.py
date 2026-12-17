#!/usr/bin/env python3
"""
T038 — Audit des designs sans contrat de démarrage (entity-startup-contract.yaml).

Détecte les designs qui déclarent une entité avec cycle de vie (runners,
citizens, daemons, workers) mais n'ont pas de contrat de démarrage associé
(néant dans contracts/ ou healthcheck.boot_verified absent).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

DESIGNS_DIR = Path("D:/DO/WEB/TOOLS/L0-CANON/unified-design/designs")
CONTRACTS_DIR = Path("D:/DO/WEB/TOOLS/L0-CANON/unified-design/contracts")
REPORT_PATH = Path("D:/DO/WEB/TOOLS/L0-CANON/unified-design/reports/entity-startup-audit.json")

LIFECYCLE_KEYS = {
    "runners", "runner", "citizen", "daemon", "worker", "process", "pid",
    "health", "boot", "shutdown", "restart_policy", "auto_start",
    "actor_model", "capability_model", "functional_roles",
}


def load_yaml(path: Path) -> dict | None:
    try:
        import yaml
    except ImportError:
        print("ERREUR: PyYAML requis.", file=sys.stderr)
        sys.exit(2)
    try:
        with path.open("r", encoding="utf-8") as f:
            raw = f.read()
        docs = list(yaml.safe_load_all(raw))
        docs = [d for d in docs if isinstance(d, dict)]
        if not docs:
            return None
        return docs[0]
    except Exception as exc:
        print(f"WARN: impossible de parser {path}: {exc}", file=sys.stderr)
        return None


def to_text(data: object) -> str:
    try:
        return json.dumps(data, ensure_ascii=False, default=str)
    except Exception:
        return str(data)


def has_lifecycle_declaration(data: dict) -> bool:
    txt = to_text(data).lower()
    if any(k in txt for k in LIFECYCLE_KEYS):
        return True
    return bool(data.get("runners") or data.get("citizen") or data.get("actor_model") or data.get("capability_model"))


def find_contract(design_path: Path) -> bool:
    stem = design_path.stem
    return (CONTRACTS_DIR / f"{stem}-contract.yaml").exists() or (
        CONTRACTS_DIR / "entity-startup-contract.yaml"
    ).exists()


def has_boot_verified(data: dict) -> bool:
    txt = to_text(data).lower()
    return "boot_verified" in txt


def main() -> int:
    if not DESIGNS_DIR.exists():
        print(f"ERREUR: répertoire designs introuvable: {DESIGNS_DIR}", file=sys.stderr)
        return 2

    files = sorted(set(list(DESIGNS_DIR.rglob("*.yaml")) + list(DESIGNS_DIR.rglob("*.yml"))))

    audited = 0
    missing_contract: list[str] = []
    missing_boot_verified: list[str] = []
    ok: list[str] = []

    for f in files:
        data = load_yaml(f)
        if data is None:
            continue
        audited += 1

        if not has_lifecycle_declaration(data):
            continue

        contract_ok = find_contract(f)
        boot_ok = has_boot_verified(data)

        if not contract_ok:
            missing_contract.append(str(f))
        if not boot_ok:
            missing_boot_verified.append(str(f))
        if contract_ok and boot_ok:
            ok.append(str(f))

    report = {
        "audited": audited,
        "missing_contract": missing_contract,
        "missing_boot_verified": missing_boot_verified,
        "ok": ok,
        "summary": {
            "total_designs": audited,
            "with_lifecycle_declaration": len(missing_contract) + len(missing_boot_verified) + len(ok),
            "missing_contract_count": len(missing_contract),
            "missing_boot_verified_count": len(missing_boot_verified),
            "compliant_count": len(ok),
        },
    }

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with REPORT_PATH.open("w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)

    print(f"T038 — Audité : {audited} designs")
    print(f"  Avec déclaration de cycle de vie : {report['summary']['with_lifecycle_declaration']}")
    print(f"  Sans contrat de démarrage : {len(missing_contract)}")
    print(f"  Sans boot_verified : {len(missing_boot_verified)}")
    print(f"  Conformes : {len(ok)}")
    print(f"Rapport : {REPORT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
