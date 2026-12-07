---
type: ADR
version: "1.0.0"
status: proposed
date: "2026-12-07"
intent_hash: 0xADR_ENTITY_STARTUP_LIFECYCLE_20261207
---

# ADR-ENTITY-STARTUP-LIFECYCLE: Contrat et invariant de démarrage d'entité (boot_verified)

## Contexte
L'écosystème ENV2 lance des entités (citizens, workers, daemons) sans garantie que leur healthcheck a été validé avant le passage à l'état `active`. Cela provoque des erreurs cycliques : des processus démarrent sur des ports non disponibles, des citoyens sont déclarés actifs sans verrou VEX, et aucune preuve matérielle n'est produite dans DAX.

## Décision
Adopter un contrat de démarrage d'entité unifié imposant l'invariant `boot_verified` :

1. `entity-startup-standard.json` définit les champs obligatoires et l'invariant `boot_verified`.
2. `entity-startup-contract.yaml` est le contrat d'interface `Lifecycle.Start` (healthcheck HTTP + condition d'activation + preuve DAX).
3. Règle `boot_verified` : aucune entité ne passe à `active` sans healthcheck OK (statut 200) et preuve DAX enregistrée.
4. Hook `pre-commit-design-verifier.py` valide la cohérence contrat/standard à chaque commit.
5. Template `entity-init-template.yaml` fournit le modèle d'initialisation pour toute nouvelle entité.

## Conséquences
- Positif : Garantie qu'aucune entité ne démarre sans healthcheck validé.
- Positif : Preuve matérielle traçable dans DAX pour chaque activation.
- Positif : Détection précoce des incohérences via le hook pre-commit.
- Négatif : Ajoute une étape de validation avant tout démarrage d'entité.

## Références
- `contracts/entity-startup-contract.yaml`
- `entity-startup-standard.json`
- `rules/boot-verified-rule.md`
- `scripts/pre-commit-design-verifier.py`
- `templates/entity-init-template.yaml`

## ADR associé
- ADR-042 (couplage NT Job Objects + KIX pour le cycle de vie des processus)

## Statut ADR
- Statut : proposed
- Mise à jour requise si : statut passe à deprecated ou superseded
