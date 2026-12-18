---
type: H1_DEFINITIONS_CATEGORIELLES
version: "1.0.0"
intent_hash: 0xbe3e9cb1197984c2af4670837a824edb171fc8790a87b17bdd904bb17166b75b
date: "2026-12-18"
timestamp_utc: "2026-12-18T07:15:00Z"
repo: gerivdb/unified-design
stratum: L0-CANON
status: proposed
signature: Gerald Lubin
lien_ref: designs/REF-411-categorie-categories-topos-hott.md
lien_criteres: designs/CRITERES-VERDICT-H1-H2-REF-411.md
---

# H1 — Définitions catégorielles WAZAA (briques réelles, CLAWX/QUANTX introuvables)

Document pré-enregistré AVANT les tests de fonctorialité (Phase D). Toutes les citations
chemin:ligne se réfèrent à `gerivdb/WAZAA` → `D:\DO\WEB\TOOLS\L4-TOOLS\WAZAA`.

## Contexte : CLAWX et QUANTX introuvables

Tâche 3 (routes indépendantes) :
- Route 1 (SOT `known_repositories.yaml`, `sot/L0-CANON.yaml`) : QUANTX et CLAWX absents.
- Route 2 (disque, noms de fichiers ciblés CTULU + L0-CANON) : 2 plans CTULU mentionnent "quantx" (références nominales, pas de dépôt/structure opérationnelle).
- Route 3 (contenu CTULU ciblé) : aucune occurrence structurelle.

Conséquence : aucune structure CLAWX ni QUANTX n'existe comme brique localisable. Conformément au plan (tâche 18), H1 est réformulée sur les **briques réelles WAZAA** trouvées. Aucun nom (CLAWX, QUANTX) n'est conservé comme fait. L'écart est consigné.

## Tâche 13 — Catégorie source candidate : channels/topics WAZAA

### Objets

Les channels déclarés dans `channels/channels.index.yaml` (lignes 5 à 1599).
Chaque channel est un objet muni de :
- `topic` (str, ex: `L4-TOOLS/CTULU/functors/designs/*`, ligne 302)
- `event` (str, ex: `DESIGN_FUNCTOR_VALIDATED`, ligne 303)
- `emitter` (str ou absent, ex: `functor-anything`, ligne 304)
- `consumers` (liste de str, ex: `[KG-L, N243]`, lignes 313-315)
- `payload_fields` (liste de str, ex: `[functor_name, source_verse, target_verse, composition_ok, identity_ok]`, lignes 307-312)
- `status` (str, ex: `active`, ligne 305)

Exemple concret (lignes 302-317) :
```yaml
- topic: L4-TOOLS/CTULU/functors/designs/*
  event: DESIGN_FUNCTOR_VALIDATED
  emitter: functor-anything
  status: active
  since: '2026-08-28'
  payload_fields:
  - functor_name
  - source_verse
  - target_verse
  - composition_ok
  - identity_ok
  consumers:
  - KG-L
  - N243
```

### Morphismes

Les `WazaaMessage` définis dans `src/bus/message.py` (lignes 63 à 122).
Chaque message porte :
- `id` (uuid4, ligne 77)
- `topic` (str, ligne 78)
- `msg_type` (MessageType enum, ligne 79)
- `source` (str, repo émetteur, ligne 80)
- `target` (str, repo cible ou "*" broadcast, ligne 81)
- `payload` (dict arbitraire, ligne 82)
- `strate` (StrateLevel enum, ligne 83)
- `intent_hash` (str de traçabilité, ligne 84)
- `wal_trace` (str, ID d'entrée WAL, ligne 85)

Un morphisme est l'envoi d'un `WazaaMessage` d'un `source` vers un `target` sur un `topic`.

### Identité

Le morphisme identité sur un channel/object O est un message publié sur le topic de O et reçu par un handler abonné à ce même topic, dont le payload est inchangé (source=target, pas de transformation). Pas de morphisme identité explicite codé dans le bus (pas de `id` morphism dans le code), mais le pattern publish/subscribe sur un même topic constitue l'identité opérationnelle : publier et recevoir sans intermédiaire de transformation.

### Composition

La composition de deux morphismes f: A→B et g: B→C est réalisable si :
1. f publie sur un topic T1 abonné par B,
2. B publie sur un topic T2 abonné par C,
3. Le payload de f (transformé par B) devient le payload de g.

Le code `WazaaBusCore.subscribe(topic, handler)` (`src/bus/wazaabus.py`, lignes 91-100) et `WazaaBusCore.publish(topic, message)` (à lire, lignes ~101+) permettent ce chaînage. Le routeur `WazaaRouter` (`src/routing/wazaarouter.py`, lignes 39-73) valide le routage par strate (`STRATE_ROUTING_TABLE`, lignes 29-36) avant dispatch.

### Vérification catégorie source (tâche 16)

- Associativité : (h∘g)∘f = h∘(g∘f) — à démontrer sur échantillon de 3 messages chaînés (Phase D, tâche 21) ou réfuter par contre-exemple.
- Identité : F(id_X) = id_{F(X)} — à démontrer sur échantillon (Phase D, tâche 20) ou réfuter par contre-exemple.

Aucune preuve d'associativité ou d'identité n'est présente dans le code actuel ; ces propriétés sont structurelles du bus (pub/sub) mais non testées. Statut : `à_tester`.

## Tâche 14 — Catégorie cible candidate : consumers WAZAA

### Objets

Les consumers listés dans `channels/channels.index.yaml` (champ `consumers` de chaque channel) et dans `subscriptions.yaml` (mapping citizen → topics).
Exemples de consumers : KG-L, NEXUS, BRAIN, CTULU, N243, Q243, LLUX, RADX, TRIX, GOVERNANCE-HUB, ONTOLOGY, ARGUS, _swarm, ActiveTore, ECOS-CLI, Swarm-Lease.

### Morphismes

Les abonnements définis dans `subscriptions.yaml` (lignes 1 à 80). Chaque entrée `citizen: [topic1, topic2, ...]` est un morphisme du citizen (objet) vers les topics (objets de la catégorie source). Le morphisme représente la capacité d'un consumer à recevoir des événements sur un topic.

### Identité

L'abonnement d'un citizen à un topic qui lui renvoie un echo (pas de cas explicite dans le code). L'identité opérationnelle est le fait qu'un consumer abonné à un topic reçoit les messages publiés sur ce topic sans modification par le bus lui-même (le bus ne transforme pas le payload).

### Composition

La composition de deux abonnements citizen A→topic T1 et citizen B→topic T2 n'est pas définie nativement dans WAZAA (pas de chaînage citizen→citizen codé). Le chaînage passe par le bus (publisher → bus → consumer A → bus → consumer B).

### Vérification catégorie cible (tâche 16)

À démontrer ou réfuter sur échantillon (Phase D).

## Tâche 15 — Application objets et morphismes de WAZAA (foncteur candidat)

### Application sur les objets (F_objet)

WAZAA mappe un channel/source (objet de la catégorie source) vers ses consumers (objets de la catégorie cible) via le champ `consumers` de chaque channel dans `channels.index.yaml` et via `subscriptions.yaml`.
Exemple : channel `L4-TOOLS/CTULU/functors/designs/*` (source) → consumers `[KG-L, N243]` (cible).

### Application sur les morphismes (F_morphisme)

WAZAA mappe un `WazaaMessage` (morphisme source) vers sa delivery chez les consumers abonnés (morphisme cible) via :
1. `WazaaBusCore.publish(topic, message)` (src/bus/wazaabus.py)
2. `WazaaRouter.route(message)` (src/routing/wazaarouter.py, validation strate)
3. `channel_registry.warn_if_undeclared(topic)` (src/bus/channel_registry.py, validation topic déclaré)

### Pièce manquante

Il n'existe **pas** de code WAZAA qui :
- Définit explicitement un foncteur (classe `Functor`, méthode `fmap`, etc.)
- Vérifie F(id) = id ou F(g∘f) = F(g)∘F(f) de façon formelle
- Expose CLAWX ou QUANTX comme catégorie

La fonction de transport existe (publish/subscribe via bus), mais sa propriété de foncteur n'est ni codée ni testée. Statut : `application_définie_mais_foncteur_non_prouvé`.

### Réfutation possible (tâche 10)

Un contre-exemple d'identité : un message publié sur un topic qui n'est pas reçu par aucun consumer (perte totale). Un contre-exemple de composition : un message A→B→C où le payload intermédiaire est altéré ou perdu entre B et C. Ces contre-exemples sont détectables par les tests Phase D (tâches 20-23).

## Tâche 16 — Vérification que source et cible sont des catégories

### Associativité

Non démontrée dans le code. Le bus pub/sub est associatif par construction (asyncio.Queue, ordre de mise en file d'attente préservé), mais aucune preuve formelle ni test n'existe. À tester sur échantillon de 3 messages chaînés (Phase D, tâche 21).

### Identité

Non démontrée dans le code. Pas de morphisme identité explicite. À tester sur échantillon (Phase D, tâche 20).

### Verdict partiel (pré-test)

- Catégorie source : structure d'objets (channels) et de morphismes (WazaaMessage) présente, mais propriétés catégorielles non vérifiées.
- Catégorie cible : structure d'objets (consumers) et de morphismes (abonnements) présente, propriétés catégorielles non vérifiées.
- Foncteur WAZAA : application objets et morphismes définie, propriété de foncteur non vérifiée.

Statut global H1 (pré-test) : `indéterminée` (attente des tests Phase D).

## Tâche 17 — Invariants transportés revendiqués (à tester)

| Invariant | Définition | Test (Phase D) |
|-----------|------------|----------------|
| Identité du message | id du WazaaMessage préservé de la publication à la réception | Tâche 20 |
| Préservation du topic | topic inchangé lors du transport | Tâche 20 |
| Préservation du payload | payload dict identique à la source et à la cible | Tâche 21 |
| Préservation de l'intent_hash | intent_hash copié sans altération | Tâche 21 |
| Préservation du wal_trace | wal_trace copié sans altération | Tâche 21 |
| Ordre des messages | ordre de publication préservé à la réception | Tâche 24 (test limites) |
| Détection invalide | message invalide détecté comme perte | Tâche 23 |

## Tâche 18 — Réformulation H1 (CLAWX/QUANTX introuvables)

H1 est réformulée sur les briques réelles WAZAA :
- Catégorie source : channels/topics WAZAA (`channels/index.yaml`)
- Catégorie cible : consumers WAZAA (`subscriptions.yaml`)
- Foncteur candidat : bus WAZAA (publish/subscribe via `src/bus/wazaabus.py`, routage via `src/routing/wazaarouter.py`)

Aucun nom CLAWX ou QUANTX n'est conservé comme fait. L'écart "CLAWX et QUANTX introuvables" est consigné comme `needs_external_proof`.

---
Fin des définitions catégorielles H1. Statut : proposed. Aucun push/merge sans GO final de Geri.
