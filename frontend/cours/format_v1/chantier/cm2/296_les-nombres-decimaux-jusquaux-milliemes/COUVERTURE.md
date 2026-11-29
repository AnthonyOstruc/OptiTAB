# CM2 — 296 Les nombres décimaux jusqu’aux millièmes

Sources officielles consultées le 9 novembre 2026 : [BO du 17 avril 2025](https://www.education.gouv.fr/bo/2025/Hebdo16/MENE2504620A), [annexe de mathématiques cycle 3](https://www.education.gouv.fr/sites/default/files/ensel620_annexe2-v2.pdf), partie CM2, et [exemples de réussite Éduscol CM2](https://eduscol.education.fr/document/64866/download), pages numérotées 5–7. Programme applicable au CM2 depuis la rentrée 2026. Les neuf écritures décimales de fractions usuelles sont explicitées page 7 d'Éduscol.

| Capacité | Cours | Exercices |
|---|---|---|
| Fractions décimales 10/100/1000 et relations entre unités, dixièmes, centièmes, millièmes | I | 3948 Q1, 3949, 3950 |
| Représenter une fraction décimale, y compris supérieure à une unité | I–II | 3948 Q2 : 143/100, deux carrés unités de cent cases |
| Fraction décimale ↔ entier et fraction propre ↔ décomposition par rangs ↔ virgule | II | 3949 Q1–Q3, 3948 Q2, 3967 Q1 |
| Lire les nombres de plusieurs façons, identifier chiffres et nombres de groupes complets | II | 3949 Q2–Q3 ; 3950 Q2–Q3 |
| Zéros de position indispensables et zéros finaux conservant la valeur | III | 3950 Q1, 3949 Q2, 3958 |
| Connaître les écritures 1/2, 1/4, 3/4, 3/2, 4/2, 5/2, 1/10, 1/100, 1/1000 | I, tableau de neuf faits ; fiche pour les plus usuels | 3948 Q3 pour les six fractions usuelles ; échanges et lectures pour les trois fractions décimales |
| Comparer et ordonner jusqu'à cinq nombres en écritures décimales ou mixtes | IV | 3958 : cinq nombres et deux ordres ; 3965 : podium puis record |
| Encadrer entre entiers, dixièmes et centièmes consécutifs | IV | 3966 Q1 ; 3967 Q2 |
| Intercaler sous contraintes, organiser une recherche complète | IV | 3966 Q2 : quatre millièmes pairs possibles ; 3967 Q3 : trois bornes intermédiaires |
| Comprendre une limite de précision imposée, sans prétendre que les décimaux sont discrets | IV | 3966 Q3 : impossibilité entre deux millièmes consécutifs uniquement avec au plus trois chiffres après la virgule |
| Suites de 0,1 / 0,01 / 0,001 avec franchissement de rang | V | 3954 Q1–Q3, échanges expliqués |
| Repérer/lire/placer des décimaux et fractions décimales, déterminer le pas | V | 3960 : trois échelles, lectures et placement D ; 3967 : trois zooms puis placement R |
| Partie entière et arrondi à l'entier, cas exact x,5 et franchissement de dizaine | VI | 3968 Q1–Q3 : 3,8 puis 9,499/9,500/9,501 ; 3967 Q2 |
| Distinguer exact et approché ; prendre une décision contextualisée | VI | 3965 : record ; 3966 : sachets admissibles ; 3968 : affichage d'un instrument ; 3967 : bornes du parcours |

Dix tâches distinctes : trois Découverte, trois Entraînement, trois Problème, une Synthèse ; **28 questions**. Dix identifiants existants conservés, onze variantes retirées avec raisons ; aucune création d'identifiant.

Le travail porte sur la numération, les écritures et le repérage jusqu'aux millièmes. Aucune technique opératoire détaillée sur les décimaux : celles-ci appartiennent au chapitre 299. Les suites ne sont pas des exercices d'addition posée ; elles expliquent les échanges entre rangs. Aucun arrondi n'est écrit comme une égalité avec la valeur exacte. La limite de trois chiffres est explicitement rappelée pour la question d'intercalation impossible.

Source pédagogique interne : `livre/livre-maths/livre-cm2/contenu_09_10.py`, chapitre 9. Les exemples du livre nécessitant un quatrième chiffre après la virgule ne sont pas repris dans les tâches de ce chapitre. Figures originales en TikZ, style `outils/figures_livre.py` : agrandissements successifs, tableaux des rangs, carrés-centièmes, graduations et direction des arrondis. Textes alternatifs des énoncés limités aux données et supports visibles, sans valeur à trouver.
