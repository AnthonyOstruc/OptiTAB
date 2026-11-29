# MPSI / MP2I (maths) — chapitre par chapitre (GO du 2026-11-09)

Consigne du propriétaire : « commencer la MPSI maths, chapitre par chapitre, un truc
ultra propre, bien rédigé, pédagogique, tout doit être impeccable, avec 12 exercices,
aucun exercice ne doit se répéter, des exercices bien propres et complets ; ça va être
un des plus utilisés. Dès que le premier chapitre est fini, tu le mets en ligne et tu me
dis pour le vérifier, avant mon GO pour le prochain. »
→ UN chapitre à la fois, effort high ; après chaque chapitre : import + ACTIVATION de
la notion, prévenir le propriétaire, ATTENDRE son GO.

État de départ (contexte 42 « MPSI / MP2I ») : 15 notions INACTIVES, 0 exercice, des
cours et fiches anciens (non v1). Source de qualité : le livre OptiTAB
`livre/livre-maths/livre-mpsi/` (20 chapitres conformes au programme officiel MPSI/MP2I,
BO spécial n° 1 du 11/02/2021, 24 exercices + corrigés par chapitre, figures TikZ,
vérifications `verifications/chapitre_NN.py`). La liste des notions du site sera
alignée sur le programme officiel au fil des chapitres (titres officiels).

## Consigne de chapitre (à lire par l'agent)
Règles générales : `GUIDE_CHANTIER.md`, `FORMAT.md`, consigne de lot de `FILE_4E.md`.
1. **Programme officiel MPSI/MP2I** (BO spécial n° 1 du 11/02/2021) : TOUTES les
   capacités du chapitre couvertes, vocabulaire et notations officiels, niveau prépa
   (démonstrations rédigées, rigueur), titre du cours = intitulé officiel.
2. **Cours façon manuel de prépa** : définitions, théorèmes AVEC démonstrations (ou
   idée de preuve), méthodes, exemples rédigés, erreurs fréquentes, « À retenir ».
   **Fiche** dense (l'essentiel à savoir par cœur + méthodes + pièges).
3. **EXACTEMENT 12 exercices**, dans la logique des concours et des bons sites de prépa (classiques de colle, TD, écrits ; inventés ou inspirés, parfaitement adaptés à la classe),, tous DIFFÉRENTS (aucune répétition de méthode ou de
   contexte ; chacun a un rôle précis dans la couverture du programme), progression
   Découverte → Entraînement → Approfondissement → Type concours (4 + 4 + 2 + 2
   environ). Titres « Type - Sujet ». Chaque exercice : énoncé clair (questions
   numérotées), corrigé (`Étapes:`) COMPLET et rédigé comme une copie de prépa
   (méthode, étapes détaillées, résultat encadré, erreur fréquente / à retenir),
   `Solution:` courte. Exercices écrits en `Id: nouveau-1` … `nouveau-12` s'il n'en
   existe aucun en ligne.
4. **Figures — partout où elles sont nécessaires (rappel du propriétaire, 09/11)**, au style des livres (`figures_livre.py` ; le TikZ du livre MPSI peut
   être repris) partout où elles aident : cours, fiche, énoncé (sans la réponse),
   corrigé (complété en vert). Jamais de texte sur un trait, lisibles sur téléphone.
5. **Vérifications** : chaque calcul, identité, contre-exemple vérifiés avec sympy
   (`verif_<id>.py`) ; programmes Python exécutés.
6. **Téléphone** : captures regardées en 1 ou 2 passes ; formules longues découpées.
7. **Fin** : `verifier_notion.py --navigateur` = 0 problème, `etat.json` = « pret »,
   RAPPORT.md.
8. **Pédagogie (rappel du propriétaire, 09/11 : « rendu impeccable et bien pédagogique »)** :
   chaque notion part d'une intuition ou d'un exemple avant la définition formelle ; chaque
   théorème dit à quoi il sert et quand l'utiliser ; chaque démonstration annonce son idée
   avant les calculs ; aucun « on voit facilement » ; transitions qui expliquent le fil du
   chapitre ; corrigés qui disent POURQUOI on choisit la méthode, pas seulement comment.
9. **Relecture finale obligatoire** avant « pret » : relire tout le chapitre comme un
   étudiant qui découvre (clarté, progression, aucune coquille, aucune notation non
   définie, aucun saut de raisonnement) et corriger ; le noter dans RAPPORT.md.
   Puis contrôle du coordinateur (lecture des corrigés + captures) AVANT l'import.

Interdits : aucune écriture en base, aucun git, seulement son dossier, verrous
`outils/.verrous`, fichiers temporaires préfixés par l'id, ne jamais copier de livre ou
PDF sur le Bureau.

## File
| Notion (site) | Livre | Statut |
|---|---|---|
| 114 Raisonnement et vocabulaire ensembliste | ch. 01 | IMPORTÉ + ACTIVÉ 09/11 09 h 33 (12 ex. 5574–5585) — VALIDÉ par le propriétaire (« excellent ») |
| 459 Compléments de calcul algébrique et de trigonométrie | ch. 02 | IMPORTÉ + ACTIVÉ 09/11 11 h 57 (12 ex. 5586–5597, 48 figures, 619 contrôles) |
| 460 Nombres complexes | ch. 03 | IMPORTÉ + ACTIVÉ 09/11 15 h 27 (12 ex., 53 figures, 17 020 contrôles) |
| 461 Techniques fondamentales de calcul différentiel et intégral | ch. 04 | IMPORTÉ + ACTIVÉ 09/11 15 h 41 (12 ex., 47 figures, 374 contrôles) |
| 462 Nombres réels et suites numériques | ch. 05 | IMPORTÉ + ACTIVÉ 09/11 15 h 20 (12 ex., 34 figures, 177 contrôles) |
| 463 Fonctions d'une variable réelle : limites et continuité, dérivabilité, convexité | ch. 06 | COMPLET — IMPORTÉ + ACTIVÉ 09/11 19 h 19 (12 ex. 5634–5645, 55 figures, 178 contrôles) |
| 464 Arithmétique dans l'ensemble des entiers relatifs | ch. 07 | IMPORTÉ + ACTIVÉ 09/11 19 h 49 (12 ex., 25 figures, 224 contrôles) |
| 465 Structures algébriques usuelles | ch. 08 | IMPORTÉ + ACTIVÉ 09/11 19 h 50 (12 ex., 30 figures, 298 contrôles) |
| 466 Calcul matriciel et systèmes linéaires | ch. 09 | IMPORTÉ + ACTIVÉ 10/11 09 h 53 (12 ex., 30 figures, 748 contrôles) |
| 467 Polynômes et fractions rationnelles | ch. 10 | IMPORTÉ + ACTIVÉ 10/11 09 h 27 (12 ex., 37 figures, 236 contrôles) |
| 468 Analyse asymptotique | ch. 11 | IMPORTÉ + ACTIVÉ 10/11 10 h 33 (12 ex., 27 figures, 212 contrôles) |
| 469 Espaces vectoriels et applications linéaires | ch. 12 | IMPORTÉ + ACTIVÉ 10/11 14 h 02 (12 ex., 44 figures, 233 contrôles) |
| 470 Matrices | ch. 13 | IMPORTÉ + ACTIVÉ 10/11 15 h 50 (12 ex., 24 figures, 827 contrôles) |
| 471 Groupe symétrique et déterminants | ch. 14 | IMPORTÉ + ACTIVÉ 10/11 20 h 45 (12 ex., 32 figures, 288 contrôles) |
| 472 Intégration | ch. 15 | IMPORTÉ + ACTIVÉ 10/11 14 h 37 (12 ex., 39 figures, 162 contrôles) |
| 473 Dénombrement | ch. 16 | IMPORTÉ + ACTIVÉ 10/11 10 h 55 (12 ex., 36 figures, 222 contrôles) |
| 474 Probabilités | ch. 17 | IMPORTÉ + ACTIVÉ 10/11 15 h 36 (12 ex., 37 figures, 209 contrôles) |
| 475 Espaces préhilbertiens réels | ch. 18 | IMPORTÉ + ACTIVÉ 10/11 16 h 13 (12 ex., 48 figures, 2 836 contrôles) |
| 476 Procédés sommatoires discrets | ch. 19 | IMPORTÉ + ACTIVÉ 10/11 19 h 24 (12 ex., 28 figures, 218 contrôles) |
| 477 Fonctions de deux variables | ch. 20 | IMPORTÉ + ACTIVÉ 10/11 20 h 37 (12 ex., 42 figures, 1 945 contrôles) |

## Journal
- 09/11 ~08 h 30 : GO ; ré-export 114 ; agent lancé (4e agent, en parallèle de la 6e).
- 09/11 08 h 30 : propriétaire : « revalider les noms des chapitres selon le programme officiel » → `outils/restructurer_mpsi.py` : 20 chapitres officiels (arrêté du 5/01/2021) en 2 thèmes « Premier semestre » / « Deuxième semestre » ; 14 anciennes notions sans exercice supprimées (sauvegarde restructurer_mpsi_20261109-083025.json), anciens dossiers déplacés dans chantier/mpsi/_anciennes_notions_20261109/ ; 19 notions créées inactives (459–477). Consigne ajoutée : exercices complets dans la logique des concours / bons sites de prépa.
- 09/11 ~08 h 40 : rappel du propriétaire : schémas et figures partout où c'est nécessaire (cours, fiche, énoncés, corrigés), comme d'habitude ; transmis à l'agent 114.
- 09 h 33 : 114 IMPORTÉ et ACTIVÉ. Cours et fiche avaient été vidés le 02/11 (vider_parcours) : recréés (cours 479, fiche 417), fichiers renommés. ATTENTE du GO du propriétaire pour le chapitre 2.
- 09/11 ~09 h 45 : propriétaire : « excellent chapitre 1, je te laisse continuer ; quand tu auras fini les chapitres de 6e en cours, tu mets en pause la 6e et 3 agents en même temps pour la MPSI » → dès que 140, 141, 142 (6e) sont importés : 6e EN PAUSE, 3 agents MPSI (459, 460, 461, puis la suite), chaque chapitre importé + activé dès qu'il est prêt.
- ~09 h 50 : correction : **2 agents MPSI en même temps** (pas 3), après la fin des 6e en cours. Effort high conservé (chapitre 1 fait en high = « excellent »).
- ~09 h 55 : propriétaire : « par défaut, le chapitre qui demande plus, change-le automatiquement » → effort **xhigh** pour les chapitres les plus abstraits/techniques : 463 (limites, continuité, dérivabilité), 469 (espaces vectoriels), 470 (matrices), 471 (groupe symétrique, déterminants), 472 (intégration), 475 (préhilbertiens), 476 (procédés sommatoires), 477 (deux variables) ; **high** pour les autres. Liste ajustable si un chapitre high se révèle difficile (relance en xhigh).
- ~10 h : propriétaire : « si t'as besoin d'extra high, fais-le pour tous, je veux le plus impeccable » → **xhigh pour TOUS les chapitres MPSI** (remplace la liste ci-dessus).
- 09 h 52 : 140 (6e) importé → 459 lancé (xhigh).
- ~09 h 55 : propriétaire : « fais chapitre par chapitre, **1 agent max**, mais ne coupe pas ce que t'as » → on laisse finir 141, 142 (6e) et 459 ; plus AUCUN lancement tant qu'ils tournent ; ensuite UN SEUL agent à la fois (MPSI 460, puis 461…).
- 10 h 39 : propriétaire : « mets-moi la MPSI active en ligne » → NIVEAU 21 « MPSI / MP2I » ACTIVÉ (`outils/activer_niveau_mpsi.py`, sauvegarde activer_niveau_mpsi_20261109-103901.json) : est_actif True, ordre 12 (après la Terminale), filtres Découverte / Entraînement / Approfondissement / Type concours. Vérifié sur l'API en ligne. Seules les notions activées s'affichent (114 aujourd'hui).
- ~10 h 55 : propriétaire : « quand tu auras fini le chapitre 2, arrête-toi » → après l'import + activation de 459 : ARRÊT, aucun nouvel agent (460 sur GO).
- 11 h 57 : 459 IMPORTÉ + ACTIVÉ (`outils/activer_notion.py`). ARRÊT comme demandé : aucun agent ne tourne ; 460 sur GO.
- ~13 h 20 : propriétaire : « je te laisse démarrer le chapitre 4 et 5 en parallèle » → 461 et 462 lancés (xhigh) à côté de 460 : 3 agents MPSI. Après eux : ARRÊT, GO pour 463.
- 14 h 03 : propriétaire : « arrête-toi sans rien casser, je te remets en marche dans 30 min » → 460, 461, 462 ARRÊTÉS proprement (aucun verrou, aucun processus restant ; rien en base). 460 : cours, fiche, 12 exercices écrits, figures en cours ; 461 : vérifs des valeurs faites, rédaction des exercices commencée ; 462 : valeurs vérifiées, rédaction des exercices commencée. Reprise = SendMessage aux 3 agents (même contexte).
- 14 h 21 : « continue » → 460, 461, 462 REPRIS (même contexte).
- 15 h 20 : 462 IMPORTÉ + ACTIVÉ (relu : ex. 6 et 11).
- 15 h 27 : 460 IMPORTÉ + ACTIVÉ (relu : ex. 8). Remarque : le site numérote les chapitres ACTIFS dans l'ordre (tant que 461 n'est pas actif, « Nombres réels et suites » s'affiche en 4e position).
- 15 h 41 : 461 IMPORTÉ + ACTIVÉ (relu : ex. 5) → 5/20 en ligne. ARRÊT : aucun agent ne tourne ; 463 sur GO. (Verrou chrome_2.lock vide de 15 h 02 laissé en place : propriétaire incertain, peut-être Codex.)
- 15 h 49 : GO « fais le chapitre suivant » → 463 lancé seul (xhigh). Après lui : ARRÊT, GO pour 464.
- 16 h 35 : propriétaire : « pour aujourd'hui fais juste 1 exercice mais en ligne, et continue demain la suite » → 463 : cours + fiche + nouveau-1 seulement, import + activation ce soir ; DEMAIN : nouveau-2 à nouveau-12 (plan dans RAPPORT.md 463), puis ré-import.
- 17 h 04 : 463 PARTIEL IMPORTÉ + ACTIVÉ (cours, fiche, exercice 1). ARRÊT pour aujourd'hui. Demain : finir les exercices 2–12 de 463 (reprendre le brouillon 2–8 avec vérification complète), puis republier (publier_lot.ps1 mpsi 463).
- 18 h 23 : propriétaire : « finis le chapitre avec ses 12 exercices + 2 autres agents en même temps pour les 2 autres chapitres, même règle » → 463 repris (exercices 2–12), 464 et 465 lancés (xhigh) : 3 agents. Après eux : ARRÊT, GO pour 466.
- 19 h 19 : 463 COMPLET republié (exercices 2–12, relu : ex. 9 Darboux ; 25 images d'exercices vérifiées en base).
- 19 h 49 / 19 h 50 : 464 et 465 IMPORTÉS + ACTIVÉS (relus : 464 ex. 11 Sylvester + calculs ; 465 ex. 12 Z[√2]) → 8/20 en ligne. ARRÊT : aucun agent ne tourne ; 466 sur GO.
- 19 h 52 : GO « finis les 2 derniers » (semestre 1) → 466 et 467 lancés en parallèle (xhigh). Après eux : ARRÊT, GO pour le semestre 2 (468).
- 20 h 08 : GO « lance maintenant le chapitre 11 » → 468 lancé (xhigh), à côté de 466 et 467 : 3 agents. Après eux : ARRÊT, GO pour 469.
- 20 h 40 : propriétaire : « arrête sans casser 2 et finis juste un » → 466 et 468 ARRÊTÉS proprement (aucun verrou ni processus restant, rien en base) ; on termine seulement 467 (le plus avancé).
- 09/11 ~21 h : 467 interrompu par la LIMITE D'USAGE (5 h), en début de relecture finale.
- 10/11 09 h 08 : propriétaire : « continue et finis tout le semestre 1 là où tu t'es arrêté » → 466 et 467 REPRIS (même contexte). 468 reste EN PAUSE (semestre 2). Après eux : ARRÊT, GO pour le semestre 2.
- 10/11 09 h 27 : 467 IMPORTÉ + ACTIVÉ (relu : ex. 11 Gauss-Lucas, calculs refaits ; 24 images d'exercices en base) → 9/20. 466 en cours.
- 10/11 09 h 31 : propriétaire : « fais 3 agents en même temps » → 466 (en cours) + 468 REPRIS + 469 lancé (xhigh).
- 10/11 09 h 53 : 466 IMPORTÉ + ACTIVÉ (relu : ex. 12) → SEMESTRE 1 COMPLET (10/10). 09 h 55 : 473 Dénombrement lancé (3e agent ; 470 Matrices attend la fin de 469 dont il dépend).
- 10/11 10 h 33 : 468 IMPORTÉ + ACTIVÉ (relu : ex. 10 sinus itéré) → 11/20. 10 h 35 : 472 Intégration lancé (s'appuie sur 468).
- 10/11 10 h 46 : propriétaire : « finis ces 3 et arrête-toi, attends mon GO » → terminer 469, 473, 472 (publication + activation), puis ARRÊT : aucun nouveau lancement sans GO.
- 10/11 10 h 55 : 473 IMPORTÉ + ACTIVÉ (relu : ex. 6 cartes, calculs refaits) → 12/20. Restent en cours : 469, 472 ; puis ARRÊT (GO).
- 10/11 ~11 h : 469 (en relecture finale) et 472 (exercice 10 en cours) INTERROMPUS par la LIMITE 5 h (reprise possible à 14 h). Propriétaire : « finis avec 3 agents en même temps et finis la MPSI » → à 14 h : reprendre 469 et 472 + lancer 474 ; puis enchaîner 470, 471, 475, 476, 477 en gardant 3 agents.
- 10/11 14 h 02 : 469 et 472 REPRIS après la limite ; 474 Probabilités lancé (3 agents). Suite en gardant 3 agents : 470 (après 469), 471, 475, 476, 477.
- 10/11 14 h 02 : 469 IMPORTÉ + ACTIVÉ (relu : ex. 12 Sylvester) → 13/20. 14 h 05 : 470 Matrices lancé (s'appuie sur 469).
- 10/11 14 h 37 : 472 IMPORTÉ + ACTIVÉ (calculs vérifiés : ∫⌊x²⌋, produit 4/e, moyenne 2/π) → 14/20. 14 h 40 : 475 lancé (471 attend 470).
- 10/11 15 h 36 : 474 IMPORTÉ + ACTIVÉ (relu : ex. 3 trois portes) → 15/20. 15 h 38 : 476 lancé. Restent : 471 (après 470), 477.
- 10/11 15 h 50 : 470 IMPORTÉ + ACTIVÉ (relu : ex. 3 et 5) → 16/20. 15 h 52 : 471 lancé. Reste à lancer : 477 (au prochain agent libre).
- 10/11 15 h 59 : propriétaire : « arrête le 14 et le 19 sans casser, finis juste le 18, il ne reste plus beaucoup de limite » → 471 et 476 ARRÊTÉS ; seul 475 continue. Restent après : 471, 476, 477.
- 10/11 16 h 13 : 475 IMPORTÉ + ACTIVÉ (relu : ex. 8) → 17/20. ARRÊT : aucun agent ne tourne. Restent 471 (rien d'écrit), 476 (cours + fiche écrits), 477 (pas commencé) — sur GO.
- 10/11 16 h 55 : « finis le chapitre le plus avancé si possible » → 476 REPRIS seul (exercices à écrire).
- 10/11 17 h 12 : « tu peux t'arrêter maintenant » → 476 ARRÊTÉ proprement. Aucun agent. 17/20 en ligne ; restent 471, 476, 477 sur GO.
- 10/11 19 h 08 : GO « finis la MPSI » → 476 et 471 REPRIS, 477 lancé (3 agents). Ce sont les 3 derniers chapitres.
- 10/11 19 h 24 : 476 IMPORTÉ + ACTIVÉ (vérifiés : Σ(ζ(n)−1) = 1, version alternée 1/2, réarrangement 3/2 ln 2) → 18/20. Restent 471 et 477 (en cours).
- 10/11 20 h 37 : 477 IMPORTÉ + ACTIVÉ (vérifié : points critiques ex. 4) → 19/20. Reste 471 (en cours).
- **FIN MPSI — 10/11 20 h 45 : 20/20 chapitres EN LIGNE et ACTIVÉS, 240 exercices (12 par chapitre), cours + fiche v1 partout ; vérifié en base.** Reste connu : badge « Type concours » dupliqué dans le titre (ChapitreExercices.vue, correctif front = push, sur accord).

## Reprise des schémas (17/11, consigne « termine tout et MPSI si besoin »)
- 17/11 18 h 24 : **114 Raisonnement — reprise des schémas en ligne** (MPSI 1/20). Suivant : suite.
- 17/11 18 h 29 : **460 Nombres complexes — reprise des schémas en ligne** (MPSI 2/20). Suivant : suite.
- 17/11 18 h 34 : **462 Réels et suites — reprise des schémas en ligne** (MPSI 3/20). Suivant : suite.
- 17/11 18 h 35 : 463 vérifié, déjà complet (la courbe de x² sin(1/x) et de sa dérivée est en V.5, citée par VII).
- 17/11 18 h 38 : **471 Groupe symétrique — reprise des schémas en ligne** (MPSI). Suivant : 474.
- 17/11 18 h 42 : **474 Probabilités — reprise des schémas en ligne** (MPSI). Suivant : 476.
- 17/11 18 h 46 : **476 Procédés sommatoires — reprise des schémas en ligne** (MPSI). Suivant : 467.

**REPRISE DES SCHÉMAS MPSI TERMINÉE (17/11 18 h 47)** : 20/20 chapitres revus ; ajouts en ligne dans 114, 460, 462, 471, 474, 476 (9 schémas) ; 463 et 467 déjà couverts ailleurs dans le chapitre ; 459, 461, 464, 465, 466, 468, 469, 470, 472, 473, 475, 477 : rien d’utile à ajouter (parties abstraites). Vérificateurs périmés (cherchent « nouveau-N ») dans 114, 462, 471, 474, 476 : à moderniser un jour, sans lien avec les schémas.
