# CM2 — 291 Les grands nombres entiers

Référence vérifiée le 9 novembre 2026 : [BO n°16 du 17 avril 2025, arrêté du 10 avril 2025](https://www.education.gouv.fr/bo/2025/Hebdo16/MENE2504620A), [programme officiel, page 9, rubrique CM2 / nombres entiers](https://www.education.gouv.fr/sites/default/files/ensel620_annexe2-v2.pdf). Entrée en application en CM2 : rentrée 2026.

Le chapitre couvre la numération des entiers jusqu'à **999 999 999**, sans étendre le champ au milliard. Les objectifs concernant multiples et diviseurs relèvent de la notion suivante, **292**, laissée intacte. Cette distinction évite de confondre la couverture d'une notion avec celle de toute la rubrique « nombres entiers » du BO.

| Compétence de numération | Cours | Exercices |
|---|---|---|
| Relations entre unités, base dix, échanges entre rangs | II–III, figure d'équivalences | 3844, 3845, 3856 |
| Lire et écrire jusqu'à neuf chiffres, classes nulles, suite orale et écrite | I, V | 3843, 3844, 3861, 3860 |
| Valeur d'un chiffre selon sa position ; chiffre / nombre de groupes | II | 3844, 3856, 3860 |
| Passer des chiffres aux lettres, classes, décompositions par rangs et par groupes | I–III | 3843, 3845, 3857, 3860 |
| Comparer avec =, < et > et justifier | IV | 3846, 3861 |
| Ordonner dans les deux sens | IV | 3846, 3860 |
| Encadrer à des rangs différents | V | 3854, 3860 |
| Intercaler un entier et vérifier les contraintes ; cas impossible | V | 3854, 3860 |
| Lire une demi-droite et déterminer le pas | VI | 3848, 3860 |
| Placer un point correspondant à un nombre | VI | 3848, 3860 |

Progression : **3 Découverte, 3 Entraînement, 3 Problème, 1 Synthèse**. Dix démarches distinctes, 34 questions numérotées, toutes corrigées avec méthode, étapes et résultat ; un avertissement pédagogique par exercice. Pas de nouveau-N, dix identifiants existants conservés ; onze variantes retirées, documentées dans `exercices_retires.txt`.

Repère annuel du BO : pendant les deux premières périodes, les nombres travaillés restent ceux du CM1 (six chiffres au plus). Ce chapitre est une ressource annuelle, et non une prescription de tout enseigner en début d'année : la première lecture peut se concentrer sur les rappels et les petites graduations, puis être reprise à partir de la période 3 pour les millions. Le traitement anticipé des millions n'est pas imposé aux élèves.

Sources pédagogiques internes adaptées : `livre/livre-maths/livre-cm2/contenu_01_03.py`, chapitre 1 ; modèles de structure `chantier/5e/261_operations-et-priorites` et `262_multiples-diviseurs-et-partages`. Rédaction des situations et des corrigés pour le site ; toutes les figures actives sont nouvelles (style `outils/figures_livre.py`).

Contrôles : `verif_291.py` vérifie les données en calcul exact, les rangs, les classes, les regroupements, les ordres, les encadrements, les contraintes des cartes (toutes les permutations), les valeurs et coordonnées des figures, et les égalités numériques des textes finaux.
