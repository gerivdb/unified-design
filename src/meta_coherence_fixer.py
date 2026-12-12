"""
ROOTX meta_coherence_fixer - Client fonctionnel pour le serveur N243 MVP.

Contexte:
- ROOTX est un composant de l'ecosysteme gerivdb.
- meta_coherence_fixer interroge le serveur N243 pour valider la coherence metallogique.

Integration:
- GOVERNANCE-HUB: SOT, ADR, PRD-MOC, hooks
- KG-L / VERSES: connaissances et ontologie
- N243: metta-orchestreur de validation de coherence (http://localhost:8050)
- ROOTX: composant hote
"""

from __future__ import annotations

import json
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Any


@dataclass
class MetaCoherenceFixerConfig:
    """Configuration du composant meta_coherence_fixer."""

    endpoint: str = "http://localhost:8050"
    timeout_seconds: int = 5


class MetaCoherenceFixer:
    """Client fonctionnel pour interroger le metta-orchestreur N243."""

    def __init__(self, config: MetaCoherenceFixerConfig | None = None) -> None:
        self.config = config or MetaCoherenceFixerConfig()

    def health(self) -> dict[str, Any]:
        """Verifie la disponibilite du service N243."""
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
                    "service": "rootx-meta_coherence_fixer",
                    "n243": body,
                }
        except Exception as exc:
            return {
                "status": "degraded",
                "service": "rootx-meta_coherence_fixer",
                "n243_error": str(exc),
            }

    def fix_coherence(self, data: dict[str, Any]) -> dict[str, Any]:
        """Valide et corrige la coherence metallogique via N243.

        Retourne un dict avec les champs {coherent, fixes_applied, confidence},
        ou un dict d'erreur degrade en cas d'echec.
        """
        try:
            req = urllib.request.Request(
                f"{self.config.endpoint}/fix",
                data=json.dumps(data).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            with urllib.request.urlopen(
                req, timeout=self.config.timeout_seconds
            ) as resp:
                body = json.loads(resp.read().decode("utf-8"))
                return {
                    "coherent": body.get("coherent", False),
                    "fixes_applied": body.get("fixes_applied", 0),
                    "confidence": body.get("confidence", 0.0),
                }
        except urllib.error.HTTPError as exc:
            return {
                "coherent": False,
                "fixes_applied": 0,
                "confidence": 0.0,
                "errors": [f"HTTP {exc.code}: {exc.reason}"],
            }
        except Exception as exc:
            return {
                "coherent": False,
                "fixes_applied": 0,
                "confidence": 0.0,
                "errors": [str(exc)],
            }


def build_meta_coherence_fixer(
    config: MetaCoherenceFixerConfig | None = None,
) -> MetaCoherenceFixer:
    """Factory pour creer une instance de MetaCoherenceFixer."""
    return MetaCoherenceFixer(config=config)
