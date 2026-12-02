# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 298 (CM2, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le CM2 avait déjà 10 exercices : aucun retrait.
# verif_298_origine : potences recalculées, toutes les égalités des étapes, une méthode et un résultat par question,
# correspondance exacte des images (lue dans figures/correspondance.json depuis le 01/12).
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {4002: "tr4002_enonce"}

ETAPES = {}

ETAPES[3990] = r"""
## Question 1 : Partager entre quatre enfants

::: methode
Partager : chacun reçoit le même nombre.
:::

::: etape
$4\times5=20$ et $4\times6=24$ ; $23-20=3$.
:::

[IMAGE:tr3990_q1_corrige]

::: resultat
$5$ jetons chacun, et $3$ restent.
:::

::: attention Erreur fréquente
Donner $6$ jetons : il en faudrait $24$.
:::

## Question 2 : Former des paquets de quatre

::: methode
Combien de fois $4$ dans $23$ ?
:::

::: etape
$23=4\times5+3$.
:::

[IMAGE_2]

::: resultat
$5$ paquets complets et $3$ jetons à part.
:::

::: attention Erreur fréquente
Compter le reste comme un paquet.
:::

## Question 3 : Nommer et contrôler

::: methode
Dividende, diviseur, quotient, reste.
:::

::: etape
$23=4\times5+3$ et $3<4$.
:::

::: resultat
Dividende $23$, diviseur $4$, quotient $5$, reste $3$.
:::

::: attention Erreur fréquente
Inverser le dividende et le diviseur.
:::

## Question 4 : Des paquets de cinq

::: methode
Combien de fois $5$ dans $23$ ?
:::

::: etape
$23=5\times4+3$.
:::

[IMAGE_3]

::: resultat
$4$ paquets ; reste $3$.
:::

::: attention Erreur fréquente
Garder le quotient $5$ de la question précédente.
:::

::: retenir
Dividende $=$ diviseur $\times$ quotient $+$ reste, avec un reste plus petit que le diviseur.
:::
"""

ETAPES[3991] = r"""
## Question 1 : Respecter tous les rangs

::: methode
Un chiffre au quotient pour chaque rang traité.
:::

::: etape
$36$ centaines : $4$ ; $1$ dizaine : $0$ ; $18$ unités : $2$.
:::

[IMAGE_2]

::: resultat
$402$, reste $0$ : $3\,618=9\times402+0$.
:::

::: attention Erreur fréquente
Sauter le rang des dizaines.
:::

## Question 2 : Repérer le rang oublié

::: methode
Contrôler par une multiplication.
:::

::: etape
$9\times42=378$, bien loin de $3\,618$.
:::

[IMAGE:tr3991_q2_corrige]

::: resultat
Il manque le zéro des dizaines : le quotient est $402$.
:::

::: attention Erreur fréquente
Oublier qu'un rang vide s'écrit $0$.
:::

## Question 3 : Un dividende voisin

::: methode
$3\,627$, c'est $9$ de plus que $3\,618$.
:::

::: etape
Une part de plus : $9\times403=3\,627$.
:::

::: resultat
$403$, reste $0$.
:::

::: attention Erreur fréquente
Croire que le quotient augmente de $9$.
:::

## Question 4 : Le multiple suivant

::: methode
Chercher le multiple de $9$ suivant.
:::

::: etape
$3\,627-3\,618=9$.
:::

[IMAGE_3]

::: resultat
Il faut ajouter $9$.
:::

::: attention Erreur fréquente
Répondre $1$.
:::

::: retenir
Un rang qui ne donne rien : un zéro au quotient.
:::
"""

ETAPES[3993] = r"""
## Question 1 : Commencer en mètres entiers

::: methode
Division euclidienne en mètres entiers.
:::

::: etape
$27=4\times6+3$.
:::

[IMAGE:tr3993_q1_corrige]

::: resultat
$6$ m par morceau ; il reste $3$ m à partager.
:::

::: attention Erreur fréquente
Écrire $6{,}3$ m avec le reste.
:::

## Question 2 : Poursuivre aux dixièmes puis aux centièmes

::: methode
Échanger le reste en dixièmes, puis en centièmes.
:::

::: etape
$30$ dixièmes : $7$ ; $20$ centièmes : $5$. Contrôle : $6{,}75\times4=27$.
:::

[IMAGE_2]

::: resultat
$6{,}75$ m par morceau.
:::

::: attention Erreur fréquente
Oublier la virgule au quotient.
:::

## Question 3 : Trois morceaux

::: methode
Diviser $27$ par $3$.
:::

::: etape
$3\times9=27$.
:::

::: resultat
$9$ m.
:::

::: attention Erreur fréquente
Garder le diviseur $4$ de la question précédente.
:::

## Question 4 : Huit morceaux

::: methode
Partager en $8$, en continuant après la virgule.
:::

::: etape
$27=8\times3+3$ ; on continue : $3{,}375\times8=27$.
:::

[IMAGE_3]

::: resultat
$3{,}375$ m.
:::

::: attention Erreur fréquente
S'arrêter à $3$ m avec un reste.
:::

::: retenir
Une longueur se partage exactement, en continuant après la virgule.
:::
"""

ETAPES[3997] = r"""
## Question 1 : Choisir un ordre de grandeur

::: methode
Arrondir le dividende.
:::

::: etape
$60\,000\div6=10\,000$.
:::

[IMAGE:tr3997_q1_corrige]

::: resultat
Proche de $10\,000$.
:::

::: attention Erreur fréquente
Répondre $1\,000$ en oubliant un rang.
:::

## Question 2 : Calculer et interpréter

::: methode
Poser la division, puis contrôler.
:::

::: etape
$59\,437=6\times9\,906+1$ et $1<6$.
:::

[IMAGE_2]

::: resultat
$9\,906$ objets par rayon et $1$ à part.
:::

::: attention Erreur fréquente
Oublier le zéro des dizaines : $996$.
:::

## Question 3 : Supprimer le reste

::: methode
Atteindre le multiple de $6$ suivant.
:::

::: etape
$6\times9\,907=59\,442$ ; $59\,442-59\,437=5$.
:::

::: resultat
$5$ objets.
:::

::: attention Erreur fréquente
Répondre $1$, le reste.
:::

## Question 4 : Trois rayons

::: methode
Diviser par $3$.
:::

::: etape
$59\,437=3\times19\,812+1$.
:::

[IMAGE_3]

::: resultat
$19\,812$ objets par rayon ; reste $1$.
:::

::: attention Erreur fréquente
Doubler le reste de la division par $6$.
:::

::: retenir
Estimer d'abord, contrôler ensuite avec un reste plus petit que le diviseur.
:::
"""

ETAPES[4002] = r"""
## Question 1 : Vérifier le calcul et le reste

::: methode
Vérifier l'égalité, puis la condition sur le reste.
:::

::: etape
$8\times62+11=507$ et $8\times64-5=507$, mais ces restes ne conviennent pas ; $8\times63+2=506$.
:::

[IMAGE:tr4002_q1_corrige]

::: resultat
A et B : égalités vraies, restes invalides. C : égalité fausse.
:::

::: attention Erreur fréquente
Accepter A parce que l'égalité est juste.
:::

## Question 2 : Corriger A

::: methode
Le reste doit être plus petit que $8$.
:::

::: etape
$11=8+3$ : un groupe de plus.
:::

::: resultat
Quotient $63$, reste $3$ : $507=8\times63+3$.
:::

::: attention Erreur fréquente
Garder le reste $11$.
:::

## Question 3 : Encadrer par des multiples

::: methode
Deux multiples consécutifs de $8$.
:::

::: etape
$8\times63=504$ et $8\times64=512$.
:::

[IMAGE_1]

::: resultat
$504\leq507<512$.
:::

::: attention Erreur fréquente
Prendre $500$, qui n'est pas un multiple de $8$.
:::

## Question 4 : Atteindre un multiple

::: methode
Aller au multiple suivant.
:::

::: etape
$512-507=5$.
:::

[IMAGE_2]

::: resultat
$5$.
:::

::: attention Erreur fréquente
Répondre $3$, le reste.
:::

::: retenir
Une division euclidienne : une égalité juste et un reste plus petit que le diviseur.
:::
"""

ETAPES[4000] = r"""
## Question 1 : Choisir la taille du quotient

::: methode
Encadrer par des multiples de $4$.
:::

::: etape
$4\times3\,000=12\,000$ et $4\times4\,000=16\,000$.
:::

[IMAGE:tr4000_q1_corrige]

::: resultat
Entre $3\,000$ et $4\,000$.
:::

::: attention Erreur fréquente
Choisir entre $300$ et $400$.
:::

## Question 2 : Reconstituer les chiffres

::: methode
Un chiffre par rang, puis les dixièmes et les centièmes.
:::

::: etape
$12$ : $3$ ; $3$ : $0$ ; $34$ : $8$ ; $25$ : $6$ ; $10$ dixièmes : $2$ ; $20$ centièmes : $5$.
:::

[IMAGE_2]

::: resultat
$3\,086{,}25$.
:::

::: attention Erreur fréquente
Oublier le zéro des centaines.
:::

## Question 3 : Vérifier le quotient exact

::: methode
Multiplier le quotient par $4$.
:::

::: etape
$3\,086{,}25\times4=12\,345$ et le dernier reste est nul.
:::

::: resultat
Le partage est exact.
:::

::: attention Erreur fréquente
Contrôler avec le quotient entier seulement.
:::

## Question 4 : Le quotient entier

::: methode
S'arrêter au rang des unités.
:::

::: etape
$12\,345=4\times3\,086+1$.
:::

[IMAGE_3]

::: resultat
Quotient $3\,086$ ; reste $1$.
:::

::: attention Erreur fréquente
Écrire $3\,086{,}1$.
:::

::: retenir
Quotient entier et reste, ou partage exact : deux réponses différentes.
:::
"""

ETAPES[4006] = r"""
## Question 1 : Compter les packs complets

::: methode
Des groupes complets de $8$.
:::

::: etape
$1\,350=8\times168+6$.
:::

::: resultat
$168$ packs ; $6$ bouteilles seules.
:::

::: attention Erreur fréquente
Annoncer $169$ packs complets.
:::

## Question 2 : Transporter toutes les bouteilles

::: methode
Tout transporter : un carton de plus pour le reste.
:::

::: etape
$168+1=169$.
:::

[IMAGE_2]

::: resultat
$169$ cartons.
:::

::: attention Erreur fréquente
Oublier les $6$ bouteilles restantes.
:::

## Question 3 : Compléter le dernier pack

::: methode
Compléter jusqu'à $8$.
:::

::: etape
$8-6=2$.
:::

[IMAGE:tr4006_q3_corrige]

::: resultat
$2$ bouteilles.
:::

::: attention Erreur fréquente
Répondre $6$.
:::

## Question 4 : La recette

::: methode
Packs complets multipliés par le prix.
:::

::: etape
$168\times6=1\,008$.
:::

[IMAGE_3]

::: resultat
$1\,008$ €.
:::

::: attention Erreur fréquente
Compter $169$ packs.
:::

::: retenir
Le reste décide : on l'écarte, ou on ajoute un contenant.
:::
"""

ETAPES[4007] = r"""
## Question 1 : Partager la longueur exactement

::: methode
Partage exact : continuer après la virgule.
:::

::: etape
$47=5\times9+2$ ; $20$ dixièmes : $4$.
:::

[IMAGE_2]

::: resultat
$9{,}4$ m.
:::

::: attention Erreur fréquente
Écrire $9{,}2$ m avec le reste.
:::

## Question 2 : Vérifier la longueur minimale

::: methode
Comparer à $9$ m.
:::

::: etape
$9{,}4>9$.
:::

::: resultat
Oui, le ruban suffit.
:::

::: attention Erreur fréquente
Comparer $47$ à $9$.
:::

## Question 3 : Examiner une autre demande

::: methode
Calculer la longueur nécessaire.
:::

::: etape
$5\times10=50$ ; $50-47=3$.
:::

[IMAGE:tr4007_q3_corrige]

::: resultat
Non ; il manquerait $3$ m.
:::

::: attention Erreur fréquente
Soustraire dans le mauvais sens.
:::

## Question 4 : Des morceaux de six mètres

::: methode
Morceaux entiers : division euclidienne.
:::

::: etape
$47=6\times7+5$.
:::

[IMAGE_3]

::: resultat
$7$ morceaux ; $5$ m de chute.
:::

::: attention Erreur fréquente
Donner un nombre de morceaux à virgule.
:::

::: retenir
Morceaux entiers : quotient et reste. Longueur exacte : on continue.
:::
"""

ETAPES[4010] = r"""
## Question 1 : Partager des objets indivisibles

::: methode
Des tickets entiers : division euclidienne.
:::

::: etape
$75=4\times18+3$.
:::

::: resultat
$18$ tickets chacun ; $3$ restent.
:::

::: attention Erreur fréquente
Couper des tickets.
:::

## Question 2 : Partager une somme en euros

::: methode
Des euros : on continue en dixièmes et en centièmes.
:::

::: etape
$75\div4=18{,}75$.
:::

[IMAGE_2]

::: resultat
$18{,}75$ € par groupe.
:::

::: attention Erreur fréquente
Arrêter le partage à $18$ €.
:::

## Question 3 : Vérifier la proposition

::: methode
Multiplier pour contrôler.
:::

::: etape
$18{,}3\times4=73{,}2$, et non $75$.
:::

[IMAGE:tr4010_q3_corrige]

::: resultat
Faux : le reste $3$ n'est pas « $0{,}3$ ».
:::

::: attention Erreur fréquente
Écrire le reste après la virgule.
:::

## Question 4 : Une autre cagnotte

::: methode
Même méthode.
:::

::: etape
$78=4\times19+2$ ; $78\div4=19{,}5$.
:::

[IMAGE_3]

::: resultat
$19{,}5$ €.
:::

::: attention Erreur fréquente
Écrire $19{,}2$ € avec le reste.
:::

::: retenir
Le reste n'est jamais le nombre écrit après la virgule.
:::
"""

ETAPES[4004] = r"""
## Question 1 : Former des équipes complètes

::: methode
Équipes complètes : division euclidienne.
:::

::: etape
$83=6\times13+5$.
:::

::: resultat
$13$ équipes ; $5$ participants à part.
:::

::: attention Erreur fréquente
Former $14$ équipes complètes.
:::

## Question 2 : Prévoir toutes les places

::: methode
Tout le monde assis : une table de plus pour le reste.
:::

::: etape
$83=8\times10+3$, donc $10+1=11$.
:::

[IMAGE:tr4004_q2_corrige]

::: resultat
$11$ tables.
:::

::: attention Erreur fréquente
Répondre $10$ tables : $3$ personnes resteraient debout.
:::

## Question 3 : Partager la boisson et vérifier la capacité

::: methode
Partage exact des litres.
:::

::: etape
$57\div4=14{,}25$ et $14{,}25<15$.
:::

[IMAGE_2]

::: resultat
$14{,}25$ L par distributeur ; la capacité suffit.
:::

::: attention Erreur fréquente
Répondre $14$ L avec $1$ L de reste.
:::

## Question 4 : La place libre

::: methode
Capacité totale moins volume versé.
:::

::: etape
$4\times15=60$ ; $60-57=3$.
:::

[IMAGE_3]

::: resultat
$3$ L de place libre.
:::

::: attention Erreur fréquente
Calculer avec un seul distributeur.
:::

::: retenir
Une même division, trois réponses : groupes, contenants ou mesure exacte.
:::
"""

ALT = {
    "cours_paquets": "37 jetons en paquets de 5 : 7 paquets et 2 jetons à part.",
    "cours_vocabulaire": "37 = 5 × 7 + 2 : dividende 37, diviseur 5, quotient 7, reste 2, et 2 < 5.",
    "cours_grandeur": "1 258 ÷ 6 : 1 200 ÷ 6 = 200, donc un quotient de trois chiffres.",
    "cours_potence75": "Potence de 75 ÷ 4 poursuivie après la virgule : 18,75.",
    "cours_zero": "Potence de 816 ÷ 4 : 1 < 4 aux dizaines, zéro au quotient ; résultat 204.",
    "cours_verifier": "Contrôle : 6 × 209 = 1 254, 1 254 + 4 = 1 258, et 4 < 6.",
    "cours_interpreter": "83 = 6 × 13 + 5 : 13 équipes complètes, 14 tables pour tous, 5 personnes sans équipe.",
    "298_cours_minibus": "45 élèves, minibus de 8 places : 5 minibus pleins et 5 élèves, donc 6 minibus.",
    "tr4002_enonce": "Trois propositions pour 507 ÷ 8 : A 8 × 62 + 11, B 8 × 64 − 5, C 8 × 63 + 2.",
    "tr3990_q1_corrige": "23 jetons partagés entre 4 : 4 parts de 5 et 3 jetons à part.",
    "tr3991_q2_corrige": "Quotient juste 402 et quotient de Léa 42 dans les rangs c, d, u : 9 × 42 = 378.",
    "tr3993_q1_corrige": "27 m : quatre morceaux de 6 m et 3 m qui restent.",
    "tr3997_q1_corrige": "59 437 proche de 60 000 ; 60 000 ÷ 6 = 10 000.",
    "tr4002_q1_corrige": "Tableau : A égalité vraie, reste trop grand ; B égalité vraie, reste négatif ; C égalité fausse.",
    "tr4000_q1_corrige": "12 345 entre 12 000 = 4 × 3 000 et 16 000 = 4 × 4 000.",
    "tr4006_q3_corrige": "Un carton de 8 places avec 6 bouteilles : il en manque 2.",
    "tr4007_q3_corrige": "Cinq morceaux de 10 m font 50 m, plus que les 47 m du ruban : il manque 3 m.",
    "tr4010_q3_corrige": "18,3 × 4 = 73,2 < 75 ; 18,75 × 4 = 75.",
    "tr4004_q2_corrige": "10 tables pleines de 8 et une table pour les 3 derniers : 11 tables.",
}
