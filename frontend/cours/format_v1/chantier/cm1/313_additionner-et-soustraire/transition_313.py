# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 313 (CM1, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le CM1 avait déjà 10 exercices : aucun retrait.
# verif_313_origine : au moins 100 formules extraites et recalculées, opérations posées, une méthode et un
# résultat par question, « À retenir » par exercice, correspondance des images.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}

ETAPES[4302] = r"""
## Question 1 : Rang par rang

::: methode
Commencer par les unités ; reporter chaque retenue.
:::

::: etape
$6+7=13$ ; $7+8+1=16$ ; $8+5+1=14$ ; $4+3+1=8$.
:::

[IMAGE_3]

::: resultat
$4\,876+3\,587=8\,463$.
:::

::: attention Erreur fréquente
Oublier d'ajouter la retenue.
:::

## Question 2 : Aligner les unités

::: methode
Unités sous unités, même si les nombres n'ont pas la même longueur.
:::

::: etape
$5+6=11$ ; $3+7+1=11$ ; $4+9+1=14$ ; $2+8+1=11$ ; $6+1=7$.
:::

[IMAGE_4]

::: resultat
$62\,435+8\,976=71\,411$.
:::

::: attention Erreur fréquente
Aligner les chiffres à gauche.
:::

## Question 3 : Estimer, puis contrôler

::: methode
Arrondir au millier, puis soustraire un terme.
:::

::: etape
$62\,000+9\,000=71\,000$ ; $71\,411-8\,976=62\,435$.
:::

[IMAGE:tr4302_q3_corrige]

::: resultat
Environ $71\,000$ ; la somme exacte est vérifiée.
:::

::: attention Erreur fréquente
Prendre l'estimation pour le résultat.
:::

## Question 4 : Trois retenues

::: methode
Noter chaque retenue au-dessus du rang suivant.
:::

::: etape
$8+5=13$ ; $5+9+1=15$ ; $6+4+1=11$ ; $4+3+1=8$.
:::

[IMAGE_5]

::: resultat
$4\,658+3\,495=8\,153$ ; trois retenues.
:::

::: attention Erreur fréquente
Écrire $13$ dans la colonne des unités.
:::

::: retenir À retenir
Addition posée : unités alignées, de droite à gauche, sans oublier les retenues.
:::
"""

ETAPES[4303] = r"""
## Question 1 : Rejoindre un rang disponible

::: methode
Échanger un millier quand les centaines et dizaines sont vides.
:::

::: etape
$5\,003$ : $4$ milliers, $9$ centaines, $9$ dizaines, $13$ unités.
:::

[IMAGE_3]

::: resultat
$5\,003-1\,768=3\,235$.
:::

::: attention Erreur fréquente
Écrire $3-8$ « impossible » et s'arrêter.
:::

## Question 2 : Propager les échanges

::: methode
Les échanges traversent tous les zéros.
:::

::: etape
$7$ DM, $9$ M, $9$ C, $9$ D, $10$ U, puis $80\,000-24\,657=55\,343$.
:::

[IMAGE_4]

::: resultat
$55\,343$.
:::

::: attention Erreur fréquente
Échanger seulement une dizaine.
:::

## Question 3 : Vérifier

::: methode
Ajouter la différence au nombre retiré.
:::

::: etape
$3\,235+1\,768=5\,003$ ; $55\,343+24\,657=80\,000$.
:::

[IMAGE:tr4303_q3_corrige]

::: resultat
Justes ; une différence ne dépasse pas $80\,000$.
:::

::: attention Erreur fréquente
Vérifier en refaisant la même soustraction.
:::

## Question 4 : Des zéros à traverser

::: methode
$7\,000$ : $6$ M, $9$ C, $9$ D, $10$ U.
:::

::: etape
$7\,000-3\,456=3\,544$ ; contrôle : $3\,544+3\,456=7\,000$.
:::

[IMAGE_5]

::: resultat
$3\,544$.
:::

::: attention Erreur fréquente
Garder $7$ milliers après l'échange.
:::

::: retenir À retenir
Soustraction posée : échanger à travers les zéros, puis vérifier par une addition.
:::
"""

ETAPES[4305] = r"""
## Question 1 : Ajouter puis corriger

::: methode
Ajouter $10$ ou $20$, puis retirer $2$ ou $1$.
:::

::: etape
$266-2=264$ ; $266-1=265$ ; $276-2=274$ ; $276-1=275$.
:::

[IMAGE_2]

::: resultat
$264$ ; $265$ ; $274$ ; $275$.
:::

::: attention Erreur fréquente
Corriger dans le mauvais sens.
:::

## Question 2 : Retirer puis rendre

::: methode
Retirer $30$ ou $40$, puis rendre $2$ ou $1$.
:::

::: etape
$613+2=615$ ; $613+1=614$ ; $603+2=605$ ; $603+1=604$.
:::

::: resultat
$615$ ; $614$ ; $605$ ; $604$.
:::

::: attention Erreur fréquente
Retirer encore $2$ au lieu de le rendre.
:::

## Question 3 : Le même écart

::: methode
Ajouter $2$ aux deux nombres garde l'écart.
:::

::: etape
$643+2=645$ et $198+2=200$ ; $645-200=445$.
:::

[IMAGE:tr4305_q3_corrige]

::: resultat
Oui : $643-198=445$.
:::

::: attention Erreur fréquente
Ajouter $2$ à un seul nombre.
:::

## Question 4 : Ajouter $99$

::: methode
Passer par $500$, ou ajouter $100$ puis retirer $1$.
:::

::: etape
$478+22=500$ et $500+77=577$ ; $478+100=578$ et $578-1=577$.
:::

[IMAGE_3]

::: resultat
$577$.
:::

::: attention Erreur fréquente
Oublier de retirer $1$.
:::

::: retenir À retenir
De tête : passer par un nombre rond, puis corriger.
:::
"""

ETAPES[4307] = r"""
## Question 1 : Regrouper

::: methode
Chercher deux termes qui font un nombre rond.
:::

::: etape
$125+75=200$ ; $200+368=568$.
:::

[IMAGE:tr4307_q1_corrige]

::: resultat
$568$ ; on regroupe $125$ et $75$.
:::

::: attention Erreur fréquente
Additionner dans l'ordre sans chercher les nombres ronds.
:::

## Question 2 : Deux sauts

::: methode
Aller à $750$, puis à $1\,000$.
:::

::: etape
$745+5=750$ ; $750+250=1\,000$ ; $5+250=255$.
:::

[IMAGE_2]

::: resultat
$745+255=1\,000$.
:::

::: attention Erreur fréquente
Répondre $250$ en oubliant le premier saut.
:::

## Question 3 : Les parenthèses

::: methode
Calculer d'abord entre parenthèses.
:::

::: etape
$900-280=620$ et $620-120=500$ ; $280-120=160$ et $900-160=740$.
:::

::: resultat
$500$ et $740$ : l'ordre des calculs change le résultat.
:::

::: attention Erreur fréquente
Ignorer les parenthèses.
:::

## Question 4 : Trois sauts

::: methode
Passer par $2\,900$ et $3\,000$.
:::

::: etape
$40+100+2\,000=2\,140$.
:::

[IMAGE_3]

::: resultat
$2\,860+2\,140=5\,000$.
:::

::: attention Erreur fréquente
Oublier le saut de $100$.
:::

::: retenir À retenir
Regrouper, compléter par sauts, et toujours calculer d'abord les parenthèses.
:::
"""

ETAPES[4306] = r"""
## Question 1 : La bonne taille

::: methode
Arrondir, puis comparer aux propositions.
:::

::: etape
$6\,000+2\,000=8\,000$ ; seul $8\,049$ est proche.
:::

[IMAGE:tr4306_q1_corrige]

::: resultat
Environ $8\,000$ ; on choisit $8\,049$.
:::

::: attention Erreur fréquente
Choisir $80\,490$ sans estimer.
:::

## Question 2 : Estimer puis calculer

::: methode
Arrondir, puis calculer exactement.
:::

::: etape
$10\,000-2\,000=8\,000$ ; $10\,004-1\,988=8\,016$.
:::

[IMAGE_2]

::: resultat
Environ $8\,000$ ; exactement $8\,016$.
:::

::: attention Erreur fréquente
S'arrêter à l'estimation.
:::

## Question 3 : Le bon symbole

::: methode
$=$ pour un calcul exact, $\approx$ pour une estimation.
:::

::: etape
$5\,982+2\,067=8\,049$ ; $8\,049-8\,000=49$.
:::

[IMAGE:tr4306_q3_corrige]

::: resultat
$8\,049$ ; on garde $\approx$ pour l'estimation.
:::

::: attention Erreur fréquente
Écrire $=$ devant $8\,000$.
:::

## Question 4 : Vérifier par sauts

::: methode
Retirer $2\,067$ de la somme.
:::

::: etape
$8\,049-2\,000=6\,049$ ; $6\,049-67=5\,982$.
:::

[IMAGE_3]

::: resultat
$5\,982$ : la somme est juste.
:::

::: attention Erreur fréquente
Retirer $2\,000$ seulement.
:::

::: retenir À retenir
Estimer pour repérer une erreur grossière, puis calculer et vérifier exactement.
:::
"""

ETAPES[4311] = r"""
## Question 1 : Des bornes

::: methode
Encadrer chaque terme aux centaines.
:::

::: etape
$3\,800+2\,400=6\,200$ ; $3\,900+2\,500=6\,400$ ; $6\,200<6\,223<6\,400$.
:::

[IMAGE:tr4311_q1_corrige]

::: resultat
Non : $6\,223$ est entre les bornes.
:::

::: attention Erreur fréquente
Croire qu'un nombre dans les bornes est juste.
:::

## Question 2 : Un contrôle exact

::: methode
Soustraire un terme de la somme proposée.
:::

::: etape
$6\,223-2\,467=3\,756$, pas $3\,856$ ; $3\,856+2\,467=6\,323$.
:::

[IMAGE_2]

::: resultat
$6\,323$ ; retenue oubliée aux centaines.
:::

::: attention Erreur fréquente
Vérifier avec la même erreur.
:::

## Question 3 : Proche n'est pas exact

::: methode
Distinguer estimation et calcul exact.
:::

::: etape
$6\,223$ est plausible mais faux : $6\,323-6\,223=100$.
:::

::: resultat
Faux : une estimation proche ne prouve rien.
:::

::: attention Erreur fréquente
Accepter tout résultat « proche ».
:::

## Question 4 : Une autre erreur

::: methode
Vérifier par une addition.
:::

::: etape
$3\,478+1\,896=5\,374$, pas $5\,274$ ; $5\,274-1\,896=3\,378$.
:::

[IMAGE_3]

::: resultat
$3\,378$ ; erreur de $100$.
:::

::: attention Erreur fréquente
Corriger les unités au lieu des centaines.
:::

::: retenir À retenir
Les bornes repèrent les grosses erreurs ; seule l'opération inverse confirme le résultat.
:::
"""

ETAPES[4310] = r"""
## Question 1 : Le tout et les parties

::: methode
Tout : $1\,200$ ; parties : matin, après-midi, libres.
:::

::: etape
$478+356=834$.
:::

::: resultat
$834$ places vendues.
:::

::: attention Erreur fréquente
Retirer $356$ de $478$.
:::

## Question 2 : La partie manquante

::: methode
Retirer les parties connues du tout.
:::

::: etape
$1\,200-834=366$ ; $1\,200-(478+356)=366$.
:::

[IMAGE_2]

::: resultat
$366$ places libres.
:::

::: attention Erreur fréquente
Additionner $1\,200$ et $834$.
:::

## Question 3 : Le groupe

::: methode
Comparer les places libres au groupe.
:::

::: etape
$366>350$ ; $366-350=16$ ; $834+350+16=1\,200$.
:::

[IMAGE:tr4310_q3_corrige]

::: resultat
Oui ; $16$ places restent libres.
:::

::: attention Erreur fréquente
Oublier de vérifier le total.
:::

## Question 4 : Le lendemain

::: methode
Partie manquante.
:::

::: etape
$1\,200-980=220$.
:::

[IMAGE_3]

::: resultat
$220$ places libres.
:::

::: attention Erreur fréquente
Ajouter $980$ et $1\,200$.
:::

::: retenir À retenir
Un schéma en bandes montre le tout et les parties : la partie manquante est une soustraction.
:::
"""

ETAPES[4313] = r"""
## Question 1 : La plus grande collection

::: methode
« $79$ de plus que Noé » : Mila en a davantage.
:::

::: etape
Noé a moins : on retire l'écart à Mila.
:::

::: resultat
Mila ; soustraire $79$ à $486$.
:::

::: attention Erreur fréquente
Additionner parce qu'on lit « de plus ».
:::

## Question 2 : Retirer l'écart

::: methode
Petite collection : grande moins écart.
:::

::: etape
$486-79=407$ ; $407+79=486$.
:::

[IMAGE_2]

::: resultat
$407$ cartes.
:::

::: attention Erreur fréquente
Trouver $565$.
:::

## Question 3 : Réunir puis comparer

::: methode
Ajouter les deux collections, puis contrôler l'écart.
:::

::: etape
$486+407=893$ ; $486-407=79$.
:::

[IMAGE:tr4313_q3_corrige]

::: resultat
$893$ cartes ; écart bien de $79$.
:::

::: attention Erreur fréquente
Additionner l'écart au total.
:::

## Question 4 : Lou

::: methode
Retirer $128$ à Mila, puis comparer.
:::

::: etape
$486-128=358$ ; $407-358=49$.
:::

[IMAGE_3]

::: resultat
$358$ ; Noé a $49$ cartes de plus.
:::

::: attention Erreur fréquente
Comparer Lou à Mila au lieu de Noé.
:::

::: retenir À retenir
Une comparaison se dessine : grande bande, petite bande et écart.
:::
"""

ETAPES[4312] = r"""
## Question 1 : Un retrait

::: methode
Un départ de cahiers : soustraire.
:::

::: etape
$12\,480-2\,675=9\,805$.
:::

::: resultat
Soustraction ; $9\,805$ cahiers.
:::

::: attention Erreur fréquente
Additionner parce qu'il y a un mouvement.
:::

## Question 2 : Un ajout

::: methode
Une livraison : additionner.
:::

::: etape
$9\,805+1\,380=11\,185$.
:::

[IMAGE_2]

::: resultat
Addition ; $11\,185$ cahiers.
:::

::: attention Erreur fréquente
Repartir de $12\,480$.
:::

## Question 3 : Remonter l'histoire

::: methode
Opérations contraires, en ordre inverse.
:::

::: etape
$11\,185-1\,380=9\,805$ ; $9\,805+2\,675=12\,480$.
:::

[IMAGE:tr4312_q3_corrige]

::: resultat
On retrouve $12\,480$.
:::

::: attention Erreur fréquente
Annuler le départ en premier.
:::

## Question 4 : Une autre livraison

::: methode
Seule la livraison change.
:::

::: etape
$9\,805+3\,000=12\,805$.
:::

[IMAGE_3]

::: resultat
$12\,805$ cahiers.
:::

::: attention Erreur fréquente
Ajouter $3\,000$ à $11\,185$.
:::

::: retenir À retenir
Une histoire de changements se suit dans l'ordre et se remonte dans l'ordre inverse.
:::
"""

ETAPES[4315] = r"""
## Question 1 : La deuxième étape

::: methode
« $85$ km de moins » : soustraire.
:::

::: etape
$625-85=540$.
:::

::: resultat
$540$ km.
:::

::: attention Erreur fréquente
Additionner $85$.
:::

## Question 2 : La troisième étape

::: methode
Partie manquante du parcours.
:::

::: etape
$625+540=1\,165$ ; $1\,800-1\,165=635$.
:::

[IMAGE_2]

::: resultat
$1\,165$ km, puis $635$ km.
:::

::: attention Erreur fréquente
Retirer seulement $625$.
:::

## Question 3 : Contrôler et comparer

::: methode
Additionner les trois étapes, puis comparer.
:::

::: etape
$625+540+635=1\,800$ ; $635-625=10$.
:::

[IMAGE:tr4315_q3_corrige]

::: resultat
Total juste ; troisième plus longue de $10$ km.
:::

::: attention Erreur fréquente
Comparer la troisième à la deuxième.
:::

## Question 4 : Un nouveau parcours

::: methode
Même méthode.
:::

::: etape
$700-120=580$ ; $700+580=1\,280$ ; $2\,000-1\,280=720$.
:::

[IMAGE_3]

::: resultat
$720$ km.
:::

::: attention Erreur fréquente
Oublier la deuxième étape.
:::

::: retenir À retenir
Un problème en étapes : un calcul à la fois, puis une vérification du total.
:::
"""

ALT = {
    "cours_verifier": "742 moins 358 donne 384 ; 384 plus 358 redonne 742.",
    "cours_completer": "Compléter 468 jusqu'à 1 000 : plus 2, plus 30, plus 500, soit 532.",
    "cours_zeros": "4 000 échangé : 3 milliers, 9 centaines, 9 dizaines, 10 unités.",
    "313_cours_parties": "Schéma en bandes : un tout partagé en deux parties.",
    "tr4302_q3_corrige": "Droite graduée : estimation 71 000 et somme exacte 71 411.",
    "tr4303_q3_corrige": "Addition posée de vérification : 3 235 plus 1 768 égale 5 003.",
    "tr4305_q3_corrige": "Deux bandes de même longueur : 643 moins 198 et 645 moins 200 font 445.",
    "tr4307_q1_corrige": "125 et 75 regroupés en 200, puis 200 plus 368 égale 568.",
    "tr4306_q1_corrige": "Droite graduée : 804 trop petit, 8 049 près de 8 000, 80 490 bien trop grand.",
    "tr4306_q3_corrige": "Zoom sur la droite : 8 049 est à 49 de l'estimation 8 000.",
    "tr4311_q1_corrige": "Entre les bornes 6 200 et 6 400 se trouvent à la fois 6 223 et 6 323.",
    "tr4310_q3_corrige": "366 places libres : 350 pour le groupe, 16 restent.",
    "tr4313_q3_corrige": "Bande de 893 cartes : 486 pour Mila et 407 pour Noé.",
    "tr4312_q3_corrige": "Remonter le stock : 11 185 moins 1 380 donne 9 805, plus 2 675 donne 12 480.",
    "tr4315_q3_corrige": "Étape 1 de 625 km et étape 3 de 635 km : 10 km de plus.",
}
