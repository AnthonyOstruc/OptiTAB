# Rapport : notion 434, Titrages pH-métriques et conductimétriques (Terminale, physique-chimie)

## État
Prêt (agent-pc-434, 2026-11-11). Chapitre écrit de zéro (les fichiers en ligne ne contenaient que « En préparation »).
- `verifier_notion.py --navigateur` : OK, 0 problème.
- `verif_434.py` (sympy) : **258 contrôles**, « TOUT EST JUSTE ».
- Figures : 30 fichiers, 32 emplacements ; contrôle des chevauchements : 0 erreur, 0 avertissement.

## Texte
- **Cours 435** (« Titrages pH-métriques et conductimétriques »), à partir du chapitre 3 du livre de Terminale, réécrit pour le site et le téléphone :
  I. Solution commerciale (titre massique, densité, $c = t\,d\,\rho_\text{eau}/M$ démontrée, dilution, sécurité) ;
  II. Principe d’un titrage (réaction support, équivalence, relation à l’équivalence démontrée par l’avancement, « E » ≠ « éq ») ;
  III. Composition du système avant et après l’équivalence, avec le programme Python (exécuté) et sa courbe ;
  IV. Suivi pH-métrique (protocole, allure, pH à l’équivalence selon les espèces, tangentes parallèles, dérivée, indicateur coloré, demi-équivalence en renvoi) ;
  V. Suivi conductimétrique (rappel Kohlrausch + tableau des λ, protocole, rôle de l’eau ajoutée, intersection des droites, justification des pentes : HCl/soude et acide éthanoïque/soude, précipitation) ;
  VI. Exploiter un titrage (chaîne de calcul, incertitude-type composée avec formule fournie, comparaison $z \le 2$), « À retenir ».
- **Fiche 373** : formules encadrées, méthodes, 2 figures, 5 erreurs classiques.
- **Découpage respecté** : Kohlrausch, conductivité, étalonnage → rappel seulement (chapitre 433) ; réactions acide-base → chapitre 432 ; Ka, pKa, force des acides → renvois au chapitre 440 (la réaction de l’acide éthanoïque avec la soude est dite totale « ce que justifiera le chapitre 440 » ; demi-équivalence en remarque).
- Notations : relation à l’équivalence écrite avec « titrée / titrante » (pas de confusion A/B quand on titre une base par un acide) ; indices A/B réservés à « acide / base » dans les exemples.

## Couverture du programme (BO 2019, partie « Constitution et transformations de la matière », 1.C)
| Capacité exigible | Cours | Exercices |
|---|---|---|
| Réaliser une solution de concentration donnée à partir d’une solution de titre massique et de densité fournis | I | 1, 11 (q1-2), 12 (q5) |
| Établir la composition du système après ajout d’un volume de solution titrante (transformation totale) | III | 4, 6 (q6) |
| Exploiter un titrage pour déterminer une quantité de matière, une concentration ou une masse | II, VI | 2, 3, 5, 6, 8, 9, 10, 11, 12 |
| Justifier qualitativement l’évolution de la pente (suivi conductimétrique) avec les λ | V | 6, 8, 10, 12 |
| Mettre en œuvre le suivi pH-métrique d’un titrage acide-base | IV.1 | 7, 3, 5, 9, 11 |
| Mettre en œuvre le suivi conductimétrique d’un titrage | V.1 | 6 (q1), 8, 10, 12 |
| Capacité numérique : représenter l’évolution des quantités de matière (Python) | III | 4 (programme à compléter, exécuté) |
| Justifier le choix d’un indicateur coloré (programme 2.B, lié aux titrages) | IV.4 | 3, 5, 12 |
| Capacités expérimentales : préparer une solution par dilution (verrerie), mettre en œuvre le protocole d’un titrage, sécurité | I, IV.1, V.1 | 1, 7, 11 |
| Mesure et incertitudes : incertitude-type composée (formule fournie), écriture du résultat, comparaison à une référence | VI | 7, 11 (et cs dans tous les corrigés) |
| Notations : distinguer équivalence et équilibre | II | 2 (q4), corrigés |

## Les 12 exercices (tous `nouveau-N`, titres « Type - Sujet »)
1. Découverte - Préparer une solution diluée d’acide chlorhydrique : titre massique, densité, $c_0$, facteur de dilution, verrerie, sécurité (figure de dilution complétée en vert).
2. Découverte - Exploiter la relation à l’équivalence : trois titrages, dont un avec coefficient 2 (carbonate), masse, erreur de l’élève qui oublie le coefficient.
3. Découverte - Lire une courbe de titrage pH-métrique : tangentes parallèles (figure + corrigé), $c_\mathrm{A}$, cohérence du pH initial, choix du BBT.
4. Entraînement - Composition du système et programme Python : tableau d’avancement avant/après l’équivalence, programme à compléter puis exécuté, palier des ions éthanoate (courbes du programme dans le corrigé).
5. Entraînement - Titrer un vinaigre : dérivée et indicateur coloré : pH et dérivée (document), dilution, pourcentage d’acidité, phénolphtaléine (figure des zones de virage).
6. Entraînement - Interpréter les pentes d’une courbe conductimétrique : rôle de l’eau, bilan des ions, rapport des pentes, $c_\mathrm{B}$, vérification de $\sigma_0$ par la loi de Kohlrausch.
7. Entraînement - Mettre en œuvre un titrage et évaluer l’incertitude : schéma à légender (numéros, corrigé en vert), verrerie, rinçage, ajouts resserrés, incertitude-type composée, $z$.
8. Problème - Les ions chlorure d’un sérum physiologique : titrage par précipitation (pourquoi pas la pH-métrie), pentes, concentration en masse, conformité.
9. Problème - La masse d’aspirine d’un comprimé : courbe + tableau de mesures, quotients $\Delta\mathrm{pH}/\Delta V$ calculés à la main (diagramme en barres dans le corrigé), masse, réaction parasite à chaud.
10. Problème - Un vinaigre frelaté ? : mélange d’acides, trois portions de courbe, deux équivalences, concentrations, conclusion.
11. Type bac - Contrôle qualité d’un déboucheur (modèle : sujet 2026 jour 1, Q11 à Q15) : concentration attendue, verrerie de dilution, définition de l’équivalence, tangentes, titre massique avec initiative, incertitude et $z$.
12. Type bac - L’ammoniac d’un produit d’entretien : conductivité initiale, pentes, $V_\mathrm{E}$, titre massique avec initiative, $\mathrm{pH_E} \lt 7$ et choix du rouge de méthyle.

Progression 3 + 4 + 3 + 2 ; chaque corrigé : méthode (et pourquoi), étapes, résultat encadré avec unité et chiffres significatifs, « Attention » ou « À retenir ».

## Figures (30 fichiers, `figures/figures.py`, style des livres)
- Cours (9) : dilution en 3 étapes, montage pH-métrique, quantités de matière (sortie du programme), comparaison acide fort / acide faible, tangentes parallèles ($T_1$, $T_2$, $D$, $E$), pH et dérivée superposés, zones de virage sur la courbe, montage conductimétrique, courbe conductimétrique (deux droites). Fiche : 2 de ces figures.
- Exercices (21) : énoncé sans la réponse et corrigé complété en vert pour les exercices 3, 5, 6, 7, 8, 9, 10, 11, 12 ; corrigé seul pour 1 et 4 ; figure supplémentaire (indicateurs) pour le 5.
- **Toutes les courbes sont calculées** (`figures/chimie_434.py`) : pH par électroneutralité exacte (acides/bases forts et faibles, autoprotolyse), conductivité par la loi de Kohlrausch avec la dilution. Les concentrations « vraies » des titrages conductimétriques sont réglées pour que l’intersection des droites (dilution comprise) tombe sur la valeur lue dans le corrigé ; `verif_434.py` recalcule ces lectures à partir des points tracés.
- Verrerie reprise de `pc-livre.sty`, convertie en macros tracées dans des `scope` (voir pièges) ; écrans des appareils clairs à chiffres foncés.

## Contrôles
- `verif_434.py` : 258 contrôles (calculs exacts, arrondis, valeurs cherchées dans les textes, lectures sur les courbes, tableau de l’exercice 9 = modèle, programmes Python du cours et de l’exercice 4 extraits des textes et exécutés, 12 exercices, progression, une question = une partie de corrigé = un résultat).
- `verifier_notion.py --navigateur` : OK.
- Captures téléphone (390 px) regardées une à une : cours (10 vues), fiche (2), énoncé ET corrigé des 12 exercices. Un audit Chrome complémentaire (script temporaire, supprimé) a listé chaque formule réduite ou défilante et chaque ponctuation rejetée seule en début de ligne : toutes corrigées (formules découpées en `aligned`, équations chimiques en formule centrée, formules d’incertitude écrites au carré sur deux lignes, plages « 6,0 à 7,6 » au lieu de « 6,0–7,6 »). Reste une seule formule à 89 % (équation chimique dans une sous-liste de la fiche), lisible.
- Figures des corrigés sorties des encadrés d’étape (pleine largeur sur téléphone) ; légendes des figures passées en 9,5 pt ; figure de dilution resserrée.

## Relecture finale (comme un élève qui découvre)
Faite sur les captures et les fichiers : progression du cours (situation → définition → loi → méthode → exemple → erreur fréquente), aucune grandeur non définie, unités partout, chiffres significatifs justifiés. Corrections issues de la relecture : formulation de l’équivalence (« réactif limitant »), phrase des unités de l’exercice 2, remarque sur la densité (exercice 11), arrondi du pourcentage d’acidité (exercice 5 : 5,95 %, soit 6 % à l’unité), explication des deux premiers points de l’exercice 12, valeur affichée par `print(nHO[30])` vérifiée par exécution (exercice 4).

## Pièges rencontrés (pour les autres agents de chimie)
- **« pics » TikZ et contrôle des chevauchements** : la version « sans texte » du compilateur rend transparents les remplissages des `\pic` (ils sont traités comme des nœuds). Résultat : faux positifs (tige de potence, écrans). Solution : macros `\pcbecher[...]` etc. tracées dans un `\begin{scope}[shift=...]` (voir `pic()` dans `figures.py`), réutilisables telles quelles.
- **Texte blanc sur aplat foncé** (écran d’afficheur) : refusé par le contrôle ; écran clair et chiffres foncés à la place.
- **Code Python sur téléphone** : lignes de 36 caractères au plus (au-delà, `controle_apercu` signale des éléments trop larges) ; variables courtes, commentaires brefs, explications des variables dans le texte.
- Dans les chaînes Python non brutes, `\f` de `\fontsize` devient un saut de page : toujours `r"…"`.
- Une figure placée DANS un encadré `::: etape` est rétrécie sur téléphone : la mettre juste après l’encadré.
- Conductimétrie avec 200 mL d’eau : la dilution résiduelle décale l’intersection des droites d’environ 1 % ; c’est la lecture qui fait foi dans les corrigés.

## Remarques pour le coordinateur
- À regarder en priorité : corrigés des exercices 9 (quotients et diagramme), 10 (mélange, trois droites), 11 et 12 (Type bac).
- Le choix d’un indicateur coloré (capacité du chapitre 440) est traité ici, dans le cadre des titrages ; le chapitre 440 pourra y renvoyer.
- Aucune écriture en base, aucun import, aucun git ; fichiers temporaires supprimés.

## Complément du 2026-11-12
- 7 questions sans étape complétées (couples mis en jeu, condition d’un titrage, ordre des réactions) : controle_pedagogie conforme (114 étapes) ; verif_434 juste ; affichage vérifié.
