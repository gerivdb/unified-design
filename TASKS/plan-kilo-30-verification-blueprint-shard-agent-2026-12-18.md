# Plan Kilo 30 tâches — Vérification ENV2 blueprint shard+agent management
Autonomie : recevoir ce plan = autorisation d'exécuter tout le plan. Aucun GO intermédiaire. Choix réversibles tranchés seul et consignés. Gates uniquement sur l'irréversible : destruction, suppression, push, merge, schéma, coût, publication, processus résident, exposition ; préparer tout autour, une ligne au rapport final, continuer le reste. Rapport unique final. Plan autopoïétique : terminer en générant le plan 60 suivant depuis les écarts prouvés.
Objet : vérifier en ENV2 le blueprint proposed `designs/blueprint-shard-agent-management.yaml` de unified-design, PR muse-env7, statut proposed non figé. Ne rien canoniser, Geri arbitre.
1. Inventaire ENV2 unified-design : branche, HEAD, status, changements préexistants à préserver, hash du blueprint reçu.
2. Comparer blueprint reçu et état ENV0 poussé, écart nommé si divergence.
3. Relire designs/kilo-shard-boot, vérifier V-0 à V-5 et BOOT-7 contre le cycle de vie du blueprint.
4. Relire designs/agent-manager, documenter double en-tête, strate L0/L2, racine C:\DevTools.
5. Proposer réconciliation agent-manager en branche locale, sans push.
6. Compter designs et engineering, mesurer l'écart à la règle 1:1, chiffres exacts.
7. Lister blueprints existants et leurs intent_hash, distinguer symbolique et réel.
8. Vérifier les trois rules internes, statut et applicabilité réelle.
9. Cartographier ONTOLOGY/ local contre repo ONTOLOGY, doublons et pointeurs.
10. Vérifier pointeurs GeriCode, Personae, RULES, GOVERNANCE-HUB, REPO-STANDARDS, DAX, CITIZENS, SKILLS : cible, résolution, validation.
11. Tester résolution de chaque pointeur, échecs consignés, aucun chaînage silencieux.
12. Écrire validateur manifeste shard en lecture seule, champs obligatoires du blueprint.
13. Test positif : shard complet accepté.
14. Test négatif : shard sans critère de clôture rejeté avec motif.
15. Test négatif : agent sans shard propriétaire rejeté.
16. Test négatif : pointeur cassé bloque la clôture.
17. Tester âge du gate et snapshot/hash dans le registre, cas gate enterré détecté.
18. Vérifier distinction shard/agent/citizen/skill/bot sur exemples réels ENV2.
19. Comparer Agent Manager Kilo/GeriCode réel au rôle blueprint, écarts nommés.
20. Comparer Shard Manager réel, s'il existe, au rôle blueprint ; absence déclarée si introuvable, deux routes de recherche.
21. Mesurer coût validateur sur legacy ENV2, temps et mémoire.
22. Vérifier aucune régression sur kilo-shard-boot existant, avant/après.
23. Auditer cohérence rapport, diff, tests, état Git.
24. Classer chaque affirmation du blueprint : prouvé, attesté, décrit, réfuté.
25. Proposer amendements blueprint en branche locale, diff lisible, sans push.
26. Préparer ADR GOVERNANCE-HUB en proposition seulement si justifié, sinon dire pourquoi non.
27. Préparer inscription CITIZENS/DAX en proposition, aucune écriture registre sans gate.
28. Évaluer bénéfice bots dédiés ontologie/rules/gates, coût et preuve attendue, recommandation.
29. Générer plan 60 suivant depuis écarts prouvés, tâches écrites en entier.
30. Rapport final unique : tâches, tests exacts, chiffres, hashes, écarts, fichiers, gates préparés en une ligne chacun, décisions restantes pour Geri.
