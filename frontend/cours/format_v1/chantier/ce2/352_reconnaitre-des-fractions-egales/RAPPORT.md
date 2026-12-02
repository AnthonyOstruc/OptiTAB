# 352 — Reconnaître des fractions égales

## Refonte du 15 novembre 2026

Agent principal seul après publication vérifiée de 351. Source initiale sauvegardée avant conversion unique. Cours 353, fiche 291, neuf identifiants 4779–4787 et 27 questions réécrits ; aucun ajout ni retrait.

Programme officiel relu : fractions au plus égales à 1, dénominateurs au plus égaux à 12. Justification par recoupage ou regroupement, numérateurs à compléter, unité entière et même graduation. Les tâches redondantes sont remplacées par des objectifs distincts. L’ancienne phrase générale sur la comparaison de fractions de touts de même taille est précisée : les nombres fractionnaires peuvent être égaux avec des portions physiques de tailles différentes ; c’est la comparaison des longueurs réelles qui demande la même unité physique.

23 figures natives. Première compilation 22/23 : légende de l’exemple des bandes différentes refusée car trop large. Géométrie et titres compactés, légende raccourcie en deux lignes, fractions gardées assez grandes et textes éloignés des traits. Recompilation complète en cours. Le contrôle mathématique a aussi détecté des commandes de fractions privées de leur antislash lors de la rédaction initiale : 7 dans le cours, 3 dans la fiche et 87 dans les exercices réparées, avec sauvegarde locale. Ne pas rejouer `352_reparer_latex.py`, ni le rédacteur initial. Les fichiers finaux font foi.

`verif_352.py` : **1 402 contrôles réussis**, 49 égalités des textes, 17 des figures et deux numérateurs cherchés. Toutes les fractions sont recalculées exactement, partages et positions des rectangles contrôlés, proportions et coloriages reconstitués, points alignés et unités physiques vérifiés. Relecture des images, du navigateur et des captures téléphone à terminer ; sauvegarde/simulation avant publication ensuite. Chapitre non publié.

## Validation finale avant publication

Recompilation complète après finitions : **23/23 sans échec**, trois planches finales regardées. Les quelques figures de 902 à 923 px sont lisibles sur téléphone ; la figure initialement trop large est corrigée. Les inconnues ne sont pas complétées dans les énoncés ; résultats, coloriages à faire et points à placer sont complétés en vert dans les corrigés.

Format et navigateur **OK** après réparation des commandes de fractions. **58 vues téléphone 390 px et ordinateur 1 280 px : aucun problème détecté**. Relecture visuelle du cours entier en deux parties, de la fiche, des neuf énoncés et des neuf corrigés détaillés (parties découpées des exercices 3, 4 et 9 incluses), des solutions 1 et 9. Fractions, titres et unités lisibles, espaces suffisants, aucun chevauchement ou texte sur un trait observé. La graduation et les portions de bandes correspondent aux valeurs vérifiées.

État prêt. Sauvegarde intégrale et simulation à relire avant toute écriture en production.


### Publication vérifiée — 352

Mis en ligne et relu le 2026-11-15 à 14 h 58 (Paris). 1 cours, 1 fiche(s), 9 exercices ; 23 figures distinctes à 23 emplacements. **132 contrôles de relecture en production réussis** : titres, textes, énoncé affiché, dimensions, textes alternatifs et empreintes des images du stockage conformes aux fichiers validés.

Sauvegarde intégrale avant écriture : `352_integrale_avant_publication_20261115-145721.json` dans `sauvegardes/`. Sauvegarde automatique de l'import : voir `etat.json`. Retrait de 0 variantes, avec sauvegarde dans `format_v1/sauvegardes/`. Cascade simulée : {}. Journaux : `352_simulation.log`, `352_publication.log`, `352_retrait.log`, `352_relecture_publication.log` et JSON de preuve.

## Refonte niveau 6e et schémas partout — 18/11 13 h 28
Refonte niveau 6e : cours 14 220 car. (9 schémas, parties VI et VII ajoutées), fiche 4 schémas, 9 questions 4 avec schéma + 2 schémas de plus (4782 Q2, 4783 Q3), corrigé moyen 3 063 car., À retenir partout ; verif 1 798 contrôles ; 4787 Q4 passé à deux quarts/quatre huitièmes (étiquettes dégagées).

## Transition texte → images (02/12)

- 18 figures ajoutées : 4 pour le cours (recouper des cinquièmes, regrouper des douzièmes, méthode, même numérateur), 14 dans les corrigés (résultat en vert).
- Cours ramené de 14 957 à 3 085 caractères, 12 images ; l'image des moitiés (réponse de l'exercice 4782) n'est plus dans le cours.
- Fiche 945 caractères, 5 images : les exemples qui reprenaient les exercices 4779, 4784 et 4787 sont remplacés.
- Corrigés réécrits : méthode, étape, résultat, erreur fréquente à chaque question ; un « À retenir » par exercice ; 220 caractères par question.
- Vérification d'origine 1 812 contrôles (89 égalités des textes, 53 des figures, partages et coloriages) + transition 251 : TOUT EST JUSTE ; MathJax 94 formules, 0 erreur.
- Importé en production le 02/12 à 00 h 55.
