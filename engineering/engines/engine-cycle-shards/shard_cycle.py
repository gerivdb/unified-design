#!/usr/bin/env python3
"""Cycle shard management ENV7 proposed: slots, file, relance, archive L5.

Engineering counterpart du blueprint-meta-engineering-cycle-shards.
Base: bin/shard_cycle.py gouvernance sha256 5474104f (29 lignes), étendu car
tests négatifs l'exigeaient: veto en file, score<28, 429, slot fantôme,
réveil L5, validation stricte, journal paramétrable. Décision seulement,
aucune commande émise, aucun archive/delete effectif.
Entrée JSON stdin: {capacity, resources:{rate_limit_429,file_kilo,navigateur_slots},
 shards:[{id,state,score,veto,age_s,agent_active,last_activity_age_s,
          closure_proven,fixed,wake_requested}], queue:[{id,score,veto}]}
États: file_attente admis en_cours_observé stagnant gate_geri clos_prouvé
       archivé_l5 réveillé (alias legacy en_cours, compté actif seulement si activité récente datée).
Sortie JSON actions déterministes. Erreur validation: exit 2.
"""
import argparse, datetime, hashlib, json, pathlib, sys

STATES = {"file_attente","admis","en_cours_observé","stagnant","gate_geri",
          "clos_prouvé","archivé_l5","réveillé","en_cours"}
ACTIVE_STATES = {"admis","en_cours_observé","stagnant","réveillé"}
STAGNATION_S = 900

def _int(v, name, lo=None, hi=None):
    if isinstance(v, bool) or not isinstance(v, int):
        raise ValueError(f"{name}: entier requis")
    if lo is not None and v < lo: raise ValueError(f"{name}: < {lo}")
    if hi is not None and v > hi: raise ValueError(f"{name}: > {hi}")
    return v

def _check(item, kind):
    if not isinstance(item, dict) or not isinstance(item.get("id"), str) or not item["id"]:
        raise ValueError(f"{kind}: id chaîne requis")
    for f in ("veto","agent_active","closure_proven","fixed","wake_requested"):
        if f in item and not isinstance(item[f], bool):
            raise ValueError(f"{kind}.{f}: booléen requis")
    _int(item.get("score", 0), f"{kind}.score", 0, 44)
    if kind == "shard":
        if item.get("state") not in STATES:
            raise ValueError(f"shard.state inconnu: {item.get('state')!r}")
        _int(item.get("age_s", 0), "shard.age_s", 0)
        for f in ("last_activity_age_s","last_progress_age_s"):
            if item.get(f) is not None:
                _int(item[f], f"shard.{f}", 0)

def decide(d):
    if not isinstance(d, dict): raise ValueError("entrée objet requis")
    cap = _int(d.get("capacity"), "capacity", 0)
    shards, queue = d.get("shards"), d.get("queue", [])
    if not isinstance(shards, list) or not isinstance(queue, list):
        raise ValueError("shards/queue: listes requises")
    res = d.get("resources", {}) or {}
    if not isinstance(res, dict): raise ValueError("resources: objet requis")
    if "rate_limit_429" in res and not isinstance(res["rate_limit_429"], bool):
        raise ValueError("resources.rate_limit_429: booléen requis")
    rate429 = bool(res.get("rate_limit_429"))
    for s in shards: _check(s, "shard")
    for q in queue: _check(q, "queue")
    ids = [s["id"] for s in shards]; qids = [q["id"] for q in queue]
    if len(set(ids)) != len(ids) or len(set(qids)) != len(qids) or set(ids) & set(qids):
        raise ValueError("ids dupliqués shard/file")

    actions, freed, slot_need = [], 0, []  # slot_need: (priorité, -score, id, action)
    active_observed = 0
    for s in shards:
        sid, state, score = s["id"], s["state"], s.get("score", 0)
        agent = bool(s.get("agent_active"))
        recent = s.get("last_activity_age_s") is not None and s["last_activity_age_s"] <= STAGNATION_S
        finishing = state == "clos_prouvé" and s.get("closure_proven") and agent and recent
        fantome = agent and not finishing and (state in {"archivé_l5","clos_prouvé","file_attente","gate_geri"}
                             or not recent)
        if agent and recent and (state in ACTIVE_STATES or state == "en_cours" or finishing):
            active_observed += 1
        if s.get("veto") or state == "gate_geri":
            actions.append({"id": sid, "action": "gate_geri_regroupe",
                            "motif": "veto jamais compensé par le score"})
        elif fantome:
            actions.append({"id": sid, "action": "slot_fantome_detecte",
                            "motif": "agent déclaré sans activité observée récente ou état terminal"})
        elif s.get("closure_proven") and state == "clos_prouvé" and not s.get("fixed"):
            actions.append({"id": sid, "action": "archiver_l5_liberer_slot",
                            "motif": "clôture prouvée, archive réveillable, jamais suppression"})
            if finishing: freed += 1  # slot seulement si l'agent finissant l'occupait
        elif state == "clos_prouvé" and not s.get("closure_proven"):
            actions.append({"id": sid, "action": "cloture_non_prouvee_refus_archive",
                            "motif": "déclaré clos sans preuve, PROUVÉ seul clôt"})
        elif state == "archivé_l5" and s.get("wake_requested"):
            if score >= 36: slot_need.append((0, -score, sid, "reveiller_l5"))
            elif score >= 28: slot_need.append((1, -score, sid, "reveiller_l5_pilote"))
            else: actions.append({"id": sid, "action": "dossier_geri_score_bas",
                                  "motif": "réveil score <28"})
        elif agent and recent and (state in ACTIVE_STATES or state == "en_cours") and (
                (s.get("last_progress_age_s") or 0) > STAGNATION_S
                or (state == "stagnant" and s.get("last_progress_age_s") is None
                    and s.get("age_s", 0) > STAGNATION_S)):
            actions.append({"id": sid, "action": "anti_loop_stagnation",
                            "motif": f"âge/stagnation > {STAGNATION_S}s, check avant relance"})
        elif state == "file_attente" and not agent:
            if score >= 36: slot_need.append((2, -score, sid, "admettre_file_attente"))
            elif score >= 28: slot_need.append((3, -score, sid, "admettre_pilote_borne"))
            else: actions.append({"id": sid, "action": "dossier_geri_score_bas",
                                  "motif": "file score <28"})
        elif not agent and state in {"en_cours","en_cours_observé","admis","stagnant","réveillé"}:
            # déclaré sans agent != en cours observé
            if score >= 36: slot_need.append((0, -score, sid, "relancer_maintenant"))
            elif score >= 28: slot_need.append((1, -score, sid, "pilote_borne"))
            else: actions.append({"id": sid, "action": "dossier_geri_score_bas",
                                  "motif": "déclaré sans agent, score <28, correction registre"})

    free = max(0, cap - active_observed + freed)
    slots = 0 if rate429 else free
    admitted = 0
    for _prio, _neg, sid, action in sorted(slot_need):
        if admitted < slots:
            actions.append({"id": sid, "action": action}); admitted += 1
        else:
            actions.append({"id": sid, "action": "file_attente_capacite",
                            "motif": "429" if rate429 else "capacité observée pleine"})
    for q in sorted(queue, key=lambda x: (-x.get("score", 0), x["id"])):
        if q.get("veto"):
            actions.append({"id": q["id"], "action": "gate_geri_regroupe",
                            "motif": "veto en file, jamais admis"})
        elif q.get("score", 0) >= 36 and admitted < slots:
            actions.append({"id": q["id"], "action": "admettre_file_attente"}); admitted += 1
        elif 28 <= q.get("score", 0) <= 35 and admitted < slots:
            actions.append({"id": q["id"], "action": "admettre_pilote_borne"}); admitted += 1
        elif q.get("score", 0) < 28:
            actions.append({"id": q["id"], "action": "dossier_geri_score_bas",
                            "motif": "score <28, jamais admis"})
        else:
            actions.append({"id": q["id"], "action": "file_attente_capacite",
                            "motif": "429" if rate429 else "capacité observée pleine"})
    return {"capacity": cap, "active_observed": active_observed, "free_slots": free,
            "freed": freed, "admissible": slots, "admitted": admitted,
            "rate_limit_429": rate429,
            "surcapacite": active_observed > cap,
            "actions": actions,
            "utc": datetime.datetime.now(datetime.timezone.utc).isoformat()}

def verify_journal(path):
    p = pathlib.Path(path)
    if not p.exists() or not p.read_text(encoding="utf-8").strip(): return True
    prev = ""
    for line in p.read_text(encoding="utf-8").strip().splitlines():
        try: rec = json.loads(line)
        except Exception: return False
        if not isinstance(rec, dict): return False
        expect_prev = hashlib.sha256(prev.encode()).hexdigest() if prev else None
        if rec.get("prev_hash") != expect_prev: return False
        body = {k: v for k, v in rec.items() if k != "hash"}
        if rec.get("hash") != hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest():
            return False
        prev = line
    return True

def journal(out, path):
    if not verify_journal(path):
        raise ValueError("journal altéré, append refusé")
    p = pathlib.Path(path)
    prev = ""
    if p.exists() and p.read_text(encoding="utf-8").strip():
        prev = p.read_text(encoding="utf-8").strip().splitlines()[-1]
    out = dict(out)
    out["prev_hash"] = hashlib.sha256(prev.encode()).hexdigest() if prev else None
    out["hash"] = hashlib.sha256(json.dumps(out, sort_keys=True).encode()).hexdigest()
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a", encoding="utf-8") as f:
        f.write(json.dumps(out, sort_keys=True, ensure_ascii=False) + "\n")
    return out

def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--journal", default=None, help="journal JSONL hashé chaîné, optionnel")
    args = ap.parse_args(argv)
    try:
        out = decide(json.load(sys.stdin))
        if args.journal: out = journal(out, args.journal)
    except Exception as e:
        print(json.dumps({"error": str(e)}, ensure_ascii=False)); return 2
    print(json.dumps(out, ensure_ascii=False)); return 0

if __name__ == "__main__":
    sys.exit(main())
