# 5e — refonte au niveau 3e/4e, 10 exercices par chapitre (GO du 2026-11-04, midi)

Consigne du propriétaire : « de la 5e au CP, mettre max 10 exercices, comme ça ça
devient beaucoup plus rapide ; je te laisse refaire si besoin les exercices, solutions
et schémas de zéro ; qu'il couvre tout le programme officiel et que ce soit impeccable ».
UN agent par chapitre, 5 à la fois (3 autorisés à 12 h 27, 4 à 13 h 45, 5 à 13 h 47), effort high, import dès « pret »
(`outils/publier_lot.ps1 5e <id>` PUIS `outils/retirer_exercices.py` pour supprimer en
base les exercices retirés, avec sauvegarde).

État de départ : 20 notions × 21 exercices déjà au format v1 (import du 30/10, autre
session), mais moins complètes que la 3e/4e (erreur fréquente ~17 %, schémas ~45 %).
Ré-export du 04/11 dans `chantier/5e/*/source_en_ligne/` = l'état EN LIGNE (fait foi).

## Consigne de chapitre (à lire par chaque agent)
0. **Vrais exercices de 5e** (consigne du propriétaire, 04/11) : chaque exercice est un
   exercice comme on en fait en classe de 5e en France — conforme au programme officiel
   et au niveau des manuels français de 5e, ni hors programme ni trop difficile ; complet.
   Aucune mention du brevet (titres, énoncés, cours).
Les règles de `FILE_4E.md` (« Consigne de lot ») s'appliquent, adaptées au programme
de 5e (cycle 4, attendus de fin de 5e, ajustements 2025), avec ces changements :
1. **10 exercices au maximum** (8 à 10), qui couvrent ENSEMBLE toutes les capacités
   du programme officiel du chapitre. Progression : 3 Découverte, 3 Entraînement,
   2-3 Problème, 1-2 Synthèse (PAS de « Type brevet » : il n'y a pas de brevet en 5e — consigne du propriétaire ; « Synthèse - <sujet> » = exercice complet mêlant plusieurs capacités). On GARDE en priorité les
   meilleurs exercices existants (leur `Id:` ne change pas, on peut les réécrire en
   entier) ; un exercice peut être refait de zéro (même Id, nouveau titre). On ne crée
   des `nouveau-N` que si une capacité du programme n'est couverte par aucun exercice
   existant gardé.
2. **Exercices retirés** : leurs blocs sont SUPPRIMÉS de `exercices.txt` et leurs Id
   listés dans `exercices_retires.txt` (un Id par ligne, suivi d'un commentaire
   « # titre — raison »). Le vérificateur les accepte ; l'orchestrateur les supprime
   en base après l'import (sauvegarde automatique).
3. **Corrigés complets** : méthode, étapes détaillées, résultat encadré, erreur
   fréquente / à retenir dans CHAQUE exercice ; `Solution:` courte. Titres
   « Type - Sujet ».
4. **Cours façon manuel et fiche dense** relus et corrigés (refaits si faibles) ; titres
   = intitulé de la notion. Exemples du cours différents des exercices.
5. **Figures** : style des livres partout où elles aident (cours, fiche, énoncé sans la
   réponse, corrigé complété en vert) ; anciennes figures imparfaites refaites ; jamais
   de texte sur un trait ; lisibles sur téléphone. Scratch : module
   `chantier/3e/248_*/figures/scratch.py` (copie).
6. **Calculs** vérifiés avec sympy (`verif_<id>.py`), programmes exécutés.
7. **Fin** : `verifier_notion.py --navigateur` = 0 problème ; captures téléphone
   regardées en UNE ou DEUX passes groupées (pas de boucles) ; `etat.json` =
   « pret » ; RAPPORT.md (section « Refonte 10 exercices 2026-11-04 »).
Interdits : aucune écriture en base, aucun git, seulement son dossier ; ne jamais
modifier une ligne `Id:` d'un exercice gardé ; respecter `outils/.verrous` ; fichiers
temporaires préfixés par l'id de la notion.

Modèles : les notions de 4e finies (`chantier/4e/`), même structure, au niveau 5e.

## File
| Notion | Statut |
|---|---|
| 261 Opérations et priorités | IMPORTÉ 12 h 25 (10 ex., 11 copies supprimées) |
| 262 Multiples, diviseurs et partages | IMPORTÉ 12 h 23 (10 ex., 11 doublons supprimés) |
| 263 Découvrir les nombres relatifs | IMPORTÉ 13 h 12 (11 copies supprimées) |
| 264 Additionner et soustraire des relatifs | IMPORTÉ 13 h 08 (11 copies supprimées) |
| 265 Fractions, quotients et comparaisons | IMPORTÉ 13 h 09 (11 copies supprimées) |
| 266 Additionner et soustraire des fractions | IMPORTÉ 13 h 35 (11 copies supprimées ; calculs de 4e retirés) |
| 267 Carrés et cubes | IMPORTÉ 13 h 34 (11 supprimés) |
| 268 Lettres, formules et motifs | IMPORTÉ 13 h 40 (11 copies supprimées) |
| 269 Développer, réduire et démontrer | IMPORTÉ 14 h 03 (11 copies supprimées) |
| 270 Inconnues et équations simples | IMPORTÉ 13 h 59 (11 copies supprimées) |
| 271 Proportionnalité et pourcentages | IMPORTÉ 14 h 09 (11 copies supprimées ; pas de ratio : retiré du programme 2026) |
| 272 Repérage et grandeurs en fonction d'une autre | IMPORTÉ 14 h 29 (11 copies supprimées) |
| 273 Angles et droites parallèles | IMPORTÉ 14 h 38 (11 copies supprimées) |
| 274 Construire et comprendre les triangles | IMPORTÉ 14 h 33 (11 copies supprimées) |
| 275 Symétries et demi-tour | IMPORTÉ 14 h 48 (11 copies supprimées) |
| 276 Parallélogrammes et aires | IMPORTÉ 14 h 49 (11 copies supprimées) |
| 277 Solides, disques et volumes | IMPORTÉ 15 h 12 (11 copies supprimées) |
| 278 Organiser et interpréter des données | IMPORTÉ 15 h 13 (11 retirés ; histogramme hors programme 2026) |
| 279 Hasard et probabilités | IMPORTÉ 15 h 11 (11 retirés ; événement contraire = 4e) |
| 280 Penser et programmer par blocs | IMPORTÉ 15 h 18 (11 copies supprimées) |

## Journal
- 2026-11-04 midi : GO ; ré-export ; outils `retirer_exercices.py` (suppression avec
  sauvegarde) et `exercices_retires.txt` reconnu par `verifier_notion.py`. 261 et 262 lancés.
- 12 h 23 : 262 IMPORTÉ (importer_v1 ignore désormais les Id de exercices_retires.txt) + 11 doublons supprimés ; 263 lancé.
- 12 h 25 : 261 IMPORTÉ + 11 copies supprimées. 12 h 27 : limite d'utilisation atteinte (reprise 12 h 40) : agent 263 interrompu, à reprendre. Le propriétaire autorise 3 agents.
- 12 h 41 : limite levée ; 263 repris, 264 et 265 lancés (3 agents).
- 12 h 50 : propriétaire : « en 5e il n'y a pas de brevet » → « Type brevet » remplacé par « Synthèse » (261, 262 republiés) ; consigne « vrais exercices de 5e » ajoutée ; agents 263-265 prévenus.
- 13 h 09 : 264, 265 IMPORTÉS (+ 22 copies supprimées) → 4/20 ; 266, 267 lancés (263, 266, 267).
- 13 h 12 : 263 IMPORTÉ → 5/20 ; 268 lancé (266, 267, 268).
- 13 h 35 : 266, 267 IMPORTÉS → 7/20 ; 269, 270 lancés (268, 269, 270).
- 13 h 40 : 268 IMPORTÉ → 8/20 ; 271 lancé (269, 270, 271).
- 13 h 45 : le propriétaire demande un 4e agent ; 272 lancé (269, 270, 271, 272).
- 13 h 47 : 5e agent demandé ; 273 lancé (269–273).
- 13 h 59 : 270 IMPORTÉ → 9/20 ; 274 lancé (269, 271, 272, 273, 274).
- 14 h 03 : 269 IMPORTÉ → 10/20 ; 275 lancé (271–275).
- 14 h 09 : 271 IMPORTÉ → 11/20 ; 276 lancé (272–276).
- 14 h 29 : 272 IMPORTÉ → 12/20 ; 277 lancé (273–277).
- 14 h 33 : 274 IMPORTÉ → 13/20 ; 278 lancé (273, 275, 276, 277, 278).
- 14 h 38 : 273 IMPORTÉ → 14/20 ; 279 lancé (275–279). Reste 280.
- 14 h 49 : 275, 276 IMPORTÉS → 15/20 (… 16 avec 274) ; 280 lancé. Défaut signalé par 275 : quadrillage non aligné (style `grille` sans step=1) → corrigé et republié en 4e 288 et 3e 246 (14 h 59).
- 15 h 13 : 277, 278, 279 IMPORTÉS → 19/20 ; reste 280 en cours.
- **FIN 5e — 2026-11-04, 15 h 18 : 20/20 notions, 200 exercices (10 par chapitre), tous v1, 0 mention du brevet (vérifié en base). 220 doublons supprimés (sauvegardes retirer_exercices_*.json).** Suite : 6e sur GO.

## Reprise des schémas (consigne du 17/11 : 6e → Tle, question par question)
- 17/11 10 h 39 : **261 Opérations et priorités — reprise des schémas en ligne** (5e 1/20). Suivant : 262.
- 17/11 10 h 42 : **262 Multiples, diviseurs et partages — reprise des schémas en ligne** (5e 2/20). Suivant : 263.
- 17/11 10 h 44 : **263 Découvrir les nombres relatifs — reprise des schémas en ligne** (5e 3/20). Suivant : 264.
- 17/11 10 h 50 : **264 Additionner et soustraire des relatifs — reprise des schémas en ligne** (5e 4/20). Suivant : 265.
- 17/11 10 h 54 : **265 Fractions, quotients et comparaisons — reprise des schémas en ligne** (5e 5/20). Suivant : 266.
- 17/11 10 h 57 : **266 Additionner et soustraire des fractions — reprise des schémas en ligne** (5e 6/20). Suivant : 267.
- 17/11 11 h 00 : **267 Carrés et cubes — reprise des schémas en ligne** (5e 7/20). Suivant : 268.
- 17/11 12 h 14 : **268 Lettres, formules et motifs — reprise des schémas en ligne** (5e 8/20). Suivant : 269.
- 17/11 12 h 19 : **269 Développer, réduire et démontrer — reprise des schémas en ligne** (5e 9/20). Suivant : 270.
- 17/11 12 h 23 : **270 Inconnues et équations simples — reprise des schémas en ligne** (5e 10/20). Suivant : 271.
- 17/11 12 h 27 : **271 Proportionnalité et pourcentages — reprise des schémas en ligne** (5e 11/20). Suivant : 272.
- 17/11 12 h 31 : **272 Repérage et grandeurs en fonction d'une autre — reprise des schémas en ligne** (5e 12/20). Suivant : 273.
- 17/11 12 h 33 : **273 Angles et droites parallèles — reprise des schémas en ligne** (5e 13/20). Suivant : 274.
- 17/11 12 h 35 : **274 Construire et comprendre les triangles — reprise des schémas en ligne** (5e 14/20). Suivant : 275.
- 17/11 12 h 36 : **275 Symétries et demi-tour — reprise des schémas en ligne** (5e 15/20). Suivant : 276.
- 17/11 12 h 36 : **276 Parallélogrammes et aires — reprise des schémas en ligne** (5e 16/20). Suivant : 277.
- 17/11 12 h 38 : **277 Solides, disques et volumes — reprise des schémas en ligne** (5e 17/20). Suivant : 278.
- 17/11 12 h 41 : **278 Organiser et interpréter des données — reprise des schémas en ligne** (5e 18/20). Suivant : 279.
- 17/11 12 h 43 : **279 Hasard et probabilités — reprise des schémas en ligne** (5e 19/20). Suivant : 280.
- 17/11 12 h 43 : **280 Penser et programmer par blocs — reprise des schémas en ligne** (5e 20/20). Suivant : 4e.

**REPRISE DES SCHÉMAS DE LA 5e TERMINÉE (17/11 12 h 43)** : 20/20 chapitres vérifiés question par question ; schémas ajoutés et mis en ligne dans 261 à 272, 276 et 278 ; 273, 274, 275, 277, 279 et 280 étaient déjà complets.

## Transition texte → images (consigne du 29-30/11 : plus d'images, moins de texte ; 10 exercices max)
- 30/11 17 h 24 : 261 Opérations et priorités : transition faite (5e 1/20), corrigés réécrits ; 0,63 image/question ; 294 car./question ; 32 figures ; cours 6 907 car. Suivant : 262.
- 30/11 17 h 41 : 262 Multiples, diviseurs et partages : transition faite (5e 2/20), corrigés réécrits ; 0,73 image/question ; 311 car./question ; 33 figures ; cours 6 125 car. Suivant : 263.
- 30/11 18 h 36 : 263 Découvrir les nombres relatifs : transition faite (5e 3/20), corrigés réécrits ; 0,64 image/question ; 261 car./question ; 26 figures ; cours 5 732 car. Suivant : 264.
- 30/11 18 h 49 : 264 Additionner et soustraire des relatifs : transition faite (5e 4/20), corrigés réécrits ; 0,61 image/question ; 256 car./question ; 28 figures ; cours 5 249 car. Suivant : 265.
- 30/11 18 h 59 : 265 Fractions, quotients et comparaisons : transition faite (5e 5/20), corrigés réécrits ; 0,60 image/question ; 250 car./question ; 23 figures ; cours 5 141 car. Suivant : 266.
- 30/11 19 h 08 : 266 Additionner et soustraire des fractions : transition faite (5e 6/20), corrigés réécrits ; 0,55 image/question ; 233 car./question ; 22 figures ; cours 7 478 car. Suivant : 267.
- 30/11 19 h 20 : 267 Carrés et cubes : transition faite (5e 7/20), corrigés réécrits ; 0,55 image/question ; 234 car./question ; 26 figures ; cours 7 451 car. Suivant : 268.
- 30/11 19 h 36 : 268 Lettres, formules et motifs : transition faite (5e 8/20), corrigés réécrits ; 0,70 image/question ; 245 car./question ; 30 figures ; cours 7 749 car. Suivant : 269.
- 30/11 19 h 50 : 269 Développer, réduire et démontrer : transition faite (5e 9/20), corrigés réécrits ; 0,72 image/question ; 239 car./question ; 35 figures ; cours 7 647 car. Suivant : 270.
- 30/11 19 h 59 : 270 Inconnues et équations simples : transition faite (5e 10/20), corrigés réécrits ; 0,70 image/question ; 218 car./question ; 27 figures ; cours 7 741 car. Arrêt du soir (consigne du propriétaire). Suivant : 271.
- 01/12 8 h 28 : 271 Proportionnalité et pourcentages : transition faite (5e 11/20), corrigés réécrits ; 0,63 image/question ; 232 car./question ; 24 figures ; cours 7 597 car. Suivant : 272.
- 01/12 8 h 41 : 272 Repérage et grandeurs en fonction d'une autre : transition faite (5e 12/20), corrigés réécrits ; 0,63 image/question ; 247 car./question ; 31 figures ; cours 7 867 car. Suivant : 273.
- 01/12 8 h 54 : 273 Angles et droites parallèles : transition faite (5e 13/20), corrigés réécrits ; 0,64 image/question ; 256 car./question ; 22 figures ; cours 7 857 car. Suivant : 274.
- 01/12 9 h 04 : 274 Construire et comprendre les triangles : transition faite (5e 14/20), corrigés réécrits ; 0,53 image/question ; 235 car./question ; 11 figures ; cours 6 097 car. (13 303 avant). Suivant : 275.
- 01/12 09 h 14 : 275 Symétries et demi-tour : transition faite (5e 15/20), corrigés réécrits ; 0,53 image/question ; 268 car./question ; 16 figures ; cours 5 880 car. (9 870 avant). Suivant : 276.
- 01/12 09 h 23 : 276 Parallélogrammes et aires : transition faite (5e 16/20), corrigés réécrits ; 0,53 image/question ; 231 car./question ; 14 figures ; cours 5 939 car. (≈ 11 200 avant). Suivant : 277.
- 01/12 09 h 39 : 277 Solides, disques et volumes : transition faite (5e 17/20), corrigés réécrits ; 0,58 image/question ; 257 car./question ; 17 figures ; cours 5 641 car. (10 472 avant). Suivant : 278.
- 01/12 09 h 52 : 278 Organiser et interpréter des données : transition faite (5e 18/20), corrigés réécrits ; 0,54 image/question ; 255 car./question ; 22 figures ; cours 6 580 car. (11 244 avant). Suivant : 279.
- 01/12 10 h 04 : 279 Hasard et probabilités : transition faite (5e 19/20), corrigés réécrits ; 0,56 image/question ; 258 car./question ; 24 figures ; cours 5 825 car. (9 828 avant). Suivant : 280.
- 01/12 10 h 09 : 280 Penser et programmer par blocs : transition faite (5e 20/20), corrigés réécrits ; 0,57 image/question ; 260 car./question ; 5 figures ; cours 7 819 car. (8 026 avant). **5e TERMINÉE (20/20).** Suivant : 6e, 129.
