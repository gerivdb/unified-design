#!/usr/bin/env python3
"""Validateur hiérarchie conversations 7 niveaux (proposed). Stdlib seul.
CLI : validateur_hierarchie.py {registre|bus|trajet} fichier.json
Exit 0 valide, exit 2 refus avec motif JSON sur stdout.
Aligné invariants blueprint BP-H7-01..10, contrat et schéma
schema-registre-hierarchie-7-niveaux.json (champs autorisés = propriétés
du schéma, additionalProperties false ; test d'alignement dans tests/)."""
import json, re, sys

NIVEAUX = {"L0","L1","L2","L3","L4","L5","L6"}
DECISIONS = {"AUTO_EXECUTER","PILOTE_BORNE","DOSSIER_GERI","GATE_GERI","GATE_GERI_VETO","COORDINATION","DORMANT","ARCHIVER","REVEILLER","CLOTURER"}
TYPES_SIGNAL = {"shard.etat","gate.veto","ticket.preuve","registre.snapshot","archive.reveil","decision.journal"}
ETATS_TICKET = {"capture","proposed","actif","gate","clos_prouve","archive","rejete"}
OPERATIONS = {"create","read","update","delete","signal"}
PREUVES = {"PROUVE","ATTESTE","DECRIT"}
CHAMPS_INTERDITS = {"commande","command","secret","token","password","mot_de_passe","credential","credentials","api_key","private_key","shell","exec"}
# Motifs secret dans toute valeur bus/trajet, avec ou sans « : » ou « = » :
# le mot seul suffit (contrat : motifs token/password/secret interdits).
MOTIFS = [re.compile(r"(?i)\b(token|password|passwd|secret|credentials?|api[_-]?key|private[_-]?key)\b"),
          re.compile(r"(?i)\bmot[_ ]de[_ ]passe\b")]
HASH_SHA256 = re.compile(r"^[0-9a-f]{64}$")

# Champs autorisés/requis, miroir du schéma JSON (additionalProperties false).
CHAMPS_POINTEUR = {"target","resolution","validation"}
CHAMPS_BUS = {"id","horodatage_utc","de","vers","type_signal","pointeur","hash",
              "dossier_gate_geri","dossier_veto","operation","gate_geri"}
REQUIS_BUS = ["id","horodatage_utc","de","vers","type_signal","pointeur","hash"]
CHAMPS_REGISTRE = {"genere_utc","source","schema","niveaux","anti_concepts","detecteurs",
                   "transitions","shards","doublons_attente_fusionnes","perimes_absents",
                   "inconnus_non_classes","hash_registre"}
CHAMPS_LIGNE = {"chat_id","nom","niveau","parent","strate_repo_correelee","etat_reel",
                "decision","score_44","veto","age_gate_depuis","prochaine_action",
                "critere_cloture","anti_concept","detecteur","pointeur","hash",
                "abonnements_signal","archived","entrees","perimetre","pinned",
                "rapport","runtime_status","score_note","sorties"}
REQUIS_LIGNE = ["chat_id","nom","niveau","parent","etat_reel","decision","score_44",
                "veto","critere_cloture","pointeur","hash"]
CHAMPS_TRAJET = {"etapes","dossier_gate_geri","dossier_veto"}
CHAMPS_ETAPE = {"ticket_id","niveau","etat","retour","anti_concept","detecteur",
                "operation","gate_geri","veto","preuve"}
REQUIS_ETAPE = ["ticket_id","niveau","etat","retour"]

class Refus(Exception):
    pass

def _scan_interdits(obj, chemin="$"):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if str(k).lower() in CHAMPS_INTERDITS:
                raise Refus(f"champ interdit sur le bus: {chemin}.{k} (commande/secret refusés)")
            _scan_interdits(v, f"{chemin}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            _scan_interdits(v, f"{chemin}[{i}]")
    elif isinstance(obj, str):
        for m in MOTIFS:
            if m.search(obj):
                raise Refus(f"motif secret interdit dans une valeur: {chemin} (token/password/secret refusés, avec ou sans signe égal)")

def _champs(obj, autorises, requis, ou):
    libres = sorted(set(obj) - autorises)
    if libres:
        raise Refus(f"champ libre refusé (additionalProperties false): {ou}.{libres[0]}")
    manquants = [c for c in requis if c not in obj]
    if manquants:
        raise Refus(f"champs requis manquants: {ou} {', '.join(manquants)}")

def _chaine(v, ou):
    if not isinstance(v, str) or not v.strip():
        raise Refus(f"chaîne non vide requise: {ou} {v!r}")
    return v

def _hash(v, ou):
    if not isinstance(v, str) or not HASH_SHA256.match(v):
        raise Refus(f"hash sha256 invalide: {ou} {v!r}, attendu 64 hexadécimaux minuscules")
    return v

def _niveau(v, ou):
    if v not in NIVEAUX:
        raise Refus(f"niveau inconnu: {v!r} ({ou}), attendu L0-L6")
    return v

def _pointeur(p, ou):
    if not isinstance(p, dict):
        raise Refus(f"pointeur incomplet: {ou} cible/résolution/validation requis")
    _champs(p, CHAMPS_POINTEUR, ["target","resolution","validation"], ou)
    for k in ("target","resolution","validation"):
        _chaine(p.get(k), f"{ou}.{k}")

def _dossier(data):
    # dossier_gate_geri est le champ du schéma/contrat ; dossier_veto accepté
    # comme alias explicite du même dossier d'arbitrage Geri.
    return str(data.get("dossier_gate_geri") or data.get("dossier_veto") or "").strip()

def _acces_l0(de, vers, dossier, ou):
    # L0 seulement en origine, ou accès avec dossier veto Geri explicite.
    # Tout contournement (L6→L5→L0, L1→L0, …) sans dossier est refusé.
    if vers == "L0" and de != "L0" and not dossier:
        raise Refus(f"accès L0 sans dossier gate Geri refusé: {de}→L0 ({ou}), L0 seulement origine ou avec dossier_veto explicite")

def _anti_concept(d, ou):
    if d.get("anti_concept") and not str(d.get("detecteur") or "").strip():
        raise Refus(f"anti-concept sans détecteur: {ou} anti_concept={d['anti_concept']!r} plafond 27 dossier Geri")

def _operation(d, ou):
    op = d.get("operation")
    if op is not None and op not in OPERATIONS:
        raise Refus(f"opération inconnue: {ou} {op!r}")
    if "gate_geri" in d and not isinstance(d["gate_geri"], bool):
        raise Refus(f"gate_geri booléen requis: {ou} {d['gate_geri']!r}")
    if op == "delete" and d.get("gate_geri") is not True:
        raise Refus(f"delete sans gate_geri: {ou}, delete = veto irréversible Geri, jamais CRUD ordinaire")

def _gate_enterre(niveau, veto, ou):
    if niveau == "L5" and veto:
        raise Refus(f"gate enterré L5: {ou} veto non nul {veto!r} archivé, remontée L1 requise")

def valider_registre(data):
    if isinstance(data, dict):
        _champs(data, CHAMPS_REGISTRE, ["shards"], "$")
        if "hash_registre" in data:
            _hash(data["hash_registre"], "$.hash_registre")
        shards = data.get("shards")
    else:
        shards = data
    if not isinstance(shards, list) or not shards:
        raise Refus("registre invalide: liste shards absente ou vide")
    for i, s in enumerate(shards):
        ou = f"shards[{i}]"
        if not isinstance(s, dict):
            raise Refus(f"ligne registre non objet: {ou}")
        _champs(s, CHAMPS_LIGNE, REQUIS_LIGNE, ou)
        for k in ("chat_id","nom","parent","etat_reel","critere_cloture"):
            _chaine(s.get(k), f"{ou}.{k}")
        _niveau(s.get("niveau"), ou)
        if s.get("decision") not in DECISIONS:
            raise Refus(f"décision inconnue: {ou} {s.get('decision')!r}")
        sc = s.get("score_44")
        if isinstance(sc, bool):
            raise Refus(f"score_44 booléen refusé: {ou} {sc!r}, bool n'est pas int")
        if sc is not None and not (isinstance(sc, int) and 0 <= sc <= 44):
            raise Refus(f"score_44 hors 0-44: {ou} {sc!r}")
        if s.get("veto") is not None and not isinstance(s["veto"], str):
            raise Refus(f"veto chaîne ou null requis: {ou} {s['veto']!r}")
        _pointeur(s.get("pointeur"), f"{ou}.pointeur")
        _hash(s.get("hash"), f"{ou}.hash")
        for k in ("archived","pinned"):
            if k in s and not isinstance(s[k], bool):
                raise Refus(f"{k} booléen requis: {ou} {s[k]!r}")
        if "abonnements_signal" in s and not (
                isinstance(s["abonnements_signal"], list)
                and all(isinstance(x, str) for x in s["abonnements_signal"])):
            raise Refus(f"abonnements_signal liste de chaînes requise: {ou}")
        _gate_enterre(s.get("niveau"), s.get("veto"), f"{ou} {s.get('nom','')}")
        _anti_concept(s, ou)
        _operation(s, ou)
    return {"valide": True, "type": "registre", "lignes": len(shards)}

def valider_bus(data):
    if not isinstance(data, dict):
        raise Refus("enveloppe bus non objet")
    _scan_interdits(data)
    _champs(data, CHAMPS_BUS, REQUIS_BUS, "$")
    _chaine(data.get("id"), "$.id"); _chaine(data.get("horodatage_utc"), "$.horodatage_utc")
    de = _niveau(data.get("de"), "bus.de"); vers = _niveau(data.get("vers"), "bus.vers")
    if data.get("type_signal") not in TYPES_SIGNAL:
        raise Refus(f"type_signal refusé: {data.get('type_signal')!r}, enum signal seul {sorted(TYPES_SIGNAL)}, jamais commande")
    _hash(data.get("hash"), "$.hash")
    _acces_l0(de, vers, _dossier(data), "bus")
    _operation(data, "bus")
    _gate_enterre(vers, data.get("veto"), "bus")
    _pointeur(data.get("pointeur"), "$.pointeur")
    return {"valide": True, "type": "bus", "de": de, "vers": vers}

def valider_trajet(data):
    if isinstance(data, dict):
        _scan_interdits(data)
        _champs(data, CHAMPS_TRAJET, ["etapes"], "$")
        etapes = data.get("etapes"); dossier = _dossier(data)
    else:
        etapes = data; dossier = ""
        _scan_interdits(data)
    if not isinstance(etapes, list) or not etapes:
        raise Refus("trajet invalide: etapes absentes ou vides")
    niveaux = []
    for i, e in enumerate(etapes):
        if isinstance(e, str):
            niveaux.append(_niveau(e, f"etapes[{i}]")); continue
        if not isinstance(e, dict):
            raise Refus(f"étape non objet: etapes[{i}]")
        n = _niveau(e.get("niveau"), f"etapes[{i}]"); niveaux.append(n)
        # Retour requis pour toute étape objet, absent comme vide (BP-H7-03).
        if not str(e.get("retour") or "").strip():
            raise Refus(f"transition sans retour: etapes[{i}] niveau {n}, retour déclaré requis")
        _champs(e, CHAMPS_ETAPE, REQUIS_ETAPE, f"etapes[{i}]")
        _chaine(e.get("ticket_id"), f"etapes[{i}].ticket_id")
        if e.get("etat") not in ETATS_TICKET:
            raise Refus(f"état ticket inconnu: etapes[{i}] {e.get('etat')!r}")
        if e.get("preuve") is not None and e["preuve"] not in PREUVES:
            raise Refus(f"preuve inconnue: etapes[{i}] {e['preuve']!r}")
        _anti_concept(e, f"etapes[{i}]"); _operation(e, f"etapes[{i}]")
        _gate_enterre(n, e.get("veto"), f"etapes[{i}]")
    for a, b in zip(niveaux, niveaux[1:]):
        _acces_l0(a, b, dossier, "trajet")
    return {"valide": True, "type": "trajet", "etapes": niveaux}

VALIDATEURS = {"registre": valider_registre, "bus": valider_bus, "trajet": valider_trajet}

def main(argv):
    if len(argv) != 3 or argv[1] not in VALIDATEURS:
        print(json.dumps({"valide": False, "motif": "usage: validateur_hierarchie.py {registre|bus|trajet} fichier.json"}, ensure_ascii=False))
        return 2
    try:
        with open(argv[2], encoding="utf-8") as f:
            data = json.load(f)
        print(json.dumps(VALIDATEURS[argv[1]](data), ensure_ascii=False))
        return 0
    except Refus as r:
        print(json.dumps({"valide": False, "motif": str(r)}, ensure_ascii=False)); return 2
    except Exception as e:
        print(json.dumps({"valide": False, "motif": f"entrée illisible: {e}"}, ensure_ascii=False)); return 2

if __name__ == "__main__":
    sys.exit(main(sys.argv))
