# -*- coding: utf-8 -*-
"""Génère la page et deux affiches PDF. Ne pas modifier formulaire.md à la main."""
import json
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
SLUG = "tableau-nombres-1-a-100"
PDF_BASE = f"/ressources-gratuites/tables/{SLUG}"
PDF_DIR = FRONT / "public" / PDF_BASE.lstrip("/")
GRILLES = (list(range(1, 101)), list(range(100)))
assert len(GRILLES[0]) == len(GRILLES[1]) == 100
assert len(set(GRILLES[0])) == len(set(GRILLES[1])) == 100
assert GRILLES[0][46] == 47 and GRILLES[0][56] == 57 and GRILLES[1][40] == 40

INFO = {
    "slug": SLUG,
    "titre": "Tableau des nombres de 1 à 100 à imprimer : CP et CE1",
    "titreCourt": "Nombres de 1 à 100",
    "titreSeo": "Tableau des nombres de 1 à 100 à imprimer : CP, CE1",
    "description": "Tableau des nombres de 1 à 100 et de 0 à 99 à imprimer gratuitement en PDF pour le CP et le CE1. Repérage, dizaines et exemples simples expliqués.",
    "chapo": "Le tableau des nombres de 1 à 100 aide à lire, ranger et repérer les nombres au CP et au CE1. Consultez les deux tableaux, de 1 à 100 et de 0 à 99, et téléchargez-les gratuitement en PDF.",
    "resume": "De 1 à 100 et de 0 à 99 : deux tableaux à imprimer",
    "vignette": "nombres_1_100",
    "theme": "Nombres",
    "niveaux": ["Primaire"],
    "ordre": 1.5,
    "publie": "2026-11-29",
    "modifie": "2026-11-29",
    "motsCles": ["tableau des nombres de 1 à 100", "tableau des nombres 1 à 100 à imprimer", "tableau des nombres CP", "tableau des nombres CE1", "tableau de 0 à 99", "tableau des nombres à imprimer PDF", "tableau de 100 cases", "nombres jusqu'à 100"],
    "figures": [
        {"nom": "nombres_1_100", "alt": "Tableau des nombres de 1 à 100 : dix lignes de dix nombres consécutifs, de 1 à 10 puis de 11 à 20, jusqu’à la dernière ligne de 91 à 100."},
        {"nom": "nombres_0_99", "alt": "Tableau des nombres de 0 à 99 : dix lignes de dix nombres, de 0 à 9 puis de 10 à 19, jusqu’à la dernière ligne de 90 à 99."}
    ],
    "telechargements": [
        {"titre": "Tableau de 1 à 100, une page A4", "libelle": "Télécharger 1 à 100", "pdf": f"{PDF_BASE}/tableau-nombres-1-a-100.pdf"},
        {"titre": "Tableau de 0 à 99, une page A4", "libelle": "Télécharger 0 à 99", "pdf": f"{PDF_BASE}/tableau-nombres-0-a-99.pdf"}
    ],
    "liees": ["tables/table-de-multiplication", "tables/nombres-premiers", "exercices-corriges/nombres-jusqu-a-1000-ce1"],
    "chapitresLies": ["cp/les-nombres-entiers-dizaines-et-unites-de-11-a-20", "cp/les-nombres-entiers-lire-et-ecrire-jusqu-a-59", "cp/les-nombres-entiers-de-60-a-100", "cp/calcul-mental-ajouter-et-soustraire-1-2-ou-des-dizaines"],
    "faq": [
        ["Comment utiliser le tableau des nombres de 1 à 100 ?", "Repérez le nombre puis lisez les cases voisines. Par exemple, 47 est entre 46 et 48 ; dans la même colonne, 57 se trouve dix cases plus loin dans la suite, juste en dessous."],
        ["Que trouve-t-on sous un nombre dans le tableau ?", "Dans ces deux tableaux à dix colonnes, la case située juste en dessous contient le nombre augmenté de 10. Sous 47 se trouve 57. Cette case n’existe pas pour un nombre de la dernière ligne."],
        ["Quelle est la différence entre le tableau de 1 à 100 et celui de 0 à 99 ?", "Le premier commence par 1 et se termine par 100 ; sa première ligne va de 1 à 10. Le second commence par 0 et se termine par 99 ; ses lignes réunissent les nombres de 0 à 9, de 10 à 19, puis les dizaines suivantes."],
        ["Comment reconnaître les dizaines et les unités ?", "Dans 47, le chiffre 4 indique quatre dizaines et le chiffre 7 indique sept unités : 47 = 40 + 7. Dans le tableau de 0 à 99, les nombres de 40 à 49 se trouvent sur la même ligne."],
        ["Comment imprimer le tableau des nombres ?", "Téléchargez gratuitement le PDF souhaité puis imprimez-le sur une feuille A4. Choisissez le tableau de 1 à 100 ou celui de 0 à 99 selon le support utilisé en classe."],
        ["À quel niveau utiliser ce tableau ?", "Le tableau accompagne l’apprentissage des nombres jusqu’à 100 au CP et peut servir de repère au CE1. On adapte la lecture et les questions aux nombres déjà étudiés par l’enfant."]
    ]
}
assert len(INFO["titreSeo"]) <= 65
assert 140 <= len(INFO["description"]) <= 160, len(INFO["description"])

def liste_lignes(nombres):
    result = ["| Ligne | Nombres dans l’ordre |", "|---|---|"]
    for i in range(10):
        row = nombres[10*i:10*(i+1)]
        result.append(f"| De {row[0]} à {row[-1]} | " + ", ".join(map(str, row)) + " |")
    return "\n".join(result)

texte = r"""<!-- optitab:1 -->
::: conseil Par où commencer ?
Au CP, repère d’abord les nombres déjà appris et lis-les dans l’ordre. Au CE1, utilise les lignes et les colonnes pour retrouver un nombre voisin ou ajouter et enlever une dizaine.
:::

Télécharge gratuitement l’affiche de ton choix pour l’imprimer sur une feuille A4 :

[TELECHARGEMENTS]

## I. Le tableau des nombres de 1 à 100 {Primaire}

Voici les nombres de **1 à 100**, rangés dans l’ordre : 10 nombres par ligne et 10 lignes. Pour lire le tableau, on commence en haut à gauche, on avance vers la droite, puis on reprend au début de la ligne suivante.

[IMAGE_1]

Retrouve aussi tous les nombres en texte, ligne par ligne :

{TABLE_1}

::: exemple Trouver un nombre
Cherche **47** : il se trouve dans la ligne de 41 à 50, entre 46 et 48. Dans la même colonne, 37 est juste au-dessus et 57 juste en dessous.
:::

::: attention En fin de ligne
Après 10, on continue par 11 au début de la ligne suivante. À l’intérieur d’une ligne, aller d’une case à droite ajoute 1 ; pour passer de 10 à 11, il faut changer de ligne.
:::

## II. Quelle version à imprimer choisir ? {Primaire}

Choisis l’affiche qui correspond au tableau utilisé en classe. Chaque PDF tient sur une feuille A4 et peut être imprimé gratuitement, sans inscription.

Le premier tableau commence à 1 et se termine à 100. Le second commence à 0 et se termine à 99. Dans les deux cas, il y a **100 cases**.

## III. Lire les lignes et les colonnes {Primaire}

::: methode Se déplacer dans le tableau
1. **Trouver le nombre de départ** : par exemple 47.
2. **À droite**, si une case existe sur la même ligne, lire 48 : c’est 1 de plus.
3. **À gauche**, si une case existe sur la même ligne, lire 46 : c’est 1 de moins.
4. **En dessous**, si une case existe, lire 57 : c’est 10 de plus.
5. **Au-dessus**, si une case existe, lire 37 : c’est 10 de moins.
:::

Ces déplacements vers le haut ou le bas fonctionnent parce que chaque ligne contient exactement 10 nombres. Sur la première ou la dernière ligne, une des cases verticales n’existe pas dans le tableau.

| Je pars de 47 | Je trouve | Je calcule |
|---|---|---|
| Une case à droite | 48 | 47 + 1 = 48 |
| Une case à gauche | 46 | 47 − 1 = 46 |
| Une case en dessous | 57 | 47 + 10 = 57 |
| Une case au-dessus | 37 | 47 − 10 = 37 |

::: attention 10 de plus, ce n’est pas 1 de plus
Sous 47, on trouve 57 et non 48. Pour obtenir 48, on avance d’une case vers la droite. Pour obtenir 57, on descend d’une ligne.
:::

## IV. Le tableau des nombres de 0 à 99 {Primaire}

Certaines classes utilisent une autre présentation : chaque ligne commence par un nombre qui se termine par 0. La première va de **0 à 9**, la suivante de **10 à 19**, puis on continue jusqu’à la ligne de 90 à 99.

[IMAGE_2]

{TABLE_0}

::: exemple Dizaines et unités
Dans **47**, le 4 représente 4 dizaines, soit 40, et le 7 représente 7 unités : 47 = 40 + 7. Dans le tableau de 0 à 99, 47 est sur la ligne de 40 à 49 et dans la colonne des nombres qui se terminent par 7.
:::

::: attention Deux façons de ranger les nombres
Dans le tableau de 1 à 100, la première ligne va de 1 à 10 : elle ne correspond donc pas à une seule dizaine complète. Dans celui de 0 à 99, la première ligne va de 0 à 9. Choisis la présentation habituelle de l’enfant et n’oublie pas que le tableau de 0 à 99 ne contient pas 100.
:::

## V. Comment accompagner l’enfant ? {Primaire}

Au CP, laisse l’enfant suivre la suite avec le doigt et s’arrêter aux nombres déjà étudiés. Demande-lui par exemple de retrouver 17, puis 18. Au CE1, demande-lui de trouver 10 de plus que 47 : il descend d’une ligne et lit 57. Pour aller jusqu’à 1 000, les [exercices corrigés sur les nombres jusqu’à 1 000 de CE1](/ressources-gratuites/exercices-corriges/nombres-jusqu-a-1000-ce1/) ajoutent les centaines.

Pour vérifier la compréhension, tu peux cacher une case, demander le nombre qui manque, puis faire expliquer la réponse. La rangée, la colonne et les nombres voisins servent d’indices. Lire à voix haute aide aussi à distinguer des nombres proches comme 16 et 60.

::: retenir À retenir
- Une ligne contient 10 nombres rangés dans l’ordre.
- Dans une même ligne, une case à droite donne 1 de plus ; une case à gauche donne 1 de moins.
- Dans une même colonne, une case en dessous donne 10 de plus ; une case au-dessus donne 10 de moins.
- Le tableau de 1 à 100 et celui de 0 à 99 contiennent chacun 100 nombres ; ils ne commencent pas au même endroit.
:::
""".replace("{TABLE_1}", liste_lignes(GRILLES[0])).replace("{TABLE_0}", liste_lignes(GRILLES[1]))

def affiche(nombres, titre, nom):
    PDF_DIR.mkdir(parents=True, exist_ok=True)
    fichier = PDF_DIR / nom
    pdf = canvas.Canvas(str(fichier), pagesize=A4, pageCompression=1)
    pdf.setTitle(titre + " - OptiTAB")
    pdf.setAuthor("Équipe pédagogique OptiTAB")
    largeur, hauteur = A4
    navy = colors.HexColor("#122657")
    blue = colors.HexColor("#23489B")
    pale = colors.HexColor("#F2F5FB")
    muted = colors.HexColor("#53647E")
    pdf.setFillColor(blue)
    pdf.setFont("Helvetica-Bold", 11)
    pdf.drawString(45, hauteur - 55, "OptiTAB  |  MATHÉMATIQUES CP · CE1")
    pdf.setFillColor(navy)
    pdf.setFont("Helvetica-Bold", 21)
    pdf.drawString(45, hauteur - 93, titre)
    pdf.setFillColor(muted)
    pdf.setFont("Helvetica", 10.5)
    pdf.drawString(45, hauteur - 114, "Lis les nombres de gauche à droite, puis passe à la ligne suivante.")
    x0, cote = 45, (largeur - 90)/10
    ytop = hauteur - 150
    for r in range(10):
        if r % 2 == 0:
            pdf.setFillColor(pale)
            pdf.rect(x0, ytop-(r+1)*cote, 10*cote, cote, stroke=0, fill=1)
        for col in range(10):
            value = nombres[10*r+col]
            pdf.setFillColor(navy)
            pdf.setFont("Helvetica-Bold", 16)
            pdf.drawCentredString(x0+(col+.5)*cote, ytop-(r+.5)*cote-5.6, str(value))
    pdf.setStrokeColor(colors.HexColor("#CAD4E5"))
    pdf.setLineWidth(.55)
    for i in range(11):
        pdf.line(x0+i*cote, ytop, x0+i*cote, ytop-10*cote)
        pdf.line(x0, ytop-i*cote, x0+10*cote, ytop-i*cote)
    pdf.setStrokeColor(blue)
    pdf.setLineWidth(1)
    pdf.rect(x0, ytop-10*cote, 10*cote, 10*cote, fill=0, stroke=1)
    pdf.setFillColor(navy)
    pdf.setFont("Helvetica-Bold", 10.5)
    pdf.drawString(45, ytop-10*cote-31, "Dans le tableau")
    pdf.setFillColor(muted)
    pdf.setFont("Helvetica", 10)
    pdf.drawString(45, ytop-10*cote-49, "À droite : 1 de plus  ·  En dessous : 10 de plus, si la case existe.")
    pdf.setStrokeColor(colors.HexColor("#DCE3EF"))
    pdf.line(45, 53, largeur-45, 53)
    pdf.setFillColor(muted)
    pdf.setFont("Helvetica", 9)
    pdf.drawString(45, 37, "Ressource gratuite à imprimer  ·  www.optitab.net")
    pdf.showPage()
    pdf.save()
    print("Affiche :", fichier)

affiche(GRILLES[0], "Les nombres de 1 à 100", "tableau-nombres-1-a-100.pdf")
affiche(GRILLES[1], "Les nombres de 0 à 99", "tableau-nombres-0-a-99.pdf")
(ICI / "formulaire.md").write_text("---\n" + json.dumps(INFO, ensure_ascii=False, indent=2) + "\n---\n" + texte.strip() + "\n", encoding="utf-8")
print("Page créée : 2 tableaux de 100 nombres contrôlés.")
