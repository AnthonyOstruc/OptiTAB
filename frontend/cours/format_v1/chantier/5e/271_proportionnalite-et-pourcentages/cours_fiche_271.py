# -*- coding: utf-8 -*-
# 01/12 : le cours et la fiche du 271 gardent leurs calculs (verif_271_origine les recalcule) ; on ajoute les figures
# de la transition, on retire deux tableaux redessinés en figures, l'exemple du cycliste, et on raccourcit des
# phrases. Repart de la sauvegarde : relançable. Ensuite : finir_textes.py puis transition.py images <dossier>.
from pathlib import Path

ICI = Path(__file__).resolve().parent
SAUVE = ICI / "sauvegardes" / "avant_transition_20261130"
NB = chr(160)

COURS = [
    ("::: objectifs\n- Reconnaître une situation de proportionnalité à l'aide d'un tableau.\n"
     "- Calculer une quatrième proportionnelle : passage par l'unité, coefficient de proportionnalité, propriétés de linéarité.\n"
     "- Exprimer une proportion sous forme de fraction, de nombre décimal ou de pourcentage.\n"
     "- Appliquer un pourcentage : calculer une part, une remise, une augmentation.\n"
     "- Utiliser l'échelle d'un plan ou d'une carte.\n:::\n",
     "::: objectifs\n- Reconnaître la proportionnalité et calculer une quatrième proportionnelle.\n"
     "- Exprimer une proportion en pourcentage ; appliquer un pourcentage (part, remise, hausse).\n"
     "- Utiliser l'échelle d'un plan ou d'une carte.\n:::\n"),
    ("Au marché, un tissu est vendu $6$ € le mètre. Pour $2$ m, on paie $2 \\times 6 = 12$ € ; pour $3{,}5$ m, on paie "
     "$3{,}5 \\times 6 = 21$ €. On obtient toujours le prix en multipliant la longueur par le même nombre, $6$.",
     "Un tissu coûte $6$ € le mètre : $2$ m coûtent $2 \\times 6 = 12$ €, $3{,}5$ m coûtent $3{,}5 \\times 6 = 21$ €. "
     "On multiplie toujours par le même nombre, $6$."),
    ("Calculer, pour chaque colonne, le quotient « nombre du bas $\\div$ nombre du haut » :\n"
     "- si tous les quotients sont égaux, c'est un tableau de proportionnalité, et ce quotient est le coefficient ;\n"
     "- si deux quotients sont différents, ce n'est pas un tableau de proportionnalité.",
     "Dans chaque colonne, on calcule « bas $\\div$ haut ». Tous égaux : proportionnalité, et ce quotient est le "
     "coefficient. Deux différents : pas de proportionnalité."),
    ("Deux grandeurs qui augmentent ensemble ne sont pas forcément proportionnelles.\n"
     "- Un taxi fait payer $4$ € de prise en charge, puis $2$ € par kilomètre : $1$ km coûte $6$ €, mais $2$ km coûtent $8$ €, "
     "et non $12$ €. À cause du montant fixe, le prix n'est pas proportionnel à la distance.\n"
     "- La taille d'un enfant n'est pas proportionnelle à son âge : un enfant de $2$ ans mesure environ $86$ cm, mais il ne "
     "mesurera pas $172$ cm à $4$ ans.\n",
     "Deux grandeurs qui augmentent ensemble ne sont pas forcément proportionnelles : un taxi à $4$ € de prise en charge "
     "puis $2$ € par km coûte $6$ € pour $1$ km, mais $8$ € (et non $12$ €) pour $2$ km.\n"),
    ("Les points du tissu sont alignés avec l'origine : c'est une situation de proportionnalité. Les points du taxi sont "
     "alignés eux aussi, mais leur droite coupe l'axe vertical à $4$ (la prise en charge) et ne passe pas par l'origine : "
     "ce n'est pas une situation de proportionnalité.",
     "Les points du tissu sont alignés avec l'origine : proportionnalité. Ceux du taxi sont alignés sur une droite qui "
     "coupe l'axe vertical à $4$ : pas de proportionnalité."),
    ("- si l'on **multiplie** (ou divise) une valeur d'une grandeur par un nombre, la valeur correspondante de l'autre "
     "grandeur est multipliée (ou divisée) par ce même nombre ;\n"
     "- si l'on **additionne** deux valeurs d'une grandeur, les valeurs correspondantes de l'autre grandeur s'additionnent.",
     "- si l'on **multiplie** (ou divise) une valeur par un nombre, la valeur correspondante est multipliée (ou divisée) "
     "par ce nombre ;\n- si l'on **additionne** deux valeurs, les valeurs correspondantes s'additionnent."),
    ("| Baguettes | $5$ | $15$ | $20$ |\n|---|---|---|---|\n| Prix (€) | $4{,}50$ | $13{,}50$ | $18$ |\n", ""),
    ("On n'ajoute pas un même nombre aux deux lignes. $8$ baguettes, c'est $5 + 3$ baguettes, mais elles ne coûtent pas "
     "$4{,}50 + 3 = 7{,}50$ € : elles coûtent $7{,}20$ €. On **multiplie** une colonne par un nombre ou on **additionne** "
     "deux colonnes.",
     "On n'ajoute pas un même nombre aux deux lignes : $8$ baguettes ($5 + 3$) ne coûtent pas $4{,}50 + 3 = 7{,}50$ €, "
     "mais $7{,}20$ €."),
    ("::: exemple Une allure régulière\nUn cycliste roule à allure régulière : il parcourt $18$ km en $1$ h. La distance "
     "parcourue est proportionnelle à la durée.\n- En $30$ min, la moitié d'une heure : $18 \\div 2 = 9$ km.\n"
     "- En $2$ h $30$ min, soit $2$ h et encore $30$ min : $2 \\times 18 + 9 = 36 + 9 = 45$ km.\n:::\n\n", ""),
    ("soit $36\\,\\%$ des élèves, ou encore $0{,}36$.\n:::\n",
     "soit $36\\,\\%$ des élèves, ou encore $0{,}36$.\n:::\n\n[IMAGE:cours_cent]\n"),
    ("Le club B compte plus de filles ($14$ contre $12$), mais leur proportion est plus grande au club A.\n:::\n",
     "Le club B a plus de filles, mais leur proportion est plus grande au club A.\n:::\n\n[IMAGE:cours_comparer]\n"),
    ("Nouveau loyer : $500 + 10 = 510$ €.\n:::\n", "Nouveau loyer : $500 + 10 = 510$ €.\n:::\n\n[IMAGE:cours_remise]\n"),
    ("- Oublier la quantité de référence : un pourcentage se calcule toujours sur une quantité précise. $10\\,\\%$ de $80$ €",
     "- Oublier la quantité de référence : $10\\,\\%$ de $80$ €"),
    ("| Sur le plan (cm) | $1$ | $4$ | $2$ |\n|---|---|---|---|\n| En réalité (cm) | $1\\,000$ | $4\\,000$ | $2\\,000$ |\n\n", ""),
    ("mesure $300 \\div 1\\,000 = 0{,}3$ cm sur le plan.\n:::\n",
     "mesure $300 \\div 1\\,000 = 0{,}3$ cm sur le plan.\n:::\n\n[IMAGE:cours_echelle_tab]\n"),
]
FICHE = [
    ("::: objectifs\nRetenir l'essentiel : reconnaître une proportionnalité, calculer une quatrième proportionnelle, "
     "utiliser les pourcentages et les échelles.\n:::\n\n", ""),
    ("- Un montant fixe (prise en charge, forfait) empêche la proportionnalité. Taxi à $4$ € de prise en charge plus $2$ € "
     "par km : $1$ km $\\to 6$ €, $2$ km $\\to 8$ € (et non $12$ €).",
     "- Un montant fixe empêche la proportionnalité : taxi à $4$ € puis $2$ € par km, $1$ km $\\to 6$ €, "
     "$2$ km $\\to 8$ € (et non $12$ €)."),
    ("prix payé $68$ €.\n", "prix payé $68$ €.\n\n[IMAGE:cours_remise]\n"),
]
for nom, reps in (("cours_266.txt", COURS), ("fiche_186.txt", FICHE)):
    brut = (SAUVE / nom).read_bytes().decode("utf-8")
    crlf = "\r\n" in brut
    t = brut.replace("\r\n", "\n")
    for a, n in reps:
        tn = t.replace(NB, " ")
        assert tn.count(a) == 1, (nom, a[:60])
        k = tn.index(a)
        t = t[:k] + n + t[k + len(a):]
    (ICI / nom).write_bytes((t.replace("\n", "\r\n") if crlf else t).encode("utf-8"))
    print(nom, len(t))
