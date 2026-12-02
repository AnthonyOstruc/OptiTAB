# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 301 (CM2, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le CM2 avait déjà 10 exercices : aucun retrait.
# verif_301_origine : toutes les égalités des textes, nombres et unités inséparables (toutes les unités du système
# métrique), une méthode et un résultat par question, figures du chapitre.
import re as _re

SAUVEGARDE = "avant_transition_20261130"

ENONCE = {4053: "tr4053_enonce", 4060: "tr4060_enonce", 4063: "tr4063_enonce"}

ETAPES = {}

ETAPES[4053] = r"""
## Question 1 : Trois grandeurs

::: methode
Comparer à un repère connu.
:::

::: etape
Une règle mesure $30$ cm, un paquet de farine $1$ kg, une bouteille $1{,}5$ L.
:::

::: resultat
Crayon : $18$ cm (longueur) ; pomme : $150$ g (masse) ; gourde : $750$ mL (contenance).
:::

::: attention Erreur fréquente
Choisir $150$ kg : c'est la masse de deux adultes.
:::

## Question 2 : Des unités adaptées

::: methode
Grande distance, grande masse, grande contenance : de grandes unités.
:::

::: etape
Entre deux villes : km ; un camion : t ; une citerne de plusieurs centaines de litres : hL.
:::

::: resultat
km ; t ; hL.
:::

::: attention Erreur fréquente
Donner la distance entre deux villes en mètres.
:::

## Question 3 : Vérifier une estimation

::: methode
Comparer à l'estimation.
:::

::: etape
$7{,}8$ m est proche de $8$ m ; $78$ m est dix fois plus grand.
:::

[IMAGE:tr4053_q3_corrige]

::: resultat
Cohérent pour $7{,}8$ m ; pas pour $78$ m.
:::

::: attention Erreur fréquente
Oublier la virgule : $78$ au lieu de $7{,}8$.
:::

## Question 4 : Ranger trois longueurs

::: methode
Tout convertir en millimètres.
:::

::: etape
$1{,}2$ m $=1\,200$ mm ; $95$ cm $=950$ mm.
:::

[IMAGE_1]

::: resultat
$95$ cm $<1\,050$ mm $<1{,}2$ m.
:::

::: attention Erreur fréquente
Comparer $1{,}2$, $95$ et $1\,050$ sans unité commune.
:::

::: retenir
On estime avec un repère, puis on compare dans une même unité.
:::
"""

ETAPES[4054] = r"""
## Question 1 : Des positions à une longueur

::: methode
Lecture de fin moins lecture du début.
:::

::: etape
$69-17=52$.
:::

[IMAGE_2]

::: resultat
$17$ mm et $69$ mm ; longueur : $52$ mm.
:::

::: attention Erreur fréquente
Lire seulement $69$ mm.
:::

## Question 2 : Changer d'unité

::: methode
$10$ mm font $1$ cm.
:::

::: etape
$52$ mm, c'est $5$ cm et $2$ mm.
:::

[IMAGE:tr4054_q2_corrige]

::: resultat
$5{,}2$ cm.
:::

::: attention Erreur fréquente
Écrire $52$ cm.
:::

## Question 3 : Comparer les segments

::: methode
Comparer dans la même unité.
:::

::: etape
$5{,}6$ cm $=56$ mm ; $56-52=4$.
:::

[IMAGE:tr4054_q3_corrige]

::: resultat
Le second segment, de $4$ mm.
:::

::: attention Erreur fréquente
Comparer $5{,}6$ et $52$ sans convertir.
:::

## Question 4 : Placer la fin d'un segment

::: methode
Début plus longueur.
:::

::: etape
$4$ cm $=40$ mm ; $23+40=63$.
:::

[IMAGE_3]

::: resultat
Graduation $63$ mm.
:::

::: attention Erreur fréquente
Ajouter $4$ au lieu de $40$.
:::

::: retenir
Longueur : lecture de fin moins lecture du début, dans la même unité.
:::
"""

ETAPES[4058] = r"""
## Question 1 : Le triangle

::: methode
Additionner les trois côtés.
:::

::: etape
$4+5+6=15$.
:::

[IMAGE:tr4058_q1_corrige]

::: resultat
$15$ cm.
:::

::: attention Erreur fréquente
Oublier un côté.
:::

## Question 2 : Le L

::: methode
Suivre le bord, côté après côté.
:::

::: etape
$8+3+5+3+3+6=28$.
:::

[IMAGE_2]

::: resultat
$28$ cm.
:::

::: attention Erreur fréquente
Sauter un des six côtés.
:::

## Question 3 : Un trait intérieur

::: methode
Le contour, c'est le bord extérieur.
:::

::: etape
Le trait pointillé est à l'intérieur ; $28+3=31$ donnerait un résultat faux.
:::

::: resultat
Non : le périmètre reste $28$ cm.
:::

::: attention Erreur fréquente
Ajouter les traits intérieurs.
:::

## Question 4 : Un carré

::: methode
Quatre côtés égaux.
:::

::: etape
$4\times7=28$.
:::

[IMAGE_3]

::: resultat
$28$ cm : le même périmètre que le L.
:::

::: attention Erreur fréquente
Calculer $7\times7$.
:::

::: retenir
Le périmètre : tout le contour, chaque côté une fois.
:::
"""

ETAPES[4060] = r"""
## Question 1 : Un parcours en trois parties

::: methode
Écrire chaque tronçon en mètres.
:::

::: etape
$1{,}2$ km $=1\,200$ m ; $3$ hm $=300$ m ; $8$ dam $=80$ m ; $1\,200+300+80=1\,580$.
:::

[IMAGE_1]

::: resultat
$1\,580$ m, soit $1{,}58$ km.
:::

::: attention Erreur fréquente
Additionner $1{,}2$, $3$ et $8$ sans convertir.
:::

## Question 2 : La sangle

::: methode
$10$ dm font $1$ m ; $1$ dm fait $10$ cm.
:::

::: etape
$24$ dm, c'est $2$ m et $4$ dm.
:::

[IMAGE:tr4060_q2_corrige]

::: resultat
$2{,}4$ m ; $240$ cm.
:::

::: attention Erreur fréquente
Écrire $24$ m.
:::

## Question 3 : La vis

::: methode
$10$ mm font $1$ cm.
:::

::: etape
$35$ mm $=3{,}5$ cm ; $0{,}04$ m $=4$ cm.
:::

[IMAGE:tr4060_q3_corrige]

::: resultat
$3{,}5$ cm : plus court que $0{,}04$ m.
:::

::: attention Erreur fréquente
Croire $0{,}04$ m plus court parce que le nombre est petit.
:::

## Question 4 : Atteindre deux kilomètres

::: methode
$2$ km $=2\,000$ m.
:::

::: etape
$2\,000-1\,580=420$.
:::

[IMAGE_2]

::: resultat
$420$ m.
:::

::: attention Erreur fréquente
Retirer $1\,580$ de $2$ sans convertir.
:::

::: retenir
Chaque unité vaut dix fois la suivante ; on calcule dans une seule unité.
:::
"""

ETAPES[4063] = r"""
## Question 1 : Trois sachets

::: methode
Tout en milligrammes.
:::

::: etape
$6$ dg $=600$ mg ; $55$ cg $=550$ mg.
:::

[IMAGE:tr4063_q1_corrige]

::: resultat
$450$ mg $<55$ cg $<6$ dg.
:::

::: attention Erreur fréquente
Croire $6$ dg le plus léger parce que $6$ est petit.
:::

## Question 2 : Le panier

::: methode
Tout en grammes.
:::

::: etape
$8$ hg $=800$ g ; $25$ dag $=250$ g ; $800+250=1\,050$.
:::

[IMAGE:tr4063_q2_corrige]

::: resultat
$1\,050$ g, soit $1{,}05$ kg.
:::

::: attention Erreur fréquente
Additionner $8$ et $25$.
:::

## Question 3 : Les chargements

::: methode
Tout en kilogrammes.
:::

::: etape
$1{,}25$ t $=1\,250$ kg ; $1\,250-1\,180=70$.
:::

[IMAGE:tr4063_q3_corrige]

::: resultat
Oui, de $70$ kg.
:::

::: attention Erreur fréquente
Comparer $1{,}25$ et $1\,180$ sans convertir.
:::

## Question 4 : Combien de sachets ?

::: methode
$9$ g en milligrammes.
:::

::: etape
$9$ g $=9\,000$ mg ; $9\,000\div450=20$.
:::

[IMAGE_1]

::: resultat
$20$ sachets.
:::

::: attention Erreur fréquente
Diviser $9$ par $450$.
:::

::: retenir
Pour comparer des masses, on les écrit d'abord dans la même unité.
:::
"""

ETAPES[4064] = r"""
## Question 1 : Le récipient gradué

::: methode
Compter les décilitres.
:::

::: etape
$8$ dL $=0{,}8$ L $=800$ mL.
:::

[IMAGE_2]

::: resultat
$8$ dL ; $0{,}8$ L ; $800$ mL.
:::

::: attention Erreur fréquente
Écrire $8$ L.
:::

## Question 2 : La bouteille

::: methode
Tout en millilitres.
:::

::: etape
$65$ cL $=650$ mL ; $800-650=150$.
:::

::: resultat
Moins : $150$ mL de moins.
:::

::: attention Erreur fréquente
Comparer $65$ et $8$ sans convertir.
:::

## Question 3 : La réserve

::: methode
Tout en litres.
:::

::: etape
$2$ hL $=200$ L ; $3$ daL $=30$ L ; $200+30=230$ ; $250-230=20$.
:::

[IMAGE:tr4064_q3_corrige]

::: resultat
Non : il manque $20$ L.
:::

::: attention Erreur fréquente
Lire $3$ daL comme $3$ L.
:::

## Question 4 : Remplir des verres

::: methode
$8$ dL $=80$ cL.
:::

::: etape
$80\div20=4$.
:::

[IMAGE_3]

::: resultat
$4$ verres.
:::

::: attention Erreur fréquente
Diviser $8$ par $20$.
:::

::: retenir
Des contenances : on convertit avant de comparer.
:::
"""

ETAPES[4069] = r"""
## Question 1 : La première découpe

::: methode
Tout en centimètres.
:::

::: etape
$3{,}6$ m $=360$ cm ; $360-75=285$.
:::

[IMAGE:tr4069_q1_corrige]

::: resultat
Moins de $3$ m : $285$ cm.
:::

::: attention Erreur fréquente
Retirer $75$ à $3{,}6$.
:::

## Question 2 : Cinq morceaux égaux

::: methode
Partager le reste en $5$.
:::

::: etape
$285\div5=57$.
:::

[IMAGE_2]

::: resultat
$57$ cm, soit $0{,}57$ m.
:::

::: attention Erreur fréquente
Partager les $360$ cm au lieu du reste.
:::

## Question 3 : Reconstituer le ruban

::: methode
Réunir tous les morceaux.
:::

::: etape
$57\times5+75=360$.
:::

::: resultat
On retrouve $360$ cm, soit $3{,}6$ m.
:::

::: attention Erreur fréquente
Oublier la première découpe.
:::

## Question 4 : Trois morceaux

::: methode
Partager le reste en $3$.
:::

::: etape
$285\div3=95$.
:::

[IMAGE_3]

::: resultat
$95$ cm.
:::

::: attention Erreur fréquente
Partager les $360$ cm en $3$.
:::

::: retenir
Couper puis partager : on travaille dans une seule unité.
:::
"""

ETAPES[4070] = r"""
## Question 1 : Retirer l'emballage

::: methode
Tout en grammes.
:::

::: etape
$4{,}8$ kg $=4\,800$ g ; $4\,800-650=4\,150$.
:::

[IMAGE:tr4070_q1_corrige]

::: resultat
$4\,150$ g, soit $4{,}15$ kg.
:::

::: attention Erreur fréquente
Retirer $650$ à $4{,}8$.
:::

## Question 2 : Deux caisses pleines

::: methode
Deux caisses pleines, comparées à $9$ kg.
:::

::: etape
$4\,800\times2=9\,600$ g ; $9\,600-9\,000=600$.
:::

::: resultat
Non : $600$ g de trop.
:::

::: attention Erreur fréquente
Oublier de convertir $9$ kg en grammes.
:::

## Question 3 : Alléger les deux caisses

::: methode
Retirer $400$ g à chaque caisse.
:::

::: etape
$9\,600-800=8\,800$ ; $9\,000-8\,800=200$.
:::

[IMAGE_2]

::: resultat
Oui ; il reste une marge de $200$ g.
:::

::: attention Erreur fréquente
Retirer $400$ g une seule fois.
:::

## Question 4 : Les deux caisses vides

::: methode
Deux fois la caisse vide.
:::

::: etape
$650\times2=1\,300$.
:::

[IMAGE_3]

::: resultat
$1\,300$ g, soit $1{,}3$ kg.
:::

::: attention Erreur fréquente
Écrire $13$ kg.
:::

::: retenir
Des masses : on convertit, puis on compare à la charge maximale.
:::
"""

ETAPES[4071] = r"""
## Question 1 : Quatre bouteilles

::: methode
Quatre fois $1{,}5$ L.
:::

::: etape
$4\times1{,}5=6$ ; $6$ L $=600$ cL.
:::

[IMAGE:tr4071_q1_corrige]

::: resultat
$6$ L, soit $600$ cL.
:::

::: attention Erreur fréquente
Écrire $60$ cL.
:::

## Question 2 : La réserve des adultes

::: methode
Retirer la réserve, en centilitres.
:::

::: etape
$600-80=520$.
:::

::: resultat
$520$ cL.
:::

::: attention Erreur fréquente
Retirer $80$ à $6$.
:::

## Question 3 : Servir les enfants

::: methode
Combien de verres de $20$ cL ?
:::

::: etape
$520\div20=26$ ; $25$ verres font $500$ cL ; $520-500=20$.
:::

[IMAGE_2]

::: resultat
$26$ verres : les $25$ enfants sont servis, et il reste $20$ cL.
:::

::: attention Erreur fréquente
Oublier de comparer $26$ verres aux $25$ enfants.
:::

## Question 4 : Une seule bouteille

::: methode
Une bouteille : $150$ cL.
:::

::: etape
$150=20\times7+10$.
:::

[IMAGE_3]

::: resultat
$7$ verres ; il reste $10$ cL.
:::

::: attention Erreur fréquente
Répondre $7{,}5$ verres.
:::

::: retenir
Des contenances : une seule unité, puis un partage.
:::
"""

ETAPES[4073] = r"""
## Question 1 : Faire tout le tour

::: methode
Deux longueurs et deux largeurs.
:::

::: etape
Estimation : $13+8+13+8=42$ ; exact : $12{,}5+8+12{,}5+8=41$.
:::

[IMAGE:tr4073_q1_corrige]

::: resultat
Environ $42$ m ; exactement $41$ m.
:::

::: attention Erreur fréquente
Additionner seulement une longueur et une largeur.
:::

## Question 2 : Laisser le portail libre

::: methode
Retirer le portail, en mètres.
:::

::: etape
$250$ cm $=2{,}5$ m ; $41-2{,}5=38{,}5$.
:::

[IMAGE_2]

::: resultat
$38{,}5$ m.
:::

::: attention Erreur fréquente
Retirer $250$ m.
:::

## Question 3 : Acheter assez de rouleaux

::: methode
Des rouleaux entiers de $10$ m.
:::

::: etape
$3$ rouleaux : $30$ m, trop peu ; $4$ rouleaux : $40$ m ; $40-38{,}5=1{,}5$.
:::

::: resultat
$4$ rouleaux ; il reste $1{,}5$ m.
:::

::: attention Erreur fréquente
Acheter $3$ rouleaux : il manquerait $8{,}5$ m.
:::

## Question 4 : Contrôler le budget

::: methode
Prix des rouleaux, puis budget.
:::

::: etape
$4\times28=112$ ; $120-112=8$.
:::

[IMAGE_3]

::: resultat
Oui ; il reste $8$ €.
:::

::: attention Erreur fréquente
Payer seulement la longueur posée : on achète des rouleaux entiers.
:::

::: retenir
Périmètre, ouverture, rouleaux entiers, budget : dans cet ordre.
:::
"""

# Nombres et unités inséparables, pour toutes les unités du système métrique (verif_301).
_UNITES = r"(?:mm|cm|dm|dam|hm|km|m|mg|cg|dg|dag|hg|kg|g|t|mL|cL|dL|daL|hL|L)\b"
for _k in ETAPES:
    ETAPES[_k] = _re.sub(r"(?<=\$) (?=" + _UNITES + ")", chr(160), ETAPES[_k])

ALT = {
    "cours_conv_long": "Tableau de conversion des longueurs : 1,2 km = 1 200 m.",
    "cours_conv_masse": "Tableau de conversion des masses : 2,5 kg = 2 500 g.",
    "cours_conv_cont": "Tableau de conversion des contenances : 1,5 L = 150 cL = 1 500 mL.",
    "cours_carre": "Carré de 5 cm de côté : périmètre 4 × 5 = 20 cm.",
    "cours_couper": "Ruban de 200 cm : 50 cm coupés, puis trois morceaux de 50 cm.",
    "cours_comparer": "Barres de 800 mm, 750 mm et 820 mm : 0,8 m, 75 cm, 820 mm.",
    "tr4053_enonce": "Un crayon, une pomme et une gourde : quelle mesure est plausible ?",
    "tr4060_enonce": "Parcours en trois tronçons : 1,2 km, 3 hm et 8 dam.",
    "tr4063_enonce": "Trois sachets de graines : 450 mg, 6 dg, 55 cg.",
    "tr4053_q3_corrige": "Graduation de 0 à 80 m : 7,8 m proche de l'estimation 8 m, 78 m dix fois trop.",
    "tr4054_q2_corrige": "52 mm : cinq centimètres et 2 mm, soit 5,2 cm.",
    "tr4054_q3_corrige": "Barres de 52 mm et 56 mm : 4 mm de plus.",
    "tr4058_q1_corrige": "Triangle de côtés 4, 5 et 6 cm : périmètre 15 cm.",
    "tr4060_q2_corrige": "Tableau de conversion : 24 dm = 2,4 m = 240 cm.",
    "tr4060_q3_corrige": "Barres de 35 mm et 40 mm : la vis est plus courte que 0,04 m.",
    "tr4063_q1_corrige": "Tableau : 450 mg, 6 dg = 600 mg, 55 cg = 550 mg.",
    "tr4063_q2_corrige": "800 g de pommes et 250 g de poires : 1 050 g.",
    "tr4063_q3_corrige": "Barres de 1 250 kg et 1 180 kg : 70 kg de plus.",
    "tr4064_q3_corrige": "Cuve de 250 L : 200 L et 30 L, il manque 20 L.",
    "tr4069_q1_corrige": "Ruban de 360 cm : 75 cm coupés, il reste 285 cm.",
    "tr4070_q1_corrige": "Caisse pleine 4 800 g : caisse vide 650 g et fruits 4 150 g.",
    "tr4071_q1_corrige": "Quatre bouteilles de 150 cL : 600 cL.",
    "tr4073_q1_corrige": "Jardin de 12,5 m sur 8 m : périmètre 41 m.",
}
