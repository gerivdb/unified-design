#!/usr/bin/env python3
"""Validateur counterparts vague 2 + registre vague 3, stdlib seul, proposed.
Recoupe chaque contrat contre le manifeste figé snapshot main 7c330523
(design, chemin, sha256, octets, citations corpus déclaré 113 fichiers).
"""
import pathlib,re,sys
MANIFESTE={'kg-l': {'path': 'designs/kg-l/design.yaml', 'sha256': 'f16b74d9fb7bce0643c607765692dd018066dfff8e86de6d0f28ba61d118bd18', 'bytes': 4362, 'citations': 33}, 'tlm': {'path': 'designs/tlm/design.yaml', 'sha256': '046ab22106317bfa2079a8c0961bdb4efaf6b58deb7e27d6f791a719e2b92103', 'bytes': 1825, 'citations': 29}, 'kix': {'path': 'designs/kix/design.yaml', 'sha256': 'c6772b3ef3b11cb32297b611eb7d07b397ca59600728354e5f35f56ad32414a1', 'bytes': 11224, 'citations': 25}, 'trix': {'path': 'designs/trix/design.yaml', 'sha256': '2cd476909b97a98168300ded0b776ca90e1b7468cc5690231836846939213d54', 'bytes': 1011, 'citations': 21}, 'auto-design': {'path': 'designs/auto-design/design.yaml', 'sha256': '6b99365c284a555a2398795db6037d904b479d8dd9bec66ec58ee8c9aa7232a6', 'bytes': 4232, 'citations': 20}, 'kg-l-type-guard': {'path': 'designs/kg-l-type-guard/design.yaml', 'sha256': 'a528bc9be0b077e24ac58e23215ac1832bd4b86ffaa48fe405fb2c6e57be46af', 'bytes': 3582, 'citations': 12}, 'llux': {'path': 'designs/llux/design.yaml', 'sha256': 'eab0ea41716cffcc7df2d5252cdb2087b7b9760e16485e5949ef9799e805acca', 'bytes': 9236, 'citations': 11}, 'wazaa': {'path': 'designs/wazaa/design.yaml', 'sha256': '1b7553f9113780f3f0accef2643ac2db8714354a402166f66adac8a0d41a5143', 'bytes': 1108, 'citations': 11}, 'talex': {'path': 'designs/talex/design.yaml', 'sha256': '8059abd35d9f878f59069a80b24b9003554bb97aad9d49ab282dfc872268d8ef', 'bytes': 2749, 'citations': 9}, 'safe-action-gate': {'path': 'designs/safe-action-gate/design.yaml', 'sha256': '0c2ce8220a7a3fed01d8626081d4a51b75cbd5c58ba1faa43416d96dbe0bcba9', 'bytes': 4580, 'citations': 7}}
TRANCHE=set(MANIFESTE)
CANDIDATS={'friction-analyzer': 'designs/friction-analyzer/design.yaml', 'verses': 'designs/verses/design.yaml', 'integration-framework': 'designs/integration-framework/design.yaml', 'rlm-243': 'designs/rlm-243/design.yaml', 'timx': 'designs/timx/design.yaml', 'fractal-recursion': 'designs/fractal-recursion/design.yaml', 'maxwell-triad': 'designs/maxwell-triad/design.yaml', 'ouroboros': 'designs/ouroboros/design.yaml', 'plix-audio': 'designs/plix-audio/design.yaml', 'voltx': 'designs/voltx/design.yaml', 'DAG-3-Design': 'designs/DAG-3-Design/design.yaml', 'artifact-layers-design': 'designs/artifact-layers-design/design.yaml', 'regex-safety-validator': 'designs/regex-safety-validator/design.yaml', 'rlm243': 'designs/rlm243/design.yaml', 'toroidal-invariant': 'designs/toroidal-invariant/design.yaml', 'admg-dag3-hierarchy': 'designs/admg-dag3-hierarchy/design.yaml', 'admg-state-model': 'designs/admg-state-model/design.yaml', 'agent-manager-json-schema': 'designs/agent-manager-json-schema/design.yaml', 'artifact-ownership-routing': 'designs/artifact-ownership-routing/design.yaml', 'bootstrap': 'designs/bootstrap/design.yaml', 'buzz-persistent-state': 'designs/buzz-persistent-state/design.yaml', 'capability-awareness': 'designs/capability-awareness/design.yaml', 'circuit-breaker-pattern': 'designs/circuit-breaker-pattern/design.yaml', 'clone-governance': 'designs/clone-governance/design.yaml', 'codedb-e5620': 'designs/codedb-e5620/design.yaml', 'compliance-scanner': 'designs/compliance-scanner/design.yaml', 'conflict-resolver-pattern': 'designs/conflict-resolver-pattern/design.yaml', 'conversation-semantic-layer': 'designs/conversation-semantic-layer/design.yaml', 'dual-path-rbf-llm': 'designs/dual-path-rbf-llm/design.yaml', 'ecosystem-artifact-layers-design': 'designs/ecosystem-artifact-layers-design/design.yaml', 'force-path-access': 'designs/force-path-access/design.yaml', 'frequency-engineering': 'designs/frequency-engineering/design.yaml', 'incremental-scan-cache': 'designs/incremental-scan-cache/design.yaml', 'infx': 'designs/infx/design.yaml', 'local-ci-protocol': 'designs/local-ci-protocol/design.yaml', 'loopx-proof-of-life-automation': 'designs/loopx-proof-of-life-automation/design.yaml', 'm5-production-ontologique': 'designs/m5-production-ontologique/design.yaml', 'merge-fork-balance': 'designs/merge-fork-balance/design.yaml', 'neuro-symbolic-model-converter': 'designs/neuro-symbolic-model-converter/design.yaml', 'pattern-first-right-capture': 'designs/pattern-first-right-capture/design.yaml', 'pr-review-resolver-design': 'designs/pr-review-resolver-design/design.yaml', 'prd-moc-progress-sync': 'designs/prd-moc-progress-sync/design.yaml', 'procedural-shader-projection': 'designs/procedural-shader-projection/design.yaml', 'zero-heap-ring-buffer': 'designs/zero-heap-ring-buffer/design.yaml', 'causex': 'designs/causex/design.yaml', 'chronox': 'designs/chronox/design.yaml', 'client-architecture': 'designs/client-architecture/design.yaml', 'clm-pipeline': 'designs/clm-pipeline/design.yaml', 'conversation-cognitive': 'designs/conversation-cognitive/design.yaml', 'deployex': 'designs/deployex/design.yaml', 'flex-api': 'designs/flex-api/design.yaml', 'flowx': 'designs/flowx/design.yaml', 'gateway-manager': 'designs/gateway-manager/design.yaml', 'gbnf-llux': 'designs/gbnf-llux/design.yaml', 'git-atomic-staging': 'designs/git-atomic-staging/design.yaml', 'gitex': 'designs/gitex/design.yaml', 'harnex': 'designs/harnex/design.yaml', 'http-server-design': 'designs/http-server-design/design.yaml', 'identx': 'designs/identx/design.yaml', 'kg-l-coherence-watchdog': 'designs/kg-l-coherence-watchdog/design.yaml', 'kg-l-fixture-registry': 'designs/kg-l-fixture-registry/design.yaml', 'kglx': 'designs/kglx/design.yaml', 'kix-error-recovery': 'designs/kix-error-recovery/design.yaml', 'korx': 'designs/korx/design.yaml', 'llm-core': 'designs/llm-core/design.yaml', 'llux-index': 'designs/llux-index/design.yaml', 'llux-learn': 'designs/llux-learn/design.yaml', 'llux-match': 'designs/llux-match/design.yaml', 'llux-replay': 'designs/llux-replay/design.yaml', 'loopx-category-registration-protocol': 'designs/loopx-category-registration-protocol/design.yaml', 'loopx-dryrun-causal-audit': 'designs/loopx-dryrun-causal-audit/design.yaml', 'loopx-module-stub-generation': 'designs/loopx-module-stub-generation/design.yaml', 'loopx-registry-entry-point-contract': 'designs/loopx-registry-entry-point-contract/design.yaml', 'loopx-wrapper-standardization': 'designs/loopx-wrapper-standardization/design.yaml', 'morphex': 'designs/morphex/design.yaml', 'packaging-contract': 'designs/packaging-contract/design.yaml', 'prognex': 'designs/prognex/design.yaml', 'pseudo-lm-from-role': 'designs/pseudo-lm-from-role/design.yaml', 'referex': 'designs/referex/design.yaml', 'repoxt': 'designs/repoxt/design.yaml', 'rlm-deploy': 'designs/rlm-deploy/design.yaml', 'rlm-mdu': 'designs/rlm-mdu/design.yaml', 'rlm-release': 'designs/rlm-release/design.yaml', 'session-boot-design': 'designs/session-boot-design/design.yaml', 'strata-orchestrator-assignment': 'designs/strata-orchestrator-assignment/design.yaml', 'syncx': 'designs/syncx/design.yaml', 'telox': 'designs/telox/design.yaml', 'timx-feature-store': 'designs/timx-feature-store/design.yaml', 'tlm-lang': 'designs/tlm-lang/design.yaml', 'topex': 'designs/topex/design.yaml', 'trixd': 'designs/trixd/design.yaml', 'workflow-sot-completeness': 'designs/workflow-sot-completeness/design.yaml', 'workflow-yaml-structure-validator': 'designs/workflow-yaml-structure-validator/design.yaml'}
def _vide(v):
 v=(v or "").split("#")[0].strip()
 if v.startswith("!!null"): v=v[6:].strip()
 v=v.strip('"').strip("'").strip()
 return not v or v.replace(" ","").replace("\t","") in ("[]","{}","null","Null","NULL","~","!!null")
def _champ(txt,nom):
 m=re.search(r"^"+nom+r":[ \t]*(.*)$",txt,re.M); return m.group(1).strip() if m else None
def check_contract(txt):
 errs=[]
 for _nom,_val in (("status","proposed"),("canonique","false")):
  if len(re.findall(r"^\s*['\"]?"+_nom+r"['\"]?\s*:",txt,re.M))!=1 or _champ(txt,_nom)!=_val: errs.append(f"{_nom} doit être {_val} unique")
 for _nom in ("design","interface","anti_concept","detecteur","transition_retour","vague"):
  if len(re.findall(r"^\s*['\"]?"+_nom+r"['\"]?\s*:",txt,re.M))!=1: errs.append(f"champ {_nom} non unique")
 for _nom in ("cible","validation","octets","citations_corpus_declare"):
  if len(re.findall(r"^\s*['\"]?"+_nom+r"['\"]?\s*:",txt,re.M))!=1: errs.append(f"champ {_nom} non unique")
 if _vide(_champ(txt,"vague")): errs.append("vague vide")
 design=_champ(txt,"design")
 if design not in MANIFESTE: return errs+[f"design hors manifeste: {design}"]
 exp=MANIFESTE[design]
 cible=_champ(txt,"  cible") or ""
 if cible!=f"gerivdb/unified-design@7c330523888071f55722cad819a4122537fe4975:{exp['path']}": errs.append("cible pointeur != manifeste")
 if (_champ(txt,"  validation") or "")!="sha256:"+exp["sha256"]: errs.append("hash design != manifeste")
 if (_champ(txt,"  octets") or "")!=str(exp["bytes"]): errs.append("octets != manifeste")
 if (_champ(txt,"  citations_corpus_declare") or "")!=str(exp["citations"]): errs.append("citations != manifeste")
 for nom in ("interface","anti_concept","detecteur","transition_retour"):
  if _vide(_champ(txt,nom)): errs.append(f"{nom} vide ou absent")
 if "invariants:" not in txt or f"INV-{design.upper()}-01" not in txt or f"INV-{design.upper()}-02" not in txt: errs.append("invariants spécifiques absents")
 _regles=re.findall(r"^    regle:(.*)$",txt,re.M)
 if len(_regles)<2: errs.append("règles invariants < 2")
 for regle in _regles:
  if _vide(regle): errs.append("règle invariant vide")
 if len(re.findall(r"^\s*['\"]?delete_gate['\"]?\s*:",txt,re.M))!=1 or _champ(txt,"delete_gate")!="gate_geri_irreversible": errs.append("delete sans gate Geri unique")
 for _a in re.findall(r"^\s*['\"]?action[\w-]*['\"]?\s*:.*(?:\n(?:[ \t]*\n)*[ \t]+\S.*)*",txt,re.M|re.I):
  if re.search(r"(supprim|suppress|delet|archiv|effac)",_a,re.I) and _a.strip() not in ("action: aucune suppression, aucun archivage effectif, delete/archive = gate Geri regroupé",):
   errs.append("action destructive déclarée")
 return errs
def check_registre(txt):
 errs=[]
 for _nom,_val in (("status","proposed"),("canonique","false")):
  if len(re.findall(r"^\s*['\"]?"+_nom+r"['\"]?\s*:",txt,re.M))!=1 or _champ(txt,_nom)!=_val: errs.append(f"registre {_nom} doit être {_val} unique")
 for _a in re.findall(r"^\s*['\"]?action[\w-]*['\"]?\s*:.*(?:\n(?:[ \t]*\n)*[ \t]+\S.*)*",txt,re.M|re.I):
  if re.search(r"(supprim|suppress|delet|archiv|effac)",_a,re.I) and _a.strip() not in ("action: aucune suppression, aucun archivage effectif, delete/archive = gate Geri regroupé",):
   errs.append("action destructive déclarée")
 if "aucune suppression" not in txt or "gate Geri" not in txt: errs.append("registre gate absent")
 if re.search(r"^action:.*(supprim|delete|archivage effectif(?!.*aucun))",txt,re.M) and "aucun archivage effectif" not in txt:
  errs.append("action destructive déclarée")
 for _nom in ("candidats_total","vague","critere","action","transition_retour","delete_gate"):
  if len(re.findall(r"^\s*['\"]?"+_nom+r"['\"]?\s*:",txt,re.M))!=1: errs.append(f"registre champ {_nom} non unique")
 if _champ(txt,"delete_gate")!="gate_geri_irreversible": errs.append("registre delete sans gate Geri")
 for _nom in ("vague","critere","transition_retour"):
  if _vide(_champ(txt,_nom)): errs.append(f"registre {_nom} vide")
 noms=re.findall(r"^  - name: (.+)$",txt,re.M)
 cand=re.findall(r"^  - name: (.+)\n    path: (\S+)\n    citations_corpus: 0",txt,re.M)
 m=re.search(r"candidats_total: (\d+)",txt)
 if not m or int(m.group(1))!=len(cand): errs.append("candidats_total != items")
 if len(set(n for n,_ in cand))!=len(cand): errs.append("candidat en doublon")
 if dict(cand)!=CANDIDATS: errs.append("ensemble candidats != manifeste figé 93")
 for n,p in cand:
  if n in TRANCHE: errs.append(f"candidat cité en tranche: {n}")
  if CANDIDATS.get(n)!=p: errs.append(f"path candidat != manifeste: {n}")
 return errs
def main(argv):
 if not argv: print("aucun fichier"); return 2
 errs=[]
 for p in argv:
  txt=pathlib.Path(p).read_text(encoding="utf-8")
  e=check_registre(txt) if "registre-archive" in p else check_contract(txt)
  errs += [f"{p}: {x}" for x in e]
 if errs:
  print("\n".join(errs)); return 2
 print(f"OK {len(argv)} fichiers"); return 0
if __name__=="__main__": sys.exit(main(sys.argv[1:]))
