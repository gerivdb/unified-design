# Plan Kilo 36 — Vérification ENV2 cycle shards, shard_manager/GeriCode (proposed)
À coller tel quel dans Kilo, ENV2. Statut proposed, aucune canonisation.
## Bloc autonomie
Recevoir ce plan = autorisation complète. Aucun GO intermédiaire. Kilo décide les choix réversibles, s'auto-corrige, continue autour des gates. Gates uniquement irréversible : destruction, suppression, push, merge, schéma, coût, publication, résident, exposition, archive/delete effectif de shard. Sauvegarde hashée avant écriture. Un seul rapport final segments. Aucun code à la place de Kilo au-delà des spécifications.
## Contexte à revérifier, pas à croire
Charte cycle SHA-256 be5fc1daba40ac4fd60bb337023b60f301d1361559bef21f598f1ee0a73ef3ec, outil base 5474104f5405a87b8812cabfa88c223261602cac650031d2581831653afeab24, blueprint hiérarchie PR158 mergée 7c330523 proposed, concept meta-engineering PR197 mergée b661c21d proposed, formule e95de241 option B. Snapshot daté 2026-12-19, recalculer source actuelle ENV2, nommer écarts stale.
## Tâches
1. Déclarer niveau L4 mission, parent L3, périmètre cycle shards, critère de clôture au journal ENV2.
2. Sauvegarde hashée avant écriture des fichiers reçus, SHA-256 chacun, aucun écrasement.
3. Recalculer charte be5fc1da et outil base 5474104f, nommer tout écart.
4. Lire blueprint cycle proposed : frontmatter, intent_hash réel, layer L2.
5. Vérifier boucle 9 étapes, retour déclaré à chaque étape.
6. Vérifier ressources mesurées : agents, âge, 900s, 429, file Kilo, navigateur, WIP borné.
7. Vérifier 8 états et transitions aller/retour, réveil L5 inclus.
8. Vérifier anti-concepts feignant/loop rompu/slot fantôme/archive-suppression, détecteur chacun.
9. Vérifier formule 44 vetos seuils 36/28 plafond 27, JEVX ombre.
10. Vérifier bus signal jamais commande/secret, refus L6 vers L0.
11. Vérifier invariants BP-CYC-01 à 10 testables, aucun doublon strate repo.
12. Lire contrat engineering : entrée, validation, transitions, capacité, journal.
13. Relire shard_cycle.py counterpart : stdlib, aucune commande émise, aucun delete.
14. Comparer counterpart à l'outil base 5474104f, diff nommé ligne par ligne.
15. Rejouer tests 18 en ENV2, nombre exit durée notés.
16. Test négatif veto file score 44 jamais admis, exit/motif.
17. Test négatif archive sans clôture prouvée refusée.
18. Test négatif admission sous 429 refusée file capacité.
19. Test négatif score 20 jamais admis ni relancé auto.
20. Test slot fantôme activité ancienne et état terminal détecté.
21. Test déclaré sans agent relance 36+, pilote 28-35, dossier <28.
22. Test réveil L5 avec et sans slot, retour archive re-clôture.
23. Test journal chaîné prev_hash/hash recalculés, altération détectée.
24. Test validation doublons, score booléen, état inconnu exit 2.
25. Rejouer pilote synthétique, comparer actions hors durée/utc.
26. Localiser shard_manager ENV2 réel, chemin, HEAD, statut, par deux routes.
27. Corréler états shard_manager aux 8 états cycle, écarts nommés, aucune copie.
28. Corréler GeriCode sessions Kilo A/B à capacité/file, fluidité 2/3/4 mesurée.
29. Vérifier WAZAA signal seulement si présent, jamais commande ni canonisation.
30. Vérifier registre shards ENV2/ENV7 pointeurs, Main écrivain, snapshot hash.
31. Mesurer capacité réelle ENV2 legacy : agents, âge, stagnation, 429, navigateur.
32. Pilote sandbox cycle sur copie registre, aucune archive/delete effectif.
33. Métriques pilote : clics Geri, âge attente, stagnation, slots libérés, rework, 429.
34. Check indépendant ENV2 producteur différent, verdict structuré.
35. Rapport final unique segments fait/pas fait/plan/gate/critère, hashes recalculés.
36. Générer plan suivant 60+ depuis écarts prouvés, autopoïétique, gates irréversibles seuls.
