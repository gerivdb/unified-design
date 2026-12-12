"""
ROOTX narrative_generator - Client fonctionnel pour le serveur TALEX MVP.

Contexte:
- ROOTX est un composant de l'ecosysteme gerivdb.
- narrative_generator interroge le serveur TALEX pour generer des narrations.

Integration:
- GOVERNANCE-HUB: SOT, ADR, PRD-MOC, hooks
- KG-L / VERSES: connaissances et ontologie
- TALEX: moteur narratif (http://localhost:8060)
- ROOTX: composant hote
"""

from __future__ import annotations

import json
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Any


@dataclass
class NarrativeGeneratorConfig:
    """Configuration du composant narrative_generator."""

    endpoint: str = "http://localhost:8060"
    timeout_seconds: int = 5


class NarrativeGenerator:
    """Client fonctionnel pour interroger le moteur narratif TALEX."""

    def __init__(self, config: NarrativeGeneratorConfig | None = None) -> None:
        self.config = config or NarrativeGeneratorConfig()

    def health(self) -> dict[str, Any]:
        """Verifie la disponibilite du service TALEX."""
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
                    "service": "rootx-narrative_generator",
                    "talex": body,
                }
        except Exception as exc:
            return {
                "status": "degraded",
                "service": "rootx-narrative_generator",
                "talex_error": str(exc),
            }

    def generate_narrative(self, data: dict[str, Any]) -> dict[str, Any]:
        """Genere une narration via TALEX.

        Retourne un dict avec les champs {narrative, metadata, confidence},
        ou un dict d'erreur degrade en cas d'echec.
        """
        try:
            req = urllib.request.Request(
                f"{self.config.endpoint}/generate",
                data=json.dumps(data).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            with urllib.request.urlopen(
                req, timeout=self.config.timeout_seconds
            ) as resp:
                body = json.loads(resp.read().decode("utf-8"))
                return {
                    "narrative": body.get("narrative", ""),
                    "metadata": body.get("metadata", {}),
                    "confidence": body.get("confidence", 0.0),
                }
        except urllib.error.HTTPError as exc:
            return {
                "narrative": "",
                "metadata": {},
                "confidence": 0.0,
                "errors": [f"HTTP {exc.code}: {exc.reason}"],
            }
        except Exception as exc:
            return {
                "narrative": "",
                "metadata": {},
                "confidence": 0.0,
                "errors": [str(exc)],
            }


def build_narrative_generator(
    config: NarrativeGeneratorConfig | None = None,
) -> NarrativeGenerator:
    """Factory pour creer une instance de NarrativeGenerator."""
    return NarrativeGenerator(config=config)
