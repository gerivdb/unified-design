# Blueprint workflow modes Kilo — ce qui anime les éléments
Statut: proposed, non canonique. Proposition Muse ENV7 2027-01-02,
arbitrage Geri, vérification ENV2 avant canonisation.
Pointeurs: termes gerivdb/ONTOLOGY, normes gerivdb/REPO-STANDARDS,
contrats gerivdb/GOVERNANCE-HUB, citizens gerivdb/CITIZENS.

Séparer: modes code/architect/ask/debug/orchestrator, surfaces
VSIX RSCode cockpit, Kilo Desktop swarm, VS Code/Antigravity replis.
Relier: registre CITIZENS, pointeurs DAX/TOPOS.
Animer: workflow = événement -> garde -> transition -> preuve de
transition hashée -> état suivant. Sans garde ni preuve, pas de bascule.

Transitions T01-T12: ask->architect (périmètre, écart nommés),
architect->code (critère clôture, preuves attendues, gates listés),
code->debug (sortie capturée, exit code), debug->code (cause reproduite),
code->architect (écart nommé, détecteur), orchestrator->sous-tâche
(contrat retour, budget), tout->orchestrator (blocage nommé, état sauvé),
VSIX->Desktop (indépendance prouvée, capacité ENV2 budgetée),
Desktop->VSIX (rapports reçus, état réconcilié), RSCode->repli
(blocage reproduit, état sauvé), tout->GROX (capacité liste blanche,
manifeste signé), tout->ENV7 (dossier synthétique, gate Geri si irréversible).
Anti-loop: état inchangé = silence; plafond 6 transitions sans progrès.
Moteur ENV7 testé: NDJSON, refus garde nommé, hash de transition.
Consommateur: décision de bascule Muse/GeriCode. Retrait si zéro
bascule décidée en 14 jours. Inconnu ENV2: modes custom réels,
corrélation citizens, délégation Orchestrator effective.
