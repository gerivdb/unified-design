#!/usr/bin/env python3
"""Renderer arbre badges cycle shards, stdlib, projection dérivée jamais SOT.
Entrée registre JSON shards[]. Sortie arbre texte indenté par niveau/parent
+ JSON projection. Exit 0 rendu, 2 refus motifs. Âge = maintenant moins
observation, stagnation >900s signalée. Snapshot hashé, jamais oracle.
"""
import argparse, hashlib, json, re, sys
from datetime import datetime, timezone
from pathlib import Path

NIVEAUX = {f"L{i}" for i in range(7)}
GATE_DECISIONS = {"GATE_GERI_VETO", "DOSSIER_GERI"}
ACTIF_ETATS = {"en_cours", "en_cours_observé", "actif", "running"}
STAGNATION_S = 900


def parse_ts(s):
    if not s:
        return None
    try:
        d = datetime.fromisoformat(str(s).replace("Z", "+00:00"))
        return d if d.tzinfo else None
    except ValueError:
        return None


def feux_attendus(x):
    niv, nom, dec = x.get("niveau"), x.get("nom", ""), x.get("decision")
    mission = re.sub(r"^[0-6]🔥*\s", "", nom)
    if niv == "L2" and re.search(r"\bfixe$", mission):
        return 2
    if niv == "L3" and re.match(r"^(Blueprints hiérarchie|Kilo [AB] ENV2)( |$)", mission):
        return 1
    if niv == "L4" and (dec in GATE_DECISIONS or x.get("veto")):
        return 1
    return 0


def valider(data, ref):
    erreurs, signaux = [], []
    if not parse_ts(data.get("genere_utc")):
        erreurs.append("genere_utc absent ou illisible, snapshot non daté refusé")
    elif parse_ts(data["genere_utc"]) > ref:
        erreurs.append("genere_utc futur, snapshot mensonger refusé")
    h = str(data.get("hash_registre") or "")
    if not re.fullmatch(r"[0-9a-f]{64}", h):
        erreurs.append("hash_registre absent ou non SHA-256, projection sans hash refusée")
    shards = data.get("shards")
    if not isinstance(shards, list):
        return ["shards absent ou non liste"], []
    ids = [x.get("chat_id") for x in shards]
    if len(ids) != len(set(ids)):
        erreurs.append("chat_id dupliqué")
    par_id = {x.get("chat_id"): x for x in shards}
    for x in shards:
        nom, niv = x.get("nom", "?"), x.get("niveau")
        if niv not in NIVEAUX:
            erreurs.append(f"{nom}: niveau inconnu {niv}"); continue
        m = re.match(r"^([0-6])(🔥*)\s", nom)
        if niv not in ("L0", "L1"):
            if not m:
                erreurs.append(f"{nom}: préfixe chiffre niveau absent")
            elif m.group(1) != niv[1]:
                erreurs.append(f"{nom}: chiffre préfixe {m.group(1)} != niveau {niv}")
        elif m and m.group(1) != niv[1]:
            erreurs.append(f"{nom}: chiffre préfixe {m.group(1)} != niveau {niv}")
        feux_nom = nom.count("🔥")
        if feux_nom != feux_attendus(x):
            erreurs.append(f"{nom}: badge feu {feux_nom} incohérent disposition attendu {feux_attendus(x)}")
        if x.get("importance_feux") is not None and x["importance_feux"] != feux_nom:
            erreurs.append(f"{nom}: importance_feux registre {x['importance_feux']} != feu nom {feux_nom}")
        fam = x.get("famille")
        if fam is not None and fam not in list("ABCDEFGH"):
            erreurs.append(f"{nom}: famille inconnue {fam}")
        reste = re.sub(r"^[0-6]🔥*\s", "", nom)
        if "🔥" in reste:
            erreurs.append(f"{nom}: feu hors préfixe, badge mensonger")
        reste_fam = re.sub(r"^Kilo [AB] ENV2", "Kilo ENV2", reste)
        if re.search(r"[\[\(\{][A-Ha-h][\]\)\}]|\bfamille[-\s][A-Ha-h]\b|(?<![A-Za-zÀ-ÿ])[A-H](?![A-Za-zÀ-ÿ])|(?<![A-Za-zÀ-ÿ])[a-h](?![A-Za-zÀ-ÿ])", reste_fam):
            erreurs.append(f"{nom}: famille dans le nom, registre seulement")
        # famille en position préfixe seulement ; Kilo A/B mission légitime
        if re.match(r"^[A-Ha-h](\s|-|:)", reste):
            erreurs.append(f"{nom}: famille en préfixe du nom, registre seulement")
        if re.search(r"\b(AUTO_EXECUTER|PILOTE_BORNE|GATE_GERI_VETO|DOSSIER_GERI|DORMANT|GATE|AUTO|PILOTE|VETO|EN_COURS|ACTIF|SCORE)\b|\d+\s*/\s*44|\bscore\s*\d+|\ben[- ]cours(_observé)?\b|\ben_cours_observé\b|\battente(_auto|_pilote)?\b|\bactif_observé\b", reste, re.I):
            erreurs.append(f"{nom}: état/score/gate dans le nom, préfixe fourre-tout")
        # parent
        parent = x.get("parent")
        if niv != "L0" and not parent and not x.get("parent_id"):
            erreurs.append(f"{nom}: parent absent, essaim sans chef")
        pm = re.match(r"^L([0-6])", str(parent or ""))
        if parent and not pm:
            erreurs.append(f"{nom}: parent illisible {parent}")
        elif pm and int(pm.group(1)) >= int(niv[1]):
            erreurs.append(f"{nom}: parent {parent} pas au-dessus de {niv}")
        pid = x.get("parent_id")
        if pid:
            if pid not in par_id:
                erreurs.append(f"{nom}: parent_id absent {pid}")
            elif par_id[pid].get("niveau") in NIVEAUX and \
                    int(par_id[pid]["niveau"][1]) >= int(niv[1]):
                erreurs.append(f"{nom}: parent_id niveau {par_id[pid]['niveau']} pas au-dessus de {niv}")
        # activité
        ts = parse_ts(x.get("derniere_activite_utc") or x.get("observe_utc"))
        if x.get("etat_reel") in ACTIF_ETATS:
            if not x.get("actif_observe"):
                signaux.append(f"{nom}: déclaré {x['etat_reel']} sans agent observé")
            if ts is None:
                signaux.append(f"{nom}: déclaré actif sans activité datée")
            elif ts > ref:
                signaux.append(f"{nom}: observation future {ts.isoformat()}")
            elif (ref - ts).total_seconds() > STAGNATION_S:
                signaux.append(f"{nom}: stagnation {int((ref-ts).total_seconds())}s > {STAGNATION_S}s")
            if not x.get("role_brigade"):
                signaux.append(f"{nom}: actif sans rôle brigade ni agent, essaim possible")
        if x.get("ecart_declare_actif"):
            signaux.append(f"{nom}: écart déclaré/actif consigné au registre")
        if x.get("decision") not in (None,"AUTO_EXECUTER","PILOTE_BORNE","GATE_GERI_VETO","DOSSIER_GERI","DORMANT","COORDINATION"):
            erreurs.append(f"{nom}: décision hors vocabulaire {x.get('decision')}")
        if pid and pid in par_id and pm and par_id[pid].get("niveau") != f"L{pm.group(1)}":
            erreurs.append(f"{nom}: parent label {parent} incohérent parent_id niveau {par_id[pid].get('niveau')}")
        if ts and ts > ref and x.get("etat_reel") not in ACTIF_ETATS:
            signaux.append(f"{nom}: observation future {ts.isoformat()}")
        if niv == "L5" and x.get("cloture_prouvee") is not True:
            signaux.append(f"{nom}: L5 sans clôture prouvée au registre, archive à statuer")
        if niv == "L5" and (x.get("veto") or x.get("decision") in GATE_DECISIONS):
            erreurs.append(f"{nom}: archive L5 avec veto/gate pendant, gate enterré refusé")
        if niv == "L5" and x.get("etat_reel") in ACTIF_ETATS:
            erreurs.append(f"{nom}: L5 actif, archive-suppression ou état incohérent refusé")
    par = {x.get("chat_id"): x.get("parent_id") for x in shards if x.get("parent_id")}
    cycles = set()
    for depart in par:
        vus, cur = [], depart
        while cur in par:
            if cur in vus:
                cycles.add(tuple(sorted(vus[vus.index(cur):]))); break
            vus.append(cur); cur = par[cur]
    for c in sorted(cycles):
        erreurs.append(f"cycle parent_id détecté {list(c)}")
    cycle = data.get("cycle_shards") or {}
    for k in ("slots_occupes","capacite_observee_actifs"):
        if k in cycle and (not isinstance(cycle[k], int) or isinstance(cycle[k], bool) or cycle[k] < 0):
            erreurs.append(f"cycle_shards.{k} non entier positif")
    if isinstance(cycle.get("slots_occupes"), int) and isinstance(cycle.get("capacite_observee_actifs"), int) \
            and cycle["slots_occupes"] > cycle["capacite_observee_actifs"]:
        signaux.append("slots occupés > capacité observée, surcapacité nommée")
    return erreurs, signaux


def age_secondes(x, ref):
    ts = parse_ts(x.get("derniere_activite_utc") or x.get("observe_utc"))
    return None if ts is None else int((ref - ts).total_seconds())


def badge(x, ref):
    age = age_secondes(x, ref)
    age_s = "obs ?" if age is None else f"obs {age}s"
    gate = " GATE" if x.get("decision") in GATE_DECISIONS or x.get("veto") else ""
    return f"[{x['niveau']}{'🔥' * x['nom'].count('🔥')}|{x.get('decision')}|{age_s}{gate}]"


def rendre(data, ref=None, source_file_sha256=None):
    ref = ref or datetime.now(timezone.utc)
    erreurs, signaux = valider(data, ref)
    if erreurs:
        raise ValueError("\n".join(erreurs))
    shards = data["shards"]
    def cle(x):  # tri arbre niveau, famille, récence ; pinned = colonne flux, hors arbre
        ts = parse_ts(x.get("derniere_activite_utc") or x.get("observe_utc"))
        return (x["niveau"], x.get("famille") or "~", -(ts.timestamp() if ts else 0), x["nom"])
    tries = sorted(shards, key=cle)
    lignes = ["Arbre dérivé registre, projection badges, jamais SOT",
              f"Snapshot {data.get('genere_utc')} hash_registre {data.get('hash_registre')}",
              f"Rendu {ref.isoformat()} âge snapshot {int((ref-parse_ts(data['genere_utc'])).total_seconds())}s",
              "Colonne récence = flux, arbre = registre, deux projections même source.",
              "Tri arbre niveau,famille,récence, égalité alphabétique déclarée, pinned hors arbre."]
    famille_courante = object()
    for x in tries:
        if x.get("famille") != famille_courante:
            famille_courante = x.get("famille")
            lignes.append(f"Famille {famille_courante or 'sans famille registre'}")
        indent = "  " * max(1, int(x["niveau"][1]))
        lignes.append(f"{indent}{badge(x, ref)} {x['nom']} · {x.get('etat_reel')} · parent {x.get('parent')}")
    gates = [x for x in tries if x.get("decision") in GATE_DECISIONS or x.get("veto")]
    lignes.append(f"Gate veto unique regroupé ({len(gates)})")
    for x in gates:
        nature = "dossier" if x.get("decision") == "DOSSIER_GERI" else ("veto" if x.get("veto") else "gate sans veto nommé")
        lignes.append(f"  {badge(x, ref)} {x['nom']} · {nature} · veto {x.get('veto')}")
    if signaux:
        lignes.append(f"Signaux déclaré≠actif/stagnation ({len(signaux)})")
        lignes += [f"  ! {s}" for s in signaux]
    ages = [a for a in (age_secondes(x, ref) for x in shards) if a is not None]
    cycle = data.get("cycle_shards") or {}
    metriques = {"lignes": len(lignes), "shards": len(shards),
                 "niveaux": {n: sum(1 for x in shards if x["niveau"] == n) for n in sorted(NIVEAUX)},
                 "gates_regroupes": len(gates), "signaux": len(signaux),
                 "age_max_secondes": max(ages) if ages else None,
                 "slots_occupes_declare": cycle.get("slots_occupes"),
                 "capacite_observee_actifs_declare": cycle.get("capacite_observee_actifs")}
    projection = {"projection_derived": True, "sot": False,
                  "source_genere_utc": data.get("genere_utc"),
                  "source_hash_registre": data.get("hash_registre"),
                  "source_file_sha256": source_file_sha256,
                  "rendu_utc": ref.isoformat(),
                  "tri": "niveau,famille,récence,égalité alphabétique,pinned hors arbre",
                  "metriques": metriques, "ordre": [x["nom"] for x in tries],
                  "gates": [x["nom"] for x in gates], "signaux": signaux}
    return "\n".join(lignes) + "\n", projection


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("registre"); ap.add_argument("--json", dest="json_out"); ap.add_argument("--now")
    a = ap.parse_args(argv)
    ref = None
    if a.now:
        ref = parse_ts(a.now)
        if ref is None:
            print(f"REFUS exit2\n--now illisible {a.now}", file=sys.stderr); return 2
    try:
        brut = Path(a.registre).read_bytes()
        data = json.loads(brut)
    except Exception as e:
        print(f"REFUS exit2\nentrée illisible {e}", file=sys.stderr); return 2
    if not isinstance(data, dict):
        print("REFUS exit2\nregistre non objet JSON", file=sys.stderr); return 2
    try:
        texte, projection = rendre(data, ref, hashlib.sha256(brut).hexdigest())
    except (ValueError, TypeError, AttributeError, KeyError) as e:
        print(f"REFUS exit2\n{e}", file=sys.stderr); return 2
    print(texte, end="")
    if a.json_out:
        Path(a.json_out).write_text(json.dumps(projection, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
