# Plan Kilo — Vérification ENV2 blueprints hiérarchie 7 niveaux, chartes B+C+D, 46 tâches (proposed)

À coller tel quel dans Kilo, ENV2. Statut proposed, aucune canonisation. Nom de fichier historique plan-kilo-30 conservé ; le contenu fait 46 tâches après correction review ROUGE B3 (ajout des volets C+D, tâches 34 à 42, et des sondes B1, tâche 26).

---
## Bloc autonomie, en tête
Recevoir ce plan = autorisation complète de l'exécuter. Aucun GO intermédiaire, aucune confirmation en cours de plan. Kilo décide seul les choix réversibles, s'auto-corrige, continue le reste autour de chaque gate. Gates uniquement sur l'irréversible : destruction, suppression, push, merge, schéma, coût, publication, processus résident, exposition. Préparer tout autour du gate, le documenter en une ligne dans le rapport final, ne jamais l'exécuter sans Geri. Sauvegarde hashée avant toute écriture. Un seul rapport final à Geri, en segments. Aucun code à la place de Kilo au-delà des spécifications ci-dessous : Kilo implémente ses vérifications dans ENV2.

---
## Contexte prouvé à revérifier, pas à croire
unified-design main e97e747d627d1bf93970aeb1ab70ee0fd7ef615b, designs 430, engineering 11, atoms 542, ADR 55 ; ONTOLOGY main 3f113433f0c2c0b485f402d68e2e864edcc095c8, arbre 2300 fichiers, concepts/ 1996 ; intent demande sha256:a897adc513a2119ea5745ab4432ffde7eac088ffda4e2d716028c0ebfb6a42b3 ; HEAD intercompat ONTOLOGY 3f113433f0c2c0b485f402d68e2e864edcc095c8, GOVERNANCE-HUB f2ba2247f119f53ced14a107b3c0729028998621, CITIZENS a8e4b7d7af9b49a4f298a238b00bf70a41d7f1d9, DAX 38845c024bb7bcc877b8563b0405928d724aa97b, SKILLS b598ad6bbe38dfe46596c3f6a6e67e03574096a6, Personae f1906c9d463a03c7bdefc4cc65514d79a980c506, GeriCode 9b78de6ac8e29f581918a9b9afe66e5bf00353e9. Livrables B : manifeste, audit, 2 blueprints, ADR proposed, schéma, contrat, validateur, tests, pilote, diff delete-gate + fichier amendé, ce plan. Livrables C : concepts/meta-engineering.md SHA-256 40e70a9a7d89a297e598844bfa278748acbdf5ed22e117ef7bfd1980657922cd, concepts/engineering.md SHA-256 25c9a6e7455cd19b4120846f2c82ce40ab132547258794947cd896ce054b10d1, audit/registre-meta-formes-crees.md SHA-256 1e20265e71075b3f0b1c12fb7f1aac41279f4e6fcb43d775f07a5fe8bfcba15f. Livrable D : audit/inventaire-reequilibrage-design-engineering.md SHA-256 80bdf388a68ad6c1d191557463a2dd072af3c155c150d8525c0f1e8d1101e587. Tous proposed, snapshot daté 2026-12-19, pas oracle vivant : recalculer sur la source ENV2 actuelle et nommer tout écart de snapshot.

---
## Tâches, volet B : blueprints et counterpart engineering
1. Lire ce plan en entier, déclarer niveau L4 mission, parent L3, périmètre B+C+D et critère de clôture dans le journal ENV2.
2. Sauvegarde hashée avant toute écriture : copier tous les livrables reçus listés au contexte (B, C et D), SHA-256 de chaque fichier, aucun écrasement.
3. Recalculer le SHA-256 de la demande structurée et vérifier intent_hash a897adc5… des deux blueprints, du contrat et des deux concepts C.
4. Vérifier manifeste.md : périmètre B+C+D, hors-périmètre, clôture, anti-loop, L2 parent L1 présents.
5. Recalculer audit-env0.json : designs 430, engineering 11, atoms 542, ADR 55, main e97e747d, 27 appels 200 zéro 429.
6. Comparer audit/audit-env0-2026-12-19.md aux chiffres recalculés, nommer tout écart de transcription.
7. Lire blueprint-hierarchie-conversations-7-niveaux.yaml : frontmatter proposed, version 0.1.0, design_id, layer.
8. Vérifier les 7 niveaux L0-L6 : concept, anti-concept, détecteur, transition de sortie pour chacun, aucun détecteur vide.
9. Vérifier transitions descente, remontée, latérale, archive-réveil : retour déclaré partout, tout accès L0 refusé sans dossier (contournements compris), exception déclarée L6→L1 rapport unique et L1→L5 clôture prouvée veto nul bornée au trajet pilote.
10. Vérifier bus signal : champs enveloppe, jamais commande, jamais secret, pointeur cible/résolution/validation.
11. Vérifier formule /44 : vetos irréversibles complets sans compensation (destruction, suppression, push, merge, schéma, coût, publication, processus résident, exposition, shell libre, secret, identité ou profil privé, canonisation), seuils 36/28, plafond 27 anti-concept sans détecteur ou transition sans retour.
12. Vérifier invariants BP-H7-01 à BP-H7-10 : chacun testable, aucun doublon de sens avec strate repo.
13. Lire blueprint-meta-engineering-hierarchie-7-niveaux.yaml : instanciation design+engineering, supersedes, version, pointeur concept meta-engineering hashé.
14. Vérifier BP-MH7-01 à BP-MH7-10 : intent réel, promotion norme ADR+gate, producteur ≠ checkeur, delete veto.
15. Lire ADR-2026-12-19-001 proposed : contexte, décision, conséquences, gate ; vérifier aucun ADR-2026-12-* au tree local unified-design.
16. Confronter l'homonymie GOVERNANCE-HUB ADR-2026-12-19-001 PR413 : nommer l'écart, ne rien merger, dossier Geri si conflit.
17. Valider schema-registre-hierarchie-7-niveaux.json : draft 2020-12, additionalProperties false, enums niveaux/états/décisions/type_signal, schéma étendu aux 9 propriétés racine et 9 propriétés par ligne du registre réel.
18. Confronter le schéma étendu au registre réel 39 chats : rejouer le test schéma contre registre (validateur structurel stdlib maison), vérifier qu'il échoue si un champ requis est retiré et si un champ libre est ajouté, décisions GATE_GERI_VETO et COORDINATION, score_44 nullable, écarts nommés.
19. Lire contrat-hierarchie-7-niveaux.yaml : enveloppe, états ticket, checkeur, monitor, transitions autorisées/refusées, delete gate.
20. Relire validateur_hierarchie.py : stdlib seul, aucun import externe, aucun secret, CLI registre/bus/trajet, exit 0/2, constantes de champs alignées sur le schéma.
21. Rejouer tests/test_validateur.py en ENV2 : noter nombre de tests, exit code, durée, sans modifier la source du registre.
22. Test négatif saut L6→L0 sans dossier, trajet et bus : refus exit 2 motif nommé attendu.
23. Test négatif commande et secret sur bus, champ et motif valeur : refus exit 2 attendus.
24. Test négatif gate enterré L5 veto non nul : refus exit 2 attendu.
25. Test négatif delete sans gate_geri, niveau inconnu, anti-concept sans détecteur, transition retour vide : refus exit 2 attendus.
26. Tests négatifs sondes review B1, refus exit 2 motif nommé chacun : étape objet sans champ retour ; trajet L6→L5→L0 sans dossier et tout accès L0 sans dossier ; bus type_signal commande.execute ; bus hash pas-un-hash ; champ libre bus, pointeur, trajet, registre racine et ligne ; secret en valeur sans signe égal ; ligne registre réduite au seul niveau ; score_44 booléen.
27. Tests positifs trajet L0→L2→L3→L4→L6→L1→L5, bus signal, L0 en origine, accès L0 avec dossier_gate_geri ou dossier_veto : exit 0 attendus.
28. Rejouer pilote_trajet.py : clics Geri 0, 3 refus provoqués, durée mesurée ; comparer pilote-resultat.json hors duree_secondes, son hash est instable par construction et ne vaut pas preuve.
29. Vérifier diff-delete-gate.md, quatre thèmes et sept lignes touchées : appliquer le diff sur la copie audit du blueprint engineering, comparer au fichier amendé complet, hash des deux côtés.
30. Vérifier intercompat ONTOLOGY 3f113433 et GOVERNANCE-HUB f2ba2247 : HEAD locaux recalculés, écarts snapshot nommés, aucune copie.
31. Vérifier intercompat CITIZENS a8e4b7d7 et DAX 38845c02 : identité et preuve pointées, résolution et validation déclarées.
32. Vérifier intercompat SKILLS b598ad6b, Personae f1906c9d, GeriCode 9b78de6a : HEAD recalculés, écarts nommés.
33. Vérifier PR157 et PR413 état lu en ENV2/ENV0 autorisé : ouvertes ou changées, fait daté, aucune action de merge sans gate.

---
## Tâches, volet C : concepts meta-engineering et engineering, registre des formes meta-*
34. Lire concepts/meta-engineering.md : recalculer SHA-256 40e70a9a…, frontmatter proposed, intent sha256 réel, définition méta-X prenant engineering comme objet, anti-concept cosmétique et détecteur, transitions aller/retour, gate canonisation nommé ; aucune canonisation par le concept.
35. Lire concepts/engineering.md : recalculer SHA-256 25c9a6e7…, concept de base META-CONCEPT-02, absence au snapshot (concepts/engineering.md HTTP 404, arbre ONTOLOGY non tronqué), paire jumelle proposed avec meta-engineering, counterpart exécutable testé, anti-concept et détecteur.
36. Recompter le registre des formes meta-* : 34 chemins concepts/ matchant meta[-_] recalculés depuis l'arbre ONTOLOGY local ou audit/ontology-tree-paths.json, liste confrontée à audit/registre-meta-formes-crees.md (SHA-256 1e20265e… recalculé), note concepts/meta-ontologie/ontology.md compté par son dossier.
37. Vérifier les doublons underscore/tiret nommés : prefixe-meta et prefixe_meta, meta-ontologie et meta_ontologie, prefixe-poly et prefixe_poly, quasi-doublons meta-outil et odo-meta-tool nommés non prouvés ; aucun delete ni fusion ici, arbitrage Geri au dossier regroupé.
38. Vérifier le verdict meta-engineering formé non créé par deux routes : 404 concepts/meta-engineering.md, concepts/engineering.md, concepts/design.md contre 9 appels 200 zéro 429 ; arbre 2300 chemins, concepts/ 1996, aucun chemin meta-engineering ni engineering direct, concepts/core/design.md présent ; règle prefixe-meta et meta-concept META-CONCEPT-01/02/03 contre déclarations racine sans règle de formation ; formes formées non créées (metamorphe, METACLUSTER, ODO, AGENT_RAM) ; search_code incomplet écarté comme preuve.

---
## Tâches, volet D : inventaire et rééquilibrage design ↔ engineering
39. Recalculer l'inventaire D depuis l'arbre local ou audit/tree-paths.json : 2109 chemins, designs/ 430, engineering/ 11, atoms/ 542, ADR/ 55, catalog/ 9 ; ratios avant 430/11 = 39,09 et 134/11 = 12,18, après PR prévues 432/14 = 30,86, catalogue actif 134/14 = 9,57 tant que proposed non catalogué, 136/14 = 9,71 si catalogué ; SHA-256 inventaire 80bdf388… recalculé.
40. Vérifier la décomposition designs/ (142 yaml racine, 164 design.yaml en sous-dossiers, 61 md, 346 yaml au total, reste py 17, json 3, asciidoc 1, dag3 1, sh 1, total 430) et le catalogue 134 items tous active ; limites nommées : catalogue ≠ arbre, counterpart non prouvé item par item.
41. Vérifier les vagues 1 à 3 de rééquilibrage : priorisation par usage réel, critère de sélection vague 2 sans liste inventée, critère de clôture par vague, aucun fichier cosmétique, gate delete à chaque vague, archive froide statuée plutôt que suppression en vague 3.
42. Préparer l'arbitrage métrique cible et archive massive : cible ratio proposée non décidée, seuils et coûts en langage plain, aucun mouvement avant gate Geri ; verser au dossier regroupé de la tâche 44.

---
## Tâches, clôture commune B+C+D
43. Classer chaque écart prouvé des volets B, C et D : bloquant, pilote borné, dossier Geri, selon formule /44 preuves citées, vetos sans compensation.
44. Préparer le dossier gate Geri unique regroupé : publication ENV0, promotion norme, canonisation des concepts, delete, homonymie ADR, doublons underscore/tiret, cible ratio et archive massive, une seule décision demandée, jamais un clic par fichier.
45. Rapport unique final en segments lignes continues : fait, écart, preuves hash/exit, gate, critère ; PROUVÉ > ATTESTÉ > DÉCRIT ; volets B, C et D rapportés séparément.
46. Autopoïétique : générer le plan Kilo suivant, au moins 60 tâches et plus long que ce plan de 46, depuis les seuls écarts prouvés B+C+D de ce rapport, même bloc autonomie, gates irréversible seuls, le joindre au rapport sans l'exécuter.

---
## Critère de clôture du plan
46 tâches rapportées une à une avec preuve recalculée (hash, exit code, test positif et négatif) ou écart nommé, volets B, C et D couverts ; gates regroupés en un dossier Geri unique ; plan suivant d'au moins 60 tâches autopoïétique joint, non exécuté ; zéro push, zéro merge, zéro suppression sans gate Geri.
