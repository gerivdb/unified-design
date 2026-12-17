---
name: "driver-kilo-browser"
version: "1.0.0"
type: atom
stratum: "L0-CANON"
level_transition: "aucune->N0"
gate_id: "gate_N0_N1"
description: >
  Atome M3 du gate C gate_N0_N1 généré automatiquement pour combler la lacune
  détectée par l'ontologie C.
parameters:
  gate_c: "gate_N0_N1"
  stratum: "L0-CANON"
  niveau: "N0"
  moteur: "TIMX"
invariants:
  - preuve_fraiche_obligatoire: true
  - gate_c_valide_avant_transition: true
references:
  - CONCEPT-CHECK-GATE-CYCLE.md
---

# Atome M3 driver-kilo-browser

## Rôle

Atome M3 de niveau N0 (L0-CANON) pour le gate gate_N0_N1 (TIMX).

## Preuve fraîche

- Hash SHA-256 du fichier
- Timestamp UTC de création
- Référence registre AX
- Lien commit Git Atomic

---

*Généré par gate_c_gap_filler.py le 2026-12-05T22:29:26Z*
