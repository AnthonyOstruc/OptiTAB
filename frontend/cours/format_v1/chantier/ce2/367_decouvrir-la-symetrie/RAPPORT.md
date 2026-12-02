# 367 — Découvrir la symétrie

## Création au format v1 et refonte niveau 6e — 19/11

Chapitre jusque-là en ligne sans dossier de chantier (seulement source_en_ligne). Source sauvegardée dans sauvegardes/367_source_initiale avant tout travail.

Réécriture complète : cours 368 (axe de symétrie, pliage et calque, rectangle et carré, figures à un seul axe ou sans axe, compléter sur quadrillage autour d’un axe vertical ou horizontal, contrôles et corrections), fiche 306, exercices 4914 à 4922 conservés (mêmes identifiants, mêmes titres, même ordre) et réécrits en quatre questions chacun, avec méthode, étapes, résultat, points clés, erreur fréquente et « À retenir ».

43 figures natives (figures/figures.py) : quadrillages, axes en orange, figures de départ en bleu, symétriques en vert calculés, plis qui ne sont pas des axes en rouge avec la figure repliée. Les anciennes images en ligne sont remplacées.

Vérification indépendante verif_367.py : symétriques recalculés en fractions exactes (même ligne ou même colonne, même distance, de l’autre côté), axes qui superposent la figure, plis non-axes qui ne la superposent pas, données des énoncés recalculées.

## Refonte niveau 6e et schémas partout — 19/11 08 h 21
Création au format v1 et réécriture complète : cours 14 083 car. (9 figures), fiche 4 figures, 9 exercices de 4 questions (Id conservés), 43 figures natives calculées, corrigé moyen 3 093 car. ; verif_367 : 430 contrôles (44 symétriques recalculés, 32 axes, 6 plis non-axes).

## Transition texte → images (02/12)
- 21 figures nouvelles : 9 dans le cours (axe et pli, tester un pli, lettres T, E, L et leurs axes, reporter un point, compter les carreaux, papier calque, vérifier un symétrique, trois pièges, objets de la vie) et 12 dans les corrigés.
- Images du cours et de la fiche qui reprenaient un exercice avec sa réponse retirées : cours_rect_carre et fiche_axes (4914, 4915), cours_non_axe (4914), cours_triangle et cours_maison (4921), cours_erreur et fiche_erreur (4922), cours_compter (4917). Phrase « des côtés égaux ne suffisent pas » retirée du cours (réponse de 4920).
- Axes des lettres cherchés indépendamment parmi tous les plis (verif_transition_367) : T un axe vertical, E un axe horizontal, L aucun.
- Cours 3 150 caractères, 12 images ; fiche 662 caractères, 5 images ; 0,92 image par question ; 223 caractères par question.
- Contrôles : verif_367_origine 462 justes, verif_transition_367 255 justes ; TOUT EST JUSTE.
- Publié le 02/12 à 08:52 (formules testées dans MathJax).
