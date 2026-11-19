"""
ROOTX curriculum_validator - Client fonctionnel pour le serveur CURX MVP.

Contexte:
- ROOTX est un composant de l'ecosysteme gerivdb.
- curriculum_validator interroge le serveur CURX pour valider les curriculums.

Integration:
- GOVERNANCE-HUB: SOT, ADR, PRD-MOC, hooks
- KG-L / VERSES: connaissances et ontologie
- CURX: moteur de validation curriculum (http://localhost:8040)
- ROOTX: composant hote
"""

from __future__ import annotations

import json
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Any


@dataclass
class CurriculumValidatorConfig:
    """Configuration du composant curriculum_validator."""

    endpoint: str = "http://localhost:8040"
    timeout_seconds: int = 5


class CurriculumValidator:
    """Client fonctionnel pour interroger le moteur CURX."""

    def __init__(self, config: CurriculumValidatorConfig | None = None) -> None:
        self.config = config or CurriculumValidatorConfig()

    def health(self) -> dict[str, Any]:
        """Verifie la disponibilite du service CURX."""
        try:
            req = urllib.request.Request(
                f"{self.config.endpoint}/health",
                method="GET",
            )
            with urllib.request.urlopen(
                req, timeout=self.config.timeout_seconds
            ) as resp:
                body = json.loads(resp.read().decode("utf-8"))
                return {
                    "status": "ok",
                    "service": "rootx-curriculum_validator",
                    "curx": body,
                }
        except Exception as exc:
            return {
                "status": "degraded",
                "service": "rootx-curriculum_validator",
                "curx_error": str(exc),
            }

    def validate_curriculum(self, data: dict[str, Any]) -> dict[str, Any]:
        """Valide un curriculum via CURX.

        Retourne un dict avec les champs retournes par CURX,
        ou un dict d'erreur degrade en cas d'echec.
        """
        try:
            req = urllib.request.Request(
                f"{self.config.endpoint}/validate",
                data=json.dumps(data).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            with urllib.request.urlopen(
                req, timeout=self.config.timeout_seconds
            ) as resp:
                body = json.loads(resp.read().decode("utf-8"))
                return {
                    "valid": body.get("valid", False),
                    "confidence": body.get("confidence", 0.0),
                    "feedback": body.get("feedback", []),
                }
        except urllib.error.HTTPError as exc:
            return {
                "valid": False,
                "confidence": 0.0,
                "errors": [f"HTTP {exc.code}: {exc.reason}"],
            }
        except Exception as exc:
            return {
                "valid": False,
                "confidence": 0.0,
                "errors": [str(exc)],
            }


def build_curriculum_validator(
    config: CurriculumValidatorConfig | None = None,
) -> CurriculumValidator:
    """Factory pour creer une instance de CurriculumValidator."""
    return CurriculumValidator(config=config)
