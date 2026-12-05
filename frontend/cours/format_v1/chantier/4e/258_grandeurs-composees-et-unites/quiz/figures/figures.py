# -*- coding: utf-8 -*-
r"""Figures du quiz « Grandeurs composées et unités » (4e, notion 258).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : bleu marine = données, orange = opérations et pièges,
vert foncé = éléments de réponse (corrigés seulement). Tableaux des grandeurs et de proportionnalité, frise et
pile des durées, schéma de trajet, rectangles « puissance × durée », chaînes de conversion, tableau des volumes,
droite des vitesses. Figure du contexte sans vert ; largeur ≤ 7 cm.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig258_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
f, vert, frise, trajet, tableau_volumes = _cours.f, _cours.vert, _cours.frise, _cours.trajet, _cours.tableau_volumes
_chaine, _pile, _droite, _energie_rect = _cours._chaine, _cours._pile, _cours._droite, _cours._energie_rect
VERT, ORANGE = _cours.VERT, _cours.ORANGE   # otGreenDark, otOrange!85!black
I_ = "otInk"

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  noteV/.style={text=otGreenDark,anchor=north west,align=left},
  noteN/.style={text=otInk,anchor=north west,align=left},
  noteO/.style={text=otOrange!85!black,anchor=north west,align=left},
  cel/.style={text=otInk,inner sep=1pt,font=\fontsize{9.5}{11}\selectfont},
  tabT/.style={otNavy,line width=.6pt},
}
"""

FIGURES = {}
DONNEES = {}   # nombres dessinés, relus par verif_quiz.py


def tz(*corps):
    return "\n".join([r"\begin{tikzpicture}[line cap=round,line join=round]", *[c for c in corps if c], r"\end{tikzpicture}"])


def ajoute(fig, *lignes):
    """Ajoute des commandes TikZ à une figure déjà fermée."""
    return fig.replace(r"\end{tikzpicture}", "\n".join(lignes) + "\n" + r"\end{tikzpicture}")


def notes(x, y, lignes, dy=.55):
    """lignes : (texte, style) l'une sous l'autre."""
    return "\n".join(r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(y - dy * i), t) for i, (t, st) in enumerate(lignes))


def tableau(lignes, larg, h=.6, verts=(), oranges=()):
    """Tableau : première ligne en en-tête (fond bleu clair) ; cases « verts » en vert, « oranges » en orange."""
    xs = [0.0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = []
    for i, lig in enumerate(lignes):
        for j, t in enumerate(lig):
            x0, x1, y0, y1 = xs[j], xs[j + 1], -h * i, -h * (i + 1)
            st = "cel"
            if (i, j) in verts:
                s.append(r"\fill[otGreen!14] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0), f(x1), f(y1)))
                st = "cel,text=otGreenDark"
            elif (i, j) in oranges:
                st = "cel,text=otOrange!85!black"
            elif i == 0:
                s.append(r"\fill[otSky] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0), f(x1), f(y1)))
                st = "cel,text=otNavy"
            if t:
                s.append(r"\node[%s] at (%s,%s) {%s};" % (st, f((x0 + x1) / 2), f((y0 + y1) / 2), t))
    bas = -h * len(lignes)
    for i in range(len(lignes) + 1):
        s.append(r"\draw[tabT] (0,%s) -- (%s,%s);" % (f(-h * i), f(xs[-1]), f(-h * i)))
    for x in xs:
        s.append(r"\draw[tabT] (%s,0) -- (%s,%s);" % (f(x), f(x), f(bas)))
    return "\n".join(s), xs[-1], bas


def rect_energie(P, t, Pt, tt, E):
    return tz("\n".join(_energie_rect(P, t, Pt, tt, E)))


# ================================================================== épreuve : le voyage en camping-car
DONNEES["contexte"] = {"km": 306, "duree": "4 h 15 min", "conso": (10, 100), "W": 1800, "debit": 16}
_L = 5.6
FIGURES["x_contexte"] = tz(
    r"\draw[route] (0,0) -- (%s,0);" % f(_L),
    r"\node[geoPoint] at (0,0) {};",
    r"\node[geoPoint] at (%s,0) {};" % f(_L),
    r"\node[anchor=north,text=otInk] at (0,-.2) {maison};",
    r"\node[anchor=north,text=otInk] at (%s,-.2) {camping};" % f(_L),
    r"\draw[cote] (0,.5) -- (%s,.5);" % f(_L),
    r"\draw[otMuted!70,line width=.4pt] (0,.12) -- (0,.62) (%s,.12) -- (%s,.62);" % (f(_L), f(_L)),
    r"\node[anchor=south,text=otInk] at (%s,.64) {aller : $306$ km};" % f(_L / 2),
    r"\draw[fleche] (%s,-.3) -- (%s,-.3);" % (f(_L / 2 - .8), f(_L / 2 + .8)),
    r"\node[anchor=north,text=otInk] at (%s,-.45) {durée : $4$ h $15$ min};" % f(_L / 2),
    r"\node[draw=otNavy,fill=otSky,line width=.8pt,rounded corners=3pt,inner sep=6pt,anchor=north,align=left,text=otInk] at (%s,-1.25) "
    r"{consommation : $10$ L pour $100$ km\\chauffage : $1\,800$ W\\robinet : $16$ L/min};" % f(_L / 2),
)

_t, _w, _b = tableau([["grandeur", "unité", "calcul"],
                      ["vitesse", "km/h", r"distance $\div$ durée"],
                      ["consommation", "L/100 km", r"volume $\div$ distance"],
                      ["débit", "L/min", r"volume $\div$ durée"],
                      ["énergie", "kWh", r"puissance $\times$ durée"]],
                     [2.5, 1.5, 2.8], verts={(4, 0), (4, 1), (4, 2)})
FIGURES["x1_corrige"] = tz(_t, notes(0, _b - .2, [(r"une barre oblique, « par » : un quotient", "noteN"),
                                                  (r"kWh $= $ kW $\times$ h : un produit", "noteV")]))

FIGURES["x2_corrige"] = frise(1, 5.6, 5, [0, .25, .5, .75, 1],
                              [r"$4$ h", r"", r"$4{,}5$ h", r"$4{,}75$ h", r"$5$ h"],
                              [r"$0$ min", r"$15$ min", r"$30$ min", r"$45$ min", r"$60$ min"],
                              marque=(.25, r"$4$ h $15$ min $= 4{,}25$ h", (0, r"$\dfrac{15}{60} = 0{,}25$ h")))

FIGURES["x3_corrige"] = trajet(r"$4$ h $15$ min $= 4{,}25$ h", r"$306$ km", vert(r"$v = \dfrac{306}{4{,}25} = 72$ km/h"),
                               L_cm=4.2, noms=(r"\text{maison}", r"\text{camping}"))

DONNEES["x4"] = [(1.5, 90, 135), (3, 57, 171)]
_t, _w, _b = tableau([["étape", "durée", "vitesse", "distance"],
                      ["1", r"$1{,}5$ h", r"$90$ km/h", r"$135$ km"],
                      ["2", r"$3$ h", r"$57$ km/h", r"$171$ km"],
                      ["total", r"$4{,}5$ h", r"$68$ km/h", r"$306$ km"]],
                     [1.2, 1.3, 1.8, 1.7], verts={(1, 3), (2, 3), (3, 1), (3, 2), (3, 3)})
FIGURES["x4_corrige"] = tz(_t, notes(0, _b - .2, [(r"$v = 306 \div 4{,}5 = 68$ km/h", "noteV"),
                                                  (r"et non $(90 + 57) \div 2 = 73{,}5$ km/h", "noteO")]))

_t, _w, _b = tableau([["distance (km)", "$100$", "$306$"],
                      ["carburant (L)", "$10$", r"$30{,}6$"]],
                     [2.6, 1.3, 1.3], verts={(1, 2)})
FIGURES["x5_corrige"] = tz(_t, notes(0, _b - .2, [(r"$306 \div 100 = 3{,}06$ et $10 \times 3{,}06 = 30{,}6$ L", "noteV"),
                                                  (r"soit $0{,}1$ L par kilomètre", "noteN")]))

FIGURES["x6_corrige"] = ajoute(
    rect_energie(1.8, 7 / 3, r"$1{,}8$ kW", r"$2$ h $20$ min $= \dfrac{7}{3}$ h", r"$E = 1{,}8 \times \dfrac{7}{3} = 4{,}2$ kWh"),
    notes(0, -1.3, [(r"$1\,800$ W $= 1{,}8$ kW ; $20$ min $= \dfrac{1}{3}$ h", "noteN")]))

FIGURES["x7_corrige"] = _chaine([r"$16$ L/min", r"$960$ L/h", r"$0{,}96$ m³/h"], [r"$\times 60$", r"$\div 1\,000$"],
                                note=r"$1$ h $= 60$ min ; $1$ m³ $= 1\,000$ L", dx=2.55)

FIGURES["x8_corrige"] = ajoute(
    _droite(0, 14, .42, [0, 2, 4, 6, 8, 10, 12, 14], lambda v: "$%d$" % v,
            [(10, r"limite : $10$ km/h", ORANGE, .7, "south"), (12.6, r"$12{,}6$ km/h", VERT, .15, "south")],
            legende=r"$3{,}5$ m/s $= 3{,}5 \times 3{,}6 = 12{,}6$ km/h"),
    notes(-.2, -1.15, [(r"$12{,}6 > 10$ : la limite est dépassée", "noteV"), (r"vitesses en km/h", "noteN")]))

# ================================================================== quiz 1 : quotients et produits, durées
FIGURES["a1_corrige"] = tz(
    r"\node[text=otGreenDark,anchor=west] at (0,0) {$\text{débit} = \dfrac{\text{volume (L)}}{\text{durée (min)}}$};",
    notes(0, -.85, [(r"L/min : « litres par minute »", "noteN"), (r"« par » signifie « divisé par »", "noteN")]))

_t, _w, _b = tableau([["unité", "calcul", "grandeur"],
                      ["km/h", r"km $\div$ h", "quotient"],
                      ["kWh", r"kW $\times$ h", "produit"]],
                     [1.6, 1.8, 1.9], verts={(2, 1), (2, 2)})
FIGURES["a2_corrige"] = tz(_t, notes(0, _b - .2, [(r"kWh se lit « kilowatt-heure », sans « par »", "noteN"),
                                                  (r"énergie : $E = P \times t$", "noteV")]))

_t, _w, _b = tableau([["grandeur", "unité"],
                      ["vitesse", "m/s"],
                      ["débit", "m³/h"],
                      ["masse volumique", "g/cm³"],
                      ["activité d'un bus", "passagers-kilomètres"]],
                     [2.9, 3.4], verts={(i, 1) for i in range(1, 5)})
FIGURES["a3_corrige"] = tz(_t, notes(0, _b - .2, [(r"vitesse, débit : divisés par une durée", "noteN"),
                                                  (r"masse volumique : divisée par un volume", "noteN"),
                                                  (r"passagers $\times$ distance : un produit", "noteN")]))

FIGURES["a4_corrige"] = _pile([(r"$3{,}45$ h", "otNavy"), (r"$3$ h $+$ $0{,}45$ h", "otNavy"), (r"$3$ h $27$ min", VERT)],
                              [r"séparer la partie entière", r"$0{,}45 \times 60 = 27$ min"])

DONNEES["a5"] = [("1,2", 72), ("2/3", 40), ("0,4", 24), ("3,58", 215), ("1,83", 110)]
_t, _w, _b = tableau([["heures décimales", "heures et minutes"],
                      [r"$1{,}2$ h", r"$1$ h $12$ min"],
                      [r"$\dfrac{2}{3}$ h", r"$40$ min"],
                      [r"$0{,}4$ h", r"$24$ min"],
                      [r"$\approx 3{,}58$ h", r"$3$ h $35$ min"],
                      [r"$\approx 1{,}83$ h", r"$1$ h $50$ min"]],
                     [2.9, 2.9], h=.8, verts={(i, j) for i in (1, 2, 3) for j in (0, 1)}, oranges={(4, 0), (5, 0)})
FIGURES["a5_corrige"] = tz(_t, notes(0, _b - .2, [(r"$\times 60$ : des heures vers les minutes", "noteN"),
                                                  (r"$3$ h $35$ min $\neq 3{,}35$ h ; $1$ h $50$ min $\neq 1{,}5$ h", "noteO")]))

# ================================================================== quiz 2 : vitesse, autres grandeurs quotients
_t, _w, _b = tableau([["durée (h)", "$4$", "$1$"],
                      ["distance (km)", "$92$", "$23$"]],
                     [2.6, 1.2, 1.2], verts={(1, 2)})
FIGURES["b1_corrige"] = tz(_t, notes(0, _b - .2, [(r"$92 \div 4 = 23$ : $23$ km en $1$ h", "noteV"),
                                                  (r"$v = \dfrac{d}{t} = 23$ km/h", "noteV")]))

DONNEES["b2"] = [(60, 300), (5, 25), (25, 125)]
_t, _w, _b = tableau([["durée (min)"] + ["$%d$" % m for m, _ in DONNEES["b2"]],
                      ["distance (km)"] + ["$%d$" % d for _, d in DONNEES["b2"]]],
                     [2.6, 1.1, 1.1, 1.1], verts={(1, 3)})
FIGURES["b2_corrige"] = tz(_t, notes(0, _b - .2, [(r"$60 \div 12 = 5$ min et $300 \div 12 = 25$ km", "noteN"),
                                                  (r"$25$ min $= 5 \times 5$ min : $5 \times 25 = 125$ km", "noteV")]))

_t, _w, _b = tableau([["volume (m³)", r"$0{,}5$", "$1$"],
                      ["masse (kg)", r"$1\,300$", r"$2\,600$"]],
                     [2.4, 1.3, 1.5], verts={(1, 2)})
FIGURES["b3_corrige"] = tz(_t, notes(0, _b - .2, [(r"$\rho = 1\,300 \div 0{,}5 = 2\,600$ kg/m³", "noteV"),
                                                  (r"deux fois $0{,}5$ m³ font $1$ m³", "noteN")]))

FIGURES["b4_corrige"] = _chaine([r"$420$ L", r"$35$ min"], [r"$\div\ 12$ L/min"], note=r"contrôle : $12 \times 35 = 420$ L", dx=3.4)

_t, _w, _b = tableau([["calcul", "résultat"],
                      [r"$4\,800 \div 16$", r"$300$ hab/km²"],
                      [r"$2{,}5 \times 2{,}4$", r"$6$ L"],
                      [r"$12 \div 9$ (en min)", r"$1$ min $20$ s"],
                      [r"$11{,}40 \times 0{,}25$", r"$2{,}85$ €"],
                      [r"$19{,}3 \times 3$", r"$57{,}9$ g"]],
                     [3.0, 2.6], verts={(1, 1), (2, 1), (3, 1)}, oranges={(4, 1), (5, 1)})
FIGURES["b5_corrige"] = tz(_t, notes(0, _b - .2, [(r"$\dfrac{12}{9} = \dfrac{4}{3}$ min $= 1$ min $+$ $\dfrac{1}{3}$ min", "noteN"),
                                                  (r"beurre et or : affirmations fausses", "noteO")], dy=.85))

# ================================================================== quiz 3 : grandeurs produits, conversions
FIGURES["c1_corrige"] = ajoute(
    rect_energie(1.2, 2.4, r"$40$ W", r"$6$ h", r"$40 \times 6 = 240$ Wh"),
    notes(0, -1.0, [(r"$240$ Wh $= 0{,}24$ kWh", "noteV"), (r"$1$ kWh $= 1\,000$ Wh", "noteN")]))

FIGURES["c2_corrige"] = tableau_volumes([[(2, "0{,}", I_), (3, "2", I_), (4, "5", I_), (5, "0", VERT)]],
                                        vert(r"$0{,}25$ m³ $= 250$ dm³ $= 250$ L"))

FIGURES["c3_corrige"] = ajoute(
    _pile([(r"$63$ km/h", "otNavy"), (r"$63\,000$ m en $3\,600$ s", "otNavy"), (r"$17{,}5$ m/s", VERT)],
          [r"$1$ km $= 1\,000$ m ; $1$ h $= 3\,600$ s", r"$63\,000 \div 3\,600 = 17{,}5$"], dy=1.2),
    r"\node[anchor=north,text=otGreenDark] at (0,-2.85) {raccourci : $63 \div 3{,}6 = 17{,}5$};")

_t, _w, _b = tableau([["volume", "en litres"],
                      [r"$3{,}2$ m³", r"$3\,200$ L"],
                      [r"$650$ cm³", r"$0{,}65$ L"],
                      [r"$3$ dm³", r"$3$ L"],
                      [r"$4\,200$ mL", r"$4{,}2$ L"]],
                     [2.4, 2.4], verts={(i, 1) for i in range(1, 5)})
FIGURES["c4_corrige"] = tz(_t, notes(0, _b - .2, [(r"$1$ m³ $= 1\,000$ L ; $1$ dm³ $= 1$ L", "noteN"),
                                                  (r"$1$ cm³ $= 1$ mL ; $1$ L $= 1\,000$ mL", "noteN")]))

DONNEES["c5"] = [("plaque", 2.4, 0.75, 1.8), ("aspirateur", 0.8, 1.5, 1.2), ("ampoule", 0.008, 1000, 8), ("radiateur", 1.2, 0.5, 0.6)]
_t, _w, _b = tableau([["appareil", r"$P$ (kW) $\times$ $t$ (h)", "énergie"],
                      ["plaque", r"$2{,}4 \times 0{,}75$", r"$1{,}8$ kWh"],
                      ["aspirateur", r"$0{,}8 \times 1{,}5$", r"$1{,}2$ kWh"],
                      ["ampoule", r"$0{,}008 \times 1\,000$", r"$8$ kWh"],
                      ["radiateur", r"$1{,}2 \times 0{,}5$", r"$0{,}6$ kWh"]],
                     [1.9, 2.9, 1.7], verts={(1, 2), (3, 2)}, oranges={(2, 2), (4, 2)})
FIGURES["c5_corrige"] = tz(_t, notes(0, _b - .2, [(r"aspirateur et radiateur : affirmations fausses", "noteO"),
                                                  (r"train : $300 \times 120 = 36\,000$ passagers-kilomètres", "noteV")]))
