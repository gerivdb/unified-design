import pathlib,sys,unittest,re
_ici=pathlib.Path(__file__).parent
for _cand in (_ici.parent/"engineering/engines/engine-vague2-counterparts",_ici):
 if (_cand/"validateur_vague2.py").exists(): sys.path.insert(0,str(_cand)); break
from validateur_vague2 import check_contract,check_registre
BASE=next(c for c in (_ici.parent.parent,_ici.parent/"engineering") if (c/"contracts").is_dir())
class T(unittest.TestCase):
 def test_contracts_ok(self):
  for p in sorted((BASE/"contracts").glob("*.yaml")):
   self.assertEqual(check_contract(p.read_text()),[],p.name)
 def test_registre_ok(self):
  self.assertEqual(check_registre((BASE/"registre-archive-froide-vague3.yaml").read_text()),[])
 def test_neg_hash(self):
  t=(BASE/"contracts/kg-l-contract.yaml").read_text()
  t=re.sub(r"sha256:[0-9a-f]{64}","sha256:ZZZ",t)
  self.assertTrue(check_contract(t))
 def test_neg_delete_sans_gate(self):
  t=(BASE/"contracts/kix-contract.yaml").read_text().replace("gate_geri_irreversible","crud_ordinaire")
  self.assertTrue(check_contract(t))
 def test_neg_detecteur_vide(self):
  t=re.sub(r'detecteur: ".*"','detecteur: ""',(BASE/"contracts/tlm-contract.yaml").read_text())
  self.assertTrue(check_contract(t))
 def test_neg_citations_zero(self):
  t=(BASE/"contracts/llux-contract.yaml").read_text().replace("citations_corpus_declare: 11","citations_corpus_declare: 0")
  self.assertTrue(check_contract(t))
 def test_neg_registre_total_faux(self):
  t=(BASE/"registre-archive-froide-vague3.yaml").read_text().replace("candidats_total: 93","candidats_total: 1")
  self.assertTrue(check_registre(t))
 def test_neg_statut_canonique(self):
  t=(BASE/"contracts/wazaa-contract.yaml").read_text().replace("status: proposed","status: canonical")
  self.assertTrue(check_contract(t))

class MutationsReview(unittest.TestCase):
 def base(self,n="kg-l"): return (BASE/f"contracts/{n}-contract.yaml").read_text()
 def test_hash_faux_format_valide(self):
  t=re.sub(r"sha256:[0-9a-f]{64}","sha256:"+"0"*64,self.base()); self.assertTrue(check_contract(t))
 def test_citations_gonflees(self):
  self.assertTrue(check_contract(self.base().replace("citations_corpus_declare: 33","citations_corpus_declare: 9999")))
 def test_design_substitue(self):
  self.assertTrue(check_contract(self.base().replace("design: kg-l","design: tlm")))
 def test_canonique_ajoute(self):
  self.assertTrue(check_contract(self.base()+"canonique: true\nstatus: canonical\n"))
 def test_champs_vides(self):
  for champ in ("interface","anti_concept","detecteur","transition_retour"):
   t=re.sub(rf'^{champ}: ".*"$',f'{champ}: ""',self.base(),flags=re.M)
   self.assertTrue(check_contract(t),champ)
 def test_octets_faux(self):
  self.assertTrue(check_contract(self.base().replace("octets: 4362","octets: 1")))
 def test_registre_candidat_cite(self):
  t=(BASE/"registre-archive-froide-vague3.yaml").read_text()
  t=t.replace("  - name: admg-dag3-hierarchy","  - name: kg-l",1)
  self.assertTrue(check_registre(t))
 def test_registre_doublon(self):
  t=(BASE/"registre-archive-froide-vague3.yaml").read_text()
  bloc=re.search(r"(  - name: admg-dag3-hierarchy\n(?:.*\n)*?    raison: .*\n)",t).group(1)
  self.assertTrue(check_registre(t.replace(bloc,bloc+bloc,1)))
 def test_registre_path_invalide(self):
  t=(BASE/"registre-archive-froide-vague3.yaml").read_text().replace("path: designs/admg-dag3-hierarchy/design.yaml","path: nimporte/quoi",1)
  self.assertTrue(check_registre(t))

class MutationsReReview(unittest.TestCase):
 def test_detecteur_blanc(self):
  t=re.sub(r'detecteur: ".*"','detecteur: " "',(BASE/"contracts/kg-l-contract.yaml").read_text())
  self.assertTrue(check_contract(t))
 def test_registre_action_destructive(self):
  t=(BASE/"registre-archive-froide-vague3.yaml").read_text()+"action_effective: supprimer les 93 designs\n"
  self.assertTrue(check_registre(t))
 def test_registre_canonique_ajoute(self):
  t=(BASE/"registre-archive-froide-vague3.yaml").read_text()+"canonique: true\nstatus: canonical\n"
  self.assertTrue(check_registre(t))
 def test_registre_path_inexistant_format_valide(self):
  t=(BASE/"registre-archive-froide-vague3.yaml").read_text().replace("path: designs/admg-dag3-hierarchy/design.yaml","path: designs/zzz-inexistant/design.yaml",1)
  self.assertTrue(check_registre(t))
 def test_registre_candidat_substitue_cite(self):
  t=(BASE/"registre-archive-froide-vague3.yaml").read_text().replace("  - name: admg-dag3-hierarchy","  - name: rootx",1)
  self.assertTrue(check_registre(t))
 def test_registre_total_abaisse(self):
  t=(BASE/"registre-archive-froide-vague3.yaml").read_text().replace("candidats_total: 93","candidats_total: 92")
  self.assertTrue(check_registre(t))
 def test_cible_autre_repo(self):
  t=(BASE/"contracts/kg-l-contract.yaml").read_text().replace("gerivdb/unified-design@","gerivdb/autre@")
  self.assertTrue(check_contract(t))
 def test_invariant_regle_videe(self):
  t=re.sub(r'regle: "jamais:.*"','regle: ""',(BASE/"contracts/kg-l-contract.yaml").read_text())
  self.assertTrue(check_contract(t))


class MutationsReReview2(unittest.TestCase):
 def base(self): return (BASE/"contracts/kg-l-contract.yaml").read_text()
 def reg(self): return (BASE/"registre-archive-froide-vague3.yaml").read_text()
 def test_doublon_design(self): self.assertTrue(check_contract(self.base()+"design: tlm\n"))
 def test_doublon_interface_vide(self): self.assertTrue(check_contract(self.base()+'interface: ""\n'))
 def test_doublon_detecteur_blanc(self): self.assertTrue(check_contract(self.base()+'detecteur: " "\n'))
 def test_doublon_cible(self): self.assertTrue(check_contract(self.base()+"  cible: gerivdb/autre@x:designs/tlm/design.yaml\n"))
 def test_doublon_validation(self): self.assertTrue(check_contract(self.base()+"  validation: sha256:"+"0"*64+"\n"))
 def test_registre_doublon_delete_gate(self): self.assertTrue(check_registre(self.reg()+"delete_gate: crud_ordinaire\n"))
 def test_registre_doublon_total(self): self.assertTrue(check_registre(self.reg()+"candidats_total: 1\n"))
 def test_regle_quotes_simples_vide(self):
  self.assertTrue(check_contract(re.sub(r'regle: "jamais:.*"',"regle: ''",self.base())))
 def test_regle_sans_valeur(self):
  self.assertTrue(check_contract(re.sub(r'regle: "jamais:.*"',"regle:",self.base())))
 def test_action_archiver(self): self.assertTrue(check_registre(self.reg()+"action_effective: archiver les 93 designs\n"))
 def test_action_casse(self): self.assertTrue(check_registre(self.reg()+"action_effective: Supprimer les designs\n"))
 def test_action2(self): self.assertTrue(check_registre(self.reg()+"action2: supprimer les designs\n"))
 def test_action_indentee(self): self.assertTrue(check_registre(self.reg()+"  action_effective: supprimer les designs\n"))
 def test_action_aucune_hesitation(self): self.assertTrue(check_registre(self.reg()+"action_effective: supprimer sans aucune hésitation\n"))


class MutationsReReview3(unittest.TestCase):
 def base(self): return (BASE/"contracts/kg-l-contract.yaml").read_text()
 def reg(self): return (BASE/"registre-archive-froide-vague3.yaml").read_text()
 def test_doublon_espace_colon_design(self): self.assertTrue(check_contract(self.base()+"design : tlm\n"))
 def test_combo_espace_colon(self):
  self.assertTrue(check_contract(self.base()+"status : canonical\ncanonique : true\ndelete_gate : crud_ordinaire\n"))
  self.assertTrue(check_registre(self.reg()+"status : canonical\ncanonique : true\ndelete_gate : crud_ordinaire\n"))
 def test_doublon_quote_design(self): self.assertTrue(check_contract(self.base()+'"design": tlm\n'))
 def test_action_espace_colon(self): self.assertTrue(check_registre(self.reg()+"action_effective : supprimer les designs\n"))
 def test_action_quote(self): self.assertTrue(check_registre(self.reg()+'"action_effective": supprimer les designs\n'))
 def test_action_tiret(self): self.assertTrue(check_registre(self.reg()+"action-effective: supprimer les designs\n"))
 def test_action_nominale_suppression(self): self.assertTrue(check_registre(self.reg()+"action_effective: suppression des 93 designs\n"))
 def test_action_nominale_deletion(self): self.assertTrue(check_registre(self.reg()+"action_effective: deletion of designs\n"))
 def test_regle_vide_yaml(self):
  for v in ("[]","null","~",'"" # commentaire',"' '"):
   self.assertTrue(check_contract(re.sub(r'regle: "jamais:.*"',f"regle: {v}",self.base())),v)
 def test_champ_null(self):
  for champ in ("interface","anti_concept","detecteur","transition_retour"):
   for v in ("null","~"):
    self.assertTrue(check_contract(re.sub(rf'^{champ}: ".*"$',f"{champ}: {v}",self.base(),flags=re.M)),(champ,v))
 def test_action_effacer(self): self.assertTrue(check_registre(self.reg()+"action_effective: effacer les designs\n"))
 def test_action_DELETE(self): self.assertTrue(check_registre(self.reg()+"action_effective: DELETE designs\n"))
 def test_action_contrat(self): self.assertTrue(check_contract(self.base()+"action_effective: supprimer le design\n"))


class MutationsReReview4(unittest.TestCase):
 def base(self): return (BASE/"contracts/kg-l-contract.yaml").read_text()
 def reg(self): return (BASE/"registre-archive-froide-vague3.yaml").read_text()
 def test_doublon_quote_simple(self): self.assertTrue(check_contract(self.base()+"'design': tlm\n"))
 def test_combo_quote_simple(self):
  self.assertTrue(check_contract(self.base()+"'status': canonical\n'canonique': true\n'delete_gate': crud_ordinaire\n"))
  self.assertTrue(check_registre(self.reg()+"'status': canonical\n'canonique': true\n'delete_gate': crud_ordinaire\n"))
 def test_action_quote_simple(self): self.assertTrue(check_registre(self.reg()+"'action_effective': supprimer les designs\n"))
 def test_action_multiligne(self):
  self.assertTrue(check_registre(self.reg()+"action_effective: >\n  supprimer les 93 designs\n"))
  self.assertTrue(check_contract(self.base()+"action_effective:\n  supprimer le design\n"))
 def test_champ_sans_valeur(self):
  for champ in ("interface","anti_concept","detecteur","transition_retour"):
   self.assertTrue(check_contract(re.sub(rf'^{champ}: ".*"$',f"{champ}:",self.base(),flags=re.M)),champ)
   self.assertTrue(check_contract(re.sub(rf'^{champ}: ".*"$',f"{champ}:   ",self.base(),flags=re.M)),champ)
 def test_valeurs_vides_yaml2(self):
  for v in ("[ ]","{ }","!!null ''"):
   self.assertTrue(check_contract(re.sub(r'regle: "jamais:.*"',f"regle: {v}",self.base())),v)
   self.assertTrue(check_contract(re.sub(r'^interface: ".*"$',f"interface: {v}",self.base(),flags=re.M)),v)
 def test_registre_champs_sans_valeur(self):
  for champ in ("vague","critere","transition_retour"):
   self.assertTrue(check_registre(re.sub(rf'^{champ}:.*$',f"{champ}:",self.reg(),flags=re.M)),champ)


class MutationsReReview5(unittest.TestCase):
 def base(self): return (BASE/"contracts/kg-l-contract.yaml").read_text()
 def reg(self): return (BASE/"registre-archive-froide-vague3.yaml").read_text()
 def test_vague_contrat_vide(self):
  for v in ("","  ",'""',"[]","[ ]","{}","{ }","null","~","!!null","!!null ''","!!null ~"):
   self.assertTrue(check_contract(re.sub(r"^vague:.*$",f"vague: {v}",self.base(),flags=re.M)),v)
 def test_bangnull_scalaire(self):
  for v in ("!!null ~","!!null null","!!null Null","!!null NULL",'!!null " "',"!!null ' '"):
   self.assertTrue(check_contract(re.sub(r'regle: "jamais:.*"',f"regle: {v}",self.base())),v)
   self.assertTrue(check_contract(re.sub(r'^interface: ".*"$',f"interface: {v}",self.base(),flags=re.M)),v)
   self.assertTrue(check_registre(re.sub(r"^critere:.*$",f"critere: {v}",self.reg(),flags=re.M)),v)
 def test_action_ligne_blanche(self):
  for bloc in (">","|",""):
   self.assertTrue(check_registre(self.reg()+f"action_effective: {bloc}\n\n  supprimer les designs\n"),bloc)
   self.assertTrue(check_contract(self.base()+f"action_effective: {bloc}\n  \n  supprimer le design\n"),bloc)

if __name__=="__main__": unittest.main(verbosity=2)
