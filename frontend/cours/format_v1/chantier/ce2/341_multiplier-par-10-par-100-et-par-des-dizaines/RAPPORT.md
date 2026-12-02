# 341 — Multiplier par 10, par 100 et par des dizaines

## Refonte du 14 novembre 2026

Agent principal seul, après publication vérifiée de 340. Source sauvegardée avant conversion unique ; encadré objectifs de l’ancienne conversion remplacé par un cours entièrement réécrit et correctement fermé. Cours 342, fiche 280 et neuf exercices 4680–4688 conservés ; 27 questions avec méthode, étapes complètes, résultat et erreur fréquente. Aucun retrait ni création d’identifiant.

Le sens précède l’écriture : chaque unité devient une dizaine ou une centaine ; les chiffres changent de rang et gardent leur ordre ; anciens zéros et nouveaux rangs vides sont distingués. Zéro et borne 10 000 explicitement traités. Pour les dizaines, compter le nombre de dizaines avant de donner les unités. Retrouver un facteur, s’appuyer sur les tables, distinguer addition et multiplication, résoudre deux problèmes et réparer une erreur sur 305 × 10. Les blocs identiques des anciens exercices sont remplacés par des objectifs variés. Les fichiers finaux priment sur le script historique, notamment le passage à 10 000, la formulation des rangs à chercher et la correction en dizaines de l’exercice 4683.

25 figures natives générées : cubes unité, barres dont les dix cases gardent l’aire de l’unité de départ, plaque de cent cases, tableaux de rangs avec déplacements de un ou deux rangs, groupes de dizaines, conversions et paquets. Dans l’énoncé inverse, le nombre de départ est inconnu et seul le résultat cible est donné. Le brouillon erroné est réellement 3 005 ; le corrigé est 3 050. Résultats et déplacements verts dans les corrigés.

Compilation : **25/25 figures produites sans échec**, trois planches complètes regardées. `verif_341.py` : **1 115 contrôles réussis**, dont **71 égalités numériques extraites**. Contrôle des chiffres et positions réellement dessinés, des déplacements, des zéros, des aires du matériel, des dix ou cent cases, de chaque groupe et de son contenu, de la conversion dizaines/centaines, du champ numérique, des identifiants et des sauvegardes de source. Les égalités à trou sont distinguées des égalités complètes pour ne pas tester une portion de formule comme une égalité entière. Relecture téléphone et navigateur en cours ; chapitre non publié.

## Validation finale avant publication

Format et navigateur : **aucun problème** ; capture complète des **58 vues téléphone et ordinateur**. Relecture manuelle des trois parties du cours, de la fiche, des neuf énoncés, des neuf corrigés détaillés et des solutions du premier et du dernier exercice. Les longues captures des corrigés 4682 et 4683 sont découpées pour la lecture. Aucun chevauchement ni figure coupée observé ; chiffres lisibles, flèches séparées des chiffres, objets et boîtes distincts, zéros et légendes bien placés.

Dernière précision pédagogique dans 4683 et 4687 : l’égalité de table est séparée de la phrase disant le nombre de dizaines (« 6 × 3 = 18 : on obtient 18 dizaines »), pour ne pas confondre le calcul de la table et son unité de numération. Nouvelle vérification du format et captures ciblées des trois onglets des deux exercices sur téléphone et ordinateur : aucun problème. Relecture des captures corrigées. Contrôles numériques inchangés : 1 115, dont 71 égalités extraites. Chapitre prêt pour sauvegarde intégrale, simulation et publication vérifiée.


### Publication vérifiée — 341

Mis en ligne et relu le 2026-11-14 à 11 h 03 (Paris). 1 cours, 1 fiche(s), 9 exercices ; 25 figures distinctes à 25 emplacements. **138 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `341_integrale_avant_publication_20261114-105738.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 0 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {}. Journaux : `341_simulation.log`, `341_publication.log`, `341_retrait.log`, `341_relecture_publication.log` et JSON de preuve.

## Refonte niveau 6e et schémas partout — 18/11 11 h 15
Cours 4 059 → 14 111 car. : prérequis, nouvelles parties V (problèmes) et VI (réflexes de calcul mental), une méthode/exemple/attention par partie ; 9 schémas de cours (4 ajoutés : × 10 contre + 10, chaîne table → dizaines → unités, paquets, zéro intérieur). Fiche : 3 schémas (2 ajoutés). Exercices : question 4 dans les 9 (avec schéma), 7 schémas ajoutés dans d'autres questions (Q1/Q3), point + erreur fréquente par question, « À retenir » partout ; corrigé moyen 1 168 → 3 058 car. 22 schémas ajoutés au total (47). verif_341 : 1 274 contrôles, 105 calculs extraits ; controle_pedagogie conforme ; aperçu sans problème.

## 01/12 — Transition texte → images (CE2 9/36), en ligne à 23 h 45

- Corrigés des 9 exercices réécrits en entier (transition_341.py, ETAPES) : une méthode, une étape, un résultat et une erreur fréquente à chacune des 36 questions ; un « À retenir » par exercice.
- 10 figures nouvelles : 3 dans le cours (63 × 10 au tableau, boîtes de cent, 6 fois 4 dizaines), 7 dans les corrigés (chiffres de 427, zéro intérieur de 406, dizaines de 30-70-40, 47 × 100, 8 fois 7 dizaines, une boîte de moins, valeur du 5).
- Cours réécrit (→ 3 190 car., 12 figures) ; fiche raccourcie à 1 157 car., cinq images.
- Mesures : 0,92 image/question, 176 car./question, 100 % d'énoncés illustrés.
- Contrôles : verif_341.py = verif_341_origine.py (1 317, 106 calculs extraits, tous dans le champ CE2) + verif_transition_341.py (238) ; aucun exercice retiré.
