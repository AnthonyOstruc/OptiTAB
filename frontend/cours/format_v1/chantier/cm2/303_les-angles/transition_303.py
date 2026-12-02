# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 303 (CM2, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le CM2 avait déjà 10 exercices : aucun retrait.
# verif_303_origine : égalités des textes, ouvertures dessinées recalculées, reports, pliage, une méthode et un
# résultat par question, correspondance des images.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}

ETAPES[4095] = r"""
## Question 1 : Repérer le point commun

::: methode
Le sommet est le point d'où partent les deux côtés.
:::

::: etape
Les deux demi-droites partent de B : l'une passe par A, l'autre par C.
:::

::: resultat
Sommet B ; côtés : de B vers A et de B vers C.
:::

::: attention Erreur fréquente
Prendre A ou C pour le sommet : ce sont des points des côtés.
:::

## Question 2 : Écrire les noms

::: methode
Trois lettres, le sommet au milieu, sous un chapeau.
:::

::: etape
On part d'un côté, on passe par B, on finit sur l'autre côté.
:::

[IMAGE_2]

::: resultat
$\widehat{ABC}$, $\widehat{CBA}$ et $\widehat{a}$.
:::

::: attention Erreur fréquente
Oublier le chapeau : $ABC$ seul désigne un triangle.
:::

## Question 3 : Contrôler la lettre centrale

::: methode
Lire la lettre du milieu : c'est le sommet.
:::

::: etape
Dans CBA, le milieu est B. Dans BAC, le milieu est A : autre sommet.
:::

[IMAGE:tr4095_q3_corrige]

::: resultat
$\widehat{CBA}$ convient ; $\widehat{BAC}$ est un autre angle.
:::

::: attention Erreur fréquente
Croire que les mêmes trois lettres donnent toujours le même angle.
:::

## Question 4 : Les angles d'un triangle

::: methode
Un angle par sommet : A, B puis C au milieu.
:::

::: etape
Sommet A : $\widehat{BAC}$. Sommet B : $\widehat{ABC}$. Sommet C : $\widehat{ACB}$.
:::

[IMAGE_3]

::: resultat
$\widehat{BAC}$, $\widehat{ABC}$, $\widehat{ACB}$.
:::

::: attention Erreur fréquente
Écrire $\widehat{ABC}$ trois fois : il faut changer de sommet.
:::

::: retenir
Dans le nom d'un angle, la lettre du milieu est toujours le sommet.
:::
"""

ETAPES[4096] = r"""
## Question 1 : Poser le coin droit

::: methode
Coin de l'équerre sur le sommet, un bord sur un côté.
:::

::: etape
On regarde l'autre côté : à l'intérieur, sur le bord ou à l'extérieur.
:::

[IMAGE_2]

::: resultat
A aigu, B droit, C obtus.
:::

::: attention Erreur fréquente
Juger à l'œil sans poser l'équerre sur le sommet.
:::

## Question 2 : Utiliser le repère connu

::: methode
Le coin d'une feuille rectangulaire est un angle droit.
:::

::: etape
Seul B coïncide avec le coin de l'équerre.
:::

::: resultat
B ; il mesure $90^\circ$.
:::

::: attention Erreur fréquente
Penser que B n'est pas droit parce qu'il est tourné.
:::

## Question 3 : Comparer les trois ouvertures

::: methode
Superposer les angles : même sommet, même premier côté.
:::

::: etape
Le second côté de A est le plus près du premier, celui de C le plus loin.
:::

[IMAGE:tr4096_q3_corrige]

::: resultat
A, puis B, puis C.
:::

::: attention Erreur fréquente
Ranger selon la longueur des traits au lieu de l'ouverture.
:::

## Question 4 : Des angles dans la classe

::: methode
Chercher un coin d'objet et le comparer à l'équerre.
:::

::: etape
Le coin d'une feuille coïncide avec l'équerre ; la pointe d'un crayon est plus fermée.
:::

[IMAGE_3]

::: resultat
Droit : coin d'une feuille. Aigu : pointe d'un crayon.
:::

::: attention Erreur fréquente
Prendre un objet arrondi : il n'a pas de sommet.
:::

::: retenir
Aigu, droit ou obtus : on compare au coin de l'équerre, quelle que soit l'orientation.
:::
"""

ETAPES[4098] = r"""
## Question 1 : Superposer les bonnes parties

::: methode
Décalquer A, puis tourner le calque pour le poser sur B.
:::

::: etape
Sommet sur sommet, un côté sur un côté : l'autre côté tombe aussi sur B.
:::

[IMAGE:tr4098_q1_corrige]

::: resultat
Oui, A et B ont la même ouverture.
:::

::: attention Erreur fréquente
Poser le calque sans faire coïncider les sommets.
:::

## Question 2 : Comparer sans regarder les traits

::: methode
Superposer C de la même façon et regarder son second côté.
:::

::: etape
Le second côté de C passe à l'extérieur du calque.
:::

[IMAGE_2]

::: resultat
C est plus grand ; A et B sont égaux.
:::

::: attention Erreur fréquente
Dire que C est plus petit parce que ses côtés sont courts.
:::

## Question 3 : Prolonger les côtés

::: methode
Prolonger un côté garde sa direction.
:::

::: etape
L'écart entre les deux directions ne change pas : l'arc reste le même.
:::

::: resultat
Non, l'angle de A ne change pas.
:::

::: attention Erreur fréquente
Croire qu'un angle grandit avec la longueur des côtés.
:::

## Question 4 : Des côtés plus longs

::: methode
Comparer seulement les ouvertures.
:::

::: etape
D a la même ouverture que A ; seuls ses traits sont plus longs.
:::

[IMAGE_3]

::: resultat
A et D sont égaux.
:::

::: attention Erreur fréquente
Dire que D est le double de A.
:::

::: retenir
La longueur des côtés ne compte pas : on compare les ouvertures avec un calque.
:::
"""

ETAPES[4104] = r"""
## Question 1 : Compter une même unité

::: methode
Compter les petits arcs de chaque angle.
:::

::: etape
A contient $3$ reports de G ; B en contient $5$.
:::

::: resultat
$3$ et $5$ reports ; B est le plus grand.
:::

::: attention Erreur fréquente
Compter les côtés au lieu des ouvertures : $4$ côtés pour $3$ reports.
:::

## Question 2 : Compléter une ouverture

::: methode
Chercher combien de reports manquent à A.
:::

::: etape
$5-3=2$.
:::

[IMAGE_2]

::: resultat
Il faut ajouter $2$ reports.
:::

::: attention Erreur fréquente
Additionner $3+5$ au lieu de chercher l'écart.
:::

## Question 3 : Garder la même unité

::: methode
Comparer des nombres de reports n'a de sens qu'avec un seul gabarit.
:::

::: etape
Avec deux gabarits différents, $3$ reports peuvent être plus petits que $2$.
:::

[IMAGE:tr4104_q3_corrige]

::: resultat
Il faut une même unité d'ouverture, le gabarit G.
:::

::: attention Erreur fréquente
Conclure par les nombres seuls, sans regarder le gabarit.
:::

## Question 4 : A et B réunis

::: methode
Réunir au même sommet, puis compter.
:::

::: etape
$3+5=8$.
:::

[IMAGE_3]

::: resultat
$8$ reports de G.
:::

::: attention Erreur fréquente
Poser A et B avec deux sommets : ce n'est pas une somme.
:::

::: retenir
Avec un même gabarit, comparer des angles revient à compter des reports.
:::
"""

ETAPES[4105] = r"""
## Question 1 : Placer le gabarit

::: methode
Sommet du gabarit sur O, un côté sur la demi-droite.
:::

::: etape
On tourne le calque jusqu'à aligner son côté sur la demi-droite.
:::

::: resultat
Sommet sur O, un côté sur la demi-droite.
:::

::: attention Erreur fréquente
Poser le sommet ailleurs qu'en O.
:::

## Question 2 : Tracer et vérifier

::: methode
Marquer un point P sur l'autre côté, puis tracer.
:::

::: etape
Retirer le calque, tracer $[OP)$ à la règle, reposer le calque pour contrôler.
:::

[IMAGE_2]

::: resultat
Les deux côtés coïncident avec le calque : reproduction juste.
:::

::: attention Erreur fréquente
Tracer à main levée sans repère P.
:::

## Question 3 : La longueur des côtés

::: methode
Seule l'ouverture doit être conservée.
:::

::: etape
Des côtés plus courts gardent la même ouverture : le calque coïncide.
:::

[IMAGE:tr4105_q3_corrige]

::: resultat
Non, la longueur des côtés n'a pas d'importance.
:::

::: attention Erreur fréquente
Recopier les longueurs et oublier l'ouverture.
:::

## Question 4 : Classer le modèle

::: methode
Poser l'équerre sur le modèle.
:::

::: etape
Le second côté passe à l'extérieur du coin de l'équerre.
:::

[IMAGE_3]

::: resultat
Obtus ; la reproduction aussi.
:::

::: attention Erreur fréquente
Trouver un autre type pour la copie : même ouverture, même type.
:::

::: retenir
Reproduire un angle, c'est reporter son ouverture : sommet, un côté, puis un point.
:::
"""

ETAPES[4106] = r"""
## Question 1 : Reporter à la suite

::: methode
Même sommet, le second gabarit collé au premier.
:::

::: etape
On reporte a sur la demi-droite, puis b à partir du côté obtenu.
:::

[IMAGE_2]

::: resultat
a puis b, au même sommet, sans chevauchement.
:::

::: attention Erreur fréquente
Laisser un espace entre les deux gabarits.
:::

## Question 2 : Lire l'ouverture totale

::: methode
La somme va du premier côté de a au dernier côté de b.
:::

::: etape
Le côté commun est à l'intérieur ; l'équerre montre que b dépasse.
:::

[IMAGE:tr4106_q2_corrige]

::: resultat
Les deux côtés extérieurs ; la somme est obtuse.
:::

::: attention Erreur fréquente
Prendre le côté commun comme côté de la somme.
:::

## Question 3 : Ne pas compter deux fois

::: methode
Les ouvertures doivent être juxtaposées.
:::

::: etape
Si b recouvre a, une partie est comptée deux fois.
:::

::: resultat
Le recouvrement donne une ouverture trop petite.
:::

::: attention Erreur fréquente
Poser b à partir du premier côté de a.
:::

## Question 4 : Changer l'ordre

::: methode
Construire b puis a, et comparer au calque.
:::

::: etape
Les deux constructions se superposent.
:::

[IMAGE_3]

::: resultat
Oui, même ouverture totale.
:::

::: attention Erreur fréquente
Croire que l'ordre change la somme.
:::

::: retenir
Pour additionner deux angles : même sommet, ouvertures collées, côtés extérieurs.
:::
"""

ETAPES[4107] = r"""
## Question 1 : Faire coïncider les côtés

::: methode
Plier la feuille en passant par le sommet.
:::

::: etape
On rabat un côté exactement sur l'autre, puis on marque le pli.
:::

[IMAGE_2]

::: resultat
Côtés superposés, pli marqué.
:::

::: attention Erreur fréquente
Plier sans passer par le sommet.
:::

## Question 2 : Interpréter le pli

::: methode
Déplier et observer les deux parts.
:::

::: etape
Le pli part du sommet ; les deux parts se superposaient pendant le pliage.
:::

::: resultat
Le pli passe par le sommet ; les deux moitiés sont égales.
:::

::: attention Erreur fréquente
Dire les parts égales sans les avoir superposées.
:::

## Question 3 : Comparer au coin droit

::: methode
Poser l'équerre sur une moitié.
:::

::: etape
Chaque moitié tient entièrement dans le coin de l'équerre.
:::

[IMAGE:tr4107_q3_corrige]

::: resultat
Chaque moitié est aiguë.
:::

::: attention Erreur fréquente
Croire que la moitié d'un obtus est encore obtuse.
:::

## Question 4 : Plier encore

::: methode
Partager à nouveau une moitié en deux.
:::

::: etape
La moitié de la moitié : quatre parts égales dans l'angle.
:::

[IMAGE_3]

::: resultat
Le quart de l'angle de départ.
:::

::: attention Erreur fréquente
Répondre « le tiers » : deux pliages donnent quatre parts.
:::

::: retenir
Plier en faisant coïncider les côtés partage un angle en deux angles égaux.
:::
"""

ETAPES[4108] = r"""
## Question 1 : Répéter une ouverture

::: methode
Reporter G, puis encore G à partir du côté obtenu.
:::

::: etape
Deux reports : le double. Un troisième : le triple.
:::

[IMAGE_2]

::: resultat
Double : $2$ reports ; triple : $3$ reports.
:::

::: attention Erreur fréquente
Doubler la longueur des côtés au lieu de l'ouverture.
:::

## Question 2 : Utiliser le coin droit

::: methode
Coin de l'équerre sur le sommet, un bord sur le premier côté.
:::

::: etape
Le double reste dans le coin ; le triple le dépasse.
:::

::: resultat
Double aigu, triple obtus.
:::

::: attention Erreur fréquente
Penser que trois angles aigus font toujours un aigu.
:::

## Question 3 : Garder un sommet commun

::: methode
Vérifier que les reports partagent un seul sommet.
:::

::: etape
Trois sommets différents : trois petits angles séparés.
:::

[IMAGE:tr4108_q3_corrige]

::: resultat
Non : sans sommet commun, ce n'est pas le triple.
:::

::: attention Erreur fréquente
Aligner les gabarits côte à côte sur une ligne.
:::

## Question 4 : Double et simple

::: methode
Compter les reports de G réunis.
:::

::: etape
$2+1=3$ reports.
:::

[IMAGE_3]

::: resultat
Le triple de G.
:::

::: attention Erreur fréquente
Répondre « le double » en oubliant le report ajouté.
:::

::: retenir
Double, triple : on reporte le même gabarit au même sommet, sans trou ni chevauchement.
:::
"""

ETAPES[4112] = r"""
## Question 1 : Contrôler les sommets

::: methode
Premier contrôle : les sommets sont-ils superposés ?
:::

::: etape
Dans l'essai 1, le sommet orange est décalé.
:::

::: resultat
Essai 1 : sommets décalés, comparaison impossible.
:::

::: attention Erreur fréquente
Conclure que les angles sont différents : le gabarit est mal placé.
:::

## Question 2 : Contrôler un côté

::: methode
Sommets superposés, puis aligner un côté.
:::

::: etape
Dans l'essai 2, on fait tourner le gabarit autour du sommet.
:::

[IMAGE_2]

::: resultat
Essai 2 : pivoter le gabarit pour aligner les côtés.
:::

::: attention Erreur fréquente
Déplacer le sommet en tournant le gabarit.
:::

## Question 3 : Comprendre un retournement

::: methode
Regarder si les deux côtés se superposent.
:::

::: etape
Essai 3 : sommets et côtés superposés. Retourner n'étire pas le gabarit.
:::

[IMAGE:tr4112_q3_corrige]

::: resultat
Oui, ouvertures égales ; retourner conserve l'angle.
:::

::: attention Erreur fréquente
Croire qu'un gabarit retourné a une autre ouverture.
:::

## Question 4 : La longueur des côtés

::: methode
Un angle dépend de l'écart entre ses côtés.
:::

::: etape
Les côtés se prolongent : leur longueur dessinée ne compte pas.
:::

[IMAGE_3]

::: resultat
L'angle ne dépend pas de la longueur des côtés.
:::

::: attention Erreur fréquente
Refuser l'égalité parce que les traits n'ont pas la même longueur.
:::

::: retenir
Pour comparer : sommet sur sommet, un côté sur un côté, puis regarder l'autre côté.
:::
"""

ETAPES[4114] = r"""
## Question 1 : Fabriquer une moitié

::: methode
Plier le coin droit en superposant ses deux bords.
:::

::: etape
Le pli partage l'angle droit en deux : $90\div2=45$.
:::

::: resultat
Gabarit moitié : $45^\circ$.
:::

::: attention Erreur fréquente
Plier sans faire passer le pli par le coin.
:::

## Question 2 : Juxtaposer les ouvertures

::: methode
Reporter le droit, puis la moitié à la suite, au même sommet.
:::

::: etape
$90+45=135$.
:::

[IMAGE_2]

::: resultat
Ouverture de $135^\circ$.
:::

::: attention Erreur fréquente
Superposer la moitié dans le droit : on obtient $90^\circ$.
:::

## Question 3 : Contrôler la nature

::: methode
Poser le gabarit droit sur l'angle construit.
:::

::: etape
Le second côté dépasse le coin droit de $45^\circ$.
:::

[IMAGE:tr4114_q3_corrige]

::: resultat
L'angle est obtus.
:::

::: attention Erreur fréquente
Le dire aigu parce qu'il contient une moitié aiguë.
:::

## Question 4 : Réunir deux moitiés

::: methode
Reporter deux moitiés à la suite.
:::

::: etape
$45+45=90$.
:::

[IMAGE_3]

::: resultat
Un angle droit, $90^\circ$.
:::

::: attention Erreur fréquente
Penser obtenir $135^\circ$ : il manque le droit.
:::

::: retenir
Droit : $90^\circ$ ; sa moitié par pliage : $45^\circ$. On les réunit au même sommet.
:::
"""

ALT = {
    "cours_sommet": "Un angle : le sommet O, deux côtés fléchés et l'ouverture marquée par un arc.",
    "cours_porte": "Une porte vue de dessus qui s'ouvre : angle aigu, puis droit, puis obtus avec le mur.",
    "cours_equerre": "Équerre posée sur trois angles : côté à l'intérieur (aigu), sur le bord (droit), à l'extérieur (obtus).",
    "cours_horloge": "Trois horloges : 3 h angle droit, 1 h angle aigu, 5 h angle obtus.",
    "cours_calque": "Le calque de A posé sur B, sommet sur sommet : le côté de B passe à l'extérieur, B est plus grand.",
    "cours_eventail": "Le gabarit G reporté quatre fois au même sommet : le quadruple de G.",
    "cours_triangles": "Un triangle avec un angle droit et un triangle avec un angle obtus.",
    "303_cours_nommer": "Angle MON, points M et N sur les deux côtés issus de O, lettre a repérant l'ouverture.",
    "303_cours_pliage": "Coin droit plié puis déplié : le pli partage l'ouverture en deux moitiés de 45 degrés.",
    "tr4095_q3_corrige": "CBA a pour sommet B, c'est l'angle marqué ; BAC a pour sommet A, c'est un autre angle.",
    "tr4096_q3_corrige": "A, B et C superposés au même sommet : A est le plus petit, C le plus grand.",
    "tr4098_q1_corrige": "Le calque de A tourné puis posé sur B : sommets et côtés superposés, même ouverture.",
    "tr4104_q3_corrige": "A, 3 reports de G, et B, 2 reports d'un gabarit H plus grand : B est plus ouvert.",
    "tr4105_q3_corrige": "Modèle à côtés longs et reproduction à côtés courts : le calque coïncide, même ouverture.",
    "tr4106_q2_corrige": "Somme de a et b au même sommet : le côté de b dépasse l'équerre, somme obtuse.",
    "tr4107_q3_corrige": "Angle plié en deux : chaque moitié tient dans le coin de l'équerre, elle est aiguë.",
    "tr4108_q3_corrige": "Trois gabarits à trois sommets différents, puis trois reports au même sommet : le triple.",
    "tr4112_q3_corrige": "Un gabarit et le même gabarit retourné : même ouverture.",
    "tr4114_q3_corrige": "Angle de 135 degrés : il dépasse le gabarit droit de 45 degrés, il est obtus.",
}
