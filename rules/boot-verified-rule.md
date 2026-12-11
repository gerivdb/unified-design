---
type: GUI
version: "1.0.0"
status: active
intent_hash: 0xENTITY_STARTUP_BOOT_VERIFIED_RULE_20261207
---

# Règle KiloCode — boot_verified (invariant de démarrage d'entité)

## Objectif
Garantir qu'aucune entité de l'écosystème ENV2 ne passe à l'état `active` sans que son healthcheck n'ait été validé et que `boot_verified` ne soit passé à `true`.

## Déclencheur
Toute opération d'activation d'entité (démarrage de citizen, de worker, de daemon, de service) régie par `entity-startup-contract.yaml`.

## Règles obligatoires

### R-1 — Invariant boot_verified
`healthcheck.boot_verified` doit passer à `true` **uniquement** si :
1. Le healthcheck HTTP (`/health`) a retourné le statut attendu (défini par `healthcheck.expected_status`, par défaut 200).
2. La condition d'activation `manager_declared AND citizen_declared AND design_linked AND healthcheck_ok` est remplie.
3. La transition de statut `pending -> active` est enregistrée dans la table DAX `proofs`.

### R-2 — Aucun démarrage sans boot_verified
Il est interdit de lancer ou de considérer comme active une entité dont `boot_verified` est `false` ou absent. Toute tentative d'activation doit échouer immédiatement (exit code non zéro).

### R-3 — Preuve matérielle
Chaque transition `boot_verified: false -> true` doit produire une preuve dans DAX avec les champs requis : `targetId`, `sha256`, `timestamp_utc`, `skill`, `citizen`, `url_fragment`.

## Anti-patterns bloqués
- Activation d'entité sans appel au healthcheck.
- Passage de `boot_verified` à `true` sans statut HTTP 200.
- Considération d'une entité comme active sans preuve DAX.

## Référence ADR
- **ADR** : ADR-ENTITY-STARTUP-LIFECYCLE.md (à créer, T040)
- **IntentHash** : 0xENTITY_STARTUP_BOOT_VERIFIED_RULE_20261207
- **Dépôt** : L0-CANON/unified-design
- **Statut** : active
