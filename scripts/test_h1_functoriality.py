#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tests de fonctorialite H1 sur WAZAA (lecture seule, pas de processus resident).
Taches 19-24 du plan REF-411.
"""

import sys
import asyncio
import hashlib
import json
import uuid
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

WAZAA_ROOT = Path(r"D:\DO\WEB\TOOLS\L4-TOOLS\WAZAA")
sys.path.insert(0, str(WAZAA_ROOT))

from src.bus.wazaabus import WazaaBusCore, InProcessBackend
from src.bus.message import WazaaMessage, MessageType, StrateLevel
from src.routing.wazaarouter import WazaaRouter, STRATE_ROUTING_TABLE

SEED = 42
results = {
    "seed": SEED,
    "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    "wazaa_root": str(WAZAA_ROOT),
    "tests": {},
}

def sha256(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, default=str).encode("utf-8")).hexdigest()

async def run_all():
    bus = WazaaBusCore(backend=InProcessBackend())
    received = defaultdict(list)

    async def make_handler(topic):
        async def handler(msg):
            received[topic].append(msg)
        return handler

    # --- Tache 20 : Test identite F(id) = id sur N objets ---
    N_ID = 7
    identity_results = []
    for i in range(N_ID):
        topic = f"L4-TOOLS/TEST/identity/{i}"
        msg = WazaaMessage(
            topic=topic,
            msg_type=MessageType.ACTION,
            source="test-source",
            target="test-target",
            payload={"value": i, "op": "identity"},
            strate=StrateLevel.L4_TOOLS,
            intent_hash=f"0x{i:064x}",
        )
        handler = await make_handler(topic)
        bus.subscribe(topic, handler)
        await bus.publish(topic, msg)
        # Donner le temps au handler async de recevoir
        await asyncio.sleep(0.01)
        msgs = received[topic]
        ok = False
        if msgs:
            m = msgs[-1]
            ok = (m.id == msg.id and m.topic == msg.topic and m.payload == msg.payload and m.intent_hash == msg.intent_hash)
        identity_results.append({"i": i, "topic": topic, "ok": ok, "received": len(msgs)})
    results["tests"]["identity"] = {
        "n": N_ID,
        "ok_count": sum(1 for r in identity_results if r["ok"]),
        "loss_rate": (N_ID - sum(1 for r in identity_results if r["ok"])) / N_ID,
        "details": identity_results,
    }

    # --- Tache 21 : Test composition F(g o f) = F(g) o F(f) sur M paires ---
    M_COMP = 6
    composition_results = []
    for i in range(M_COMP):
        t1 = f"L4-TOOLS/TEST/comp1/{i}"
        t2 = f"L4-TOOLS/TEST/comp2/{i}"
        step1 = []
        step2 = []
        async def h1(msg, s=step1, t=t2):
            s.append(msg)
            await bus.publish(t, WazaaMessage(
                topic=t, msg_type=MessageType.ACTION, source="step1", target="step2",
                payload={"value": msg.payload.get("value", 0) + 1, "chain": msg.payload.get("chain", []) + [t]},
                strate=StrateLevel.L4_TOOLS,
                intent_hash=msg.intent_hash,
            ))
        async def h2(msg, s=step2):
            s.append(msg)
        bus.subscribe(t1, h1)
        bus.subscribe(t2, h2)
        msg0 = WazaaMessage(
            topic=t1, msg_type=MessageType.ACTION, source="origin", target="final",
            payload={"value": 0, "chain": [t1]},
            strate=StrateLevel.L4_TOOLS,
            intent_hash=f"0xcomp{i:064x}",
        )
        await bus.publish(t1, msg0)
        await asyncio.sleep(0.05)
        ok = False
        if step1 and step2:
            m1 = step1[-1]
            m2 = step2[-1]
            # Composition : step2 a bien reçu le message transforme par step1
            ok = (m2.payload.get("value") == 1 and t2 in m2.payload.get("chain", []))
        composition_results.append({"i": i, "t1": t1, "t2": t2, "ok": ok, "step1": len(step1), "step2": len(step2)})
    results["tests"]["composition"] = {
        "m": M_COMP,
        "ok_count": sum(1 for r in composition_results if r["ok"]),
        "loss_rate": (M_COMP - sum(1 for r in composition_results if r["ok"])) / M_COMP,
        "details": composition_results,
    }

    # --- Tache 22 : Preservation des invariants (tache 17) ---
    invariants = ["id", "topic", "payload", "intent_hash", "wal_trace", "msg_type"]
    inv_results = {}
    for inv in invariants:
        ok_count = 0
        total = 5
        for j in range(total):
            topic = f"L4-TOOLS/TEST/inv/{inv}/{j}"
            msg = WazaaMessage(
                topic=topic, msg_type=MessageType.ACTION, source="s", target="t",
                payload={"v": j}, strate=StrateLevel.L4_TOOLS,
                intent_hash=f"0x{inv}{j:064x}", wal_trace=f"wal-{inv}-{j}",
            )
            handler = await make_handler(topic)
            bus.subscribe(topic, handler)
            await bus.publish(topic, msg)
            await asyncio.sleep(0.01)
            msgs = received[topic]
            if msgs:
                m = msgs[-1]
                if inv == "id": ok = m.id == msg.id
                elif inv == "topic": ok = m.topic == msg.topic
                elif inv == "payload": ok = m.payload == msg.payload
                elif inv == "intent_hash": ok = m.intent_hash == msg.intent_hash
                elif inv == "wal_trace": ok = m.wal_trace == msg.wal_trace
                elif inv == "msg_type": ok = m.msg_type == msg.msg_type
                else: ok = False
            else:
                ok = False
            if ok: ok_count += 1
        inv_results[inv] = {"ok": ok_count, "total": total, "loss_rate": (total - ok_count) / total}
    results["tests"]["invariants"] = inv_results

    # --- Tache 23 : Test negatif — message invalide detecte comme perte ---
    neg_results = []
    invalid_cases = [
        {"topic": "", "desc": "topic vide"},
        {"topic": None, "desc": "topic None"},
        {"payload": None, "desc": "payload None"},
    ]
    for case in invalid_cases:
        topic = "L4-TOOLS/TEST/neg"
        try:
            msg = WazaaMessage(
                topic=case.get("topic") or "L4-TOOLS/TEST/neg",
                msg_type=MessageType.ACTION, source="s", target="t",
                payload=case.get("payload", {"v": 1}),
                strate=StrateLevel.L4_TOOLS,
            )
            handler = await make_handler(topic)
            bus.subscribe(topic, handler)
            await bus.publish(topic, msg)
            await asyncio.sleep(0.01)
            # Si le message est cree et publie sans erreur, c'est transporte (pas detecte comme perte)
            neg_results.append({"case": case["desc"], "detected_as_loss": False, "note": "message transporte sans erreur"})
        except Exception as e:
            neg_results.append({"case": case["desc"], "detected_as_loss": True, "note": f"erreur: {type(e).__name__}"})
    results["tests"]["negative"] = {
        "cases": len(invalid_cases),
        "detected_as_loss": sum(1 for r in neg_results if r["detected_as_loss"]),
        "details": neg_results,
    }

    # --- Tache 24 : Test limites ---
    limit_results = []
    # Payload vide
    try:
        msg = WazaaMessage(topic="L4-TOOLS/TEST/lim/empty", msg_type=MessageType.ACTION, source="s", target="t", payload={}, strate=StrateLevel.L4_TOOLS)
        handler = await make_handler("L4-TOOLS/TEST/lim/empty")
        bus.subscribe("L4-TOOLS/TEST/lim/empty", handler)
        await bus.publish("L4-TOOLS/TEST/lim/empty", msg)
        await asyncio.sleep(0.01)
        limit_results.append({"case": "payload_vide", "ok": len(received["L4-TOOLS/TEST/lim/empty"]) > 0, "note": "recu"})
    except Exception as e:
        limit_results.append({"case": "payload_vide", "ok": False, "note": f"erreur: {e}"})
    # Payload tres grand (100 Ko)
    big_payload = {"data": "x" * 100000}
    try:
        msg = WazaaMessage(topic="L4-TOOLS/TEST/lim/big", msg_type=MessageType.ACTION, source="s", target="t", payload=big_payload, strate=StrateLevel.L4_TOOLS)
        handler = await make_handler("L4-TOOLS/TEST/lim/big")
        bus.subscribe("L4-TOOLS/TEST/lim/big", handler)
        await bus.publish("L4-TOOLS/TEST/lim/big", msg)
        await asyncio.sleep(0.05)
        limit_results.append({"case": "payload_100ko", "ok": len(received["L4-TOOLS/TEST/lim/big"]) > 0, "note": "recu"})
    except Exception as e:
        limit_results.append({"case": "payload_100ko", "ok": False, "note": f"erreur: {e}"})
    # Unicode
    try:
        msg = WazaaMessage(topic="L4-TOOLS/TEST/lim/unicode", msg_type=MessageType.ACTION, source="s", target="t", payload={"texte": "café r\u00e9sum\u00e9 \u4e2d\u6587 emoji \U0001F600"}, strate=StrateLevel.L4_TOOLS)
        handler = await make_handler("L4-TOOLS/TEST/lim/unicode")
        bus.subscribe("L4-TOOLS/TEST/lim/unicode", handler)
        await bus.publish("L4-TOOLS/TEST/lim/unicode", msg)
        await asyncio.sleep(0.01)
        limit_results.append({"case": "unicode", "ok": len(received["L4-TOOLS/TEST/lim/unicode"]) > 0, "note": "recu"})
    except Exception as e:
        limit_results.append({"case": "unicode", "ok": False, "note": f"erreur: {e}"})
    # Ordre inverse (publier 3 messages, verifier ordre de reception)
    try:
        order_topic = "L4-TOOLS/TEST/lim/order"
        received[order_topic] = []
        handler = await make_handler(order_topic)
        bus.subscribe(order_topic, handler)
        for k in range(5):
            await bus.publish(order_topic, WazaaMessage(topic=order_topic, msg_type=MessageType.ACTION, source="s", target="t", payload={"seq": k}, strate=StrateLevel.L4_TOOLS))
        await asyncio.sleep(0.05)
        seqs = [m.payload.get("seq") for m in received[order_topic]]
        limit_results.append({"case": "ordre_5_messages", "ok": seqs == [0, 1, 2, 3, 4], "note": f"sequences recues: {seqs}"})
    except Exception as e:
        limit_results.append({"case": "ordre_5_messages", "ok": False, "note": f"erreur: {e}"})
    # Doublon (meme id publie deux fois)
    try:
        dup_topic = "L4-TOOLS/TEST/lim/dup"
        received[dup_topic] = []
        handler = await make_handler(dup_topic)
        bus.subscribe(dup_topic, handler)
        dup_msg = WazaaMessage(topic=dup_topic, msg_type=MessageType.ACTION, source="s", target="t", payload={"seq": 99}, strate=StrateLevel.L4_TOOLS)
        await bus.publish(dup_topic, dup_msg)
        await bus.publish(dup_topic, dup_msg)
        await asyncio.sleep(0.02)
        limit_results.append({"case": "doublon_meme_id", "ok": len(received[dup_topic]) == 2, "note": f"{len(received[dup_topic])} receptions"})
    except Exception as e:
        limit_results.append({"case": "doublon_meme_id", "ok": False, "note": f"erreur: {e}"})
    # Horodatage absent (WazaaMessage n'a pas de champ timestamp explicite, on verifie que ca passe)
    try:
        msg = WazaaMessage(topic="L4-TOOLS/TEST/lim/nots", msg_type=MessageType.ACTION, source="s", target="t", payload={"v": 1}, strate=StrateLevel.L4_TOOLS)
        handler = await make_handler("L4-TOOLS/TEST/lim/nots")
        bus.subscribe("L4-TOOLS/TEST/lim/nots", handler)
        await bus.publish("L4-TOOLS/TEST/lim/nots", msg)
        await asyncio.sleep(0.01)
        limit_results.append({"case": "sans_horodatage_explicite", "ok": len(received["L4-TOOLS/TEST/lim/nots"]) > 0, "note": "recu (pas de champ timestamp dans le schema)"})
    except Exception as e:
        limit_results.append({"case": "sans_horodatage_explicite", "ok": False, "note": f"erreur: {e}"})

    results["tests"]["limits"] = limit_results

    # --- Verdict H1 selon critères gelés (tâche 7) ---
    id_ok = results["tests"]["identity"]["ok_count"] == results["tests"]["identity"]["n"]
    comp_ok = results["tests"]["composition"]["ok_count"] == results["tests"]["composition"]["m"]
    inv_all_ok = all(v["ok"] == v["total"] for v in results["tests"]["invariants"].values())
    neg_ok = results["tests"]["negative"]["detected_as_loss"] == results["tests"]["negative"]["cases"]
    limits_ok = all(r["ok"] for r in limit_results)

    h1_confirm = id_ok and comp_ok and inv_all_ok and neg_ok and limits_ok
    h1_refuted = (not id_ok) or (not comp_ok)  # contre-exemple suffit

    results["verdict_h1"] = {
        "identite_tous_ok": id_ok,
        "composition_tous_ok": comp_ok,
        "invariants_tous_ok": inv_all_ok,
        "negatif_tous_detectes": neg_ok,
        "limites_tous_ok": limits_ok,
        "verdict": "confirmee" if h1_confirm else ("refutee" if h1_refuted else "partielle"),
        "motif": "Tous les critères obligatoires satisfaits" if h1_confirm else ("Contre-exemple identité ou composition détecté" if h1_refuted else "Sous-ensemble satisfait"),
    }

    # Sauvegarder le rapport JSON
    out_path = Path(r"C:\Users\GG\AppData\Local\Temp\kilo\h1_test_results.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(results, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    print(json.dumps(results["verdict_h1"], indent=2, ensure_ascii=False))
    print(f"\nRapport complet: {out_path}")
    return 0 if h1_confirm else 1

if __name__ == "__main__":
    exit_code = asyncio.run(run_all())
    sys.exit(exit_code)
