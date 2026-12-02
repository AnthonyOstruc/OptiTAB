# -*- coding: utf-8 -*-
r"""Figures de la notion 141 (6e : angles et bissectrices), style des livres.

Compilation : python outils/figures_livre.py <dossier_notion>

Conventions (reprises de la notion de 5e 273) :
- traits des figures en bleu marine ; angles DONNÉS en orange dans les énoncés ;
- dans les corrigés, angles trouvés, lectures et constructions en vert foncé
  (otGreenDark) ; une erreur d'élève en rouge ;
- angles égaux codés par le même nombre de petits traits sur leurs arcs ;
- rapporteur dessiné degré par degré (deux graduations, intérieure et extérieure) ;
  énoncé : l'angle seul sur le rapporteur ; corrigé : la lecture en vert (chemin de
  lecture depuis le bon zéro, point de lecture, mesure).

Toutes les figures sont construites en vraie grandeur (cm) à partir des mesures.
Chaque arc qui porte une mesure est enregistré dans DONNEES (sommet, un point de
chaque côté, mesure annoncée) ; verif_141.py recalcule avec sympy l'angle
réellement dessiné et le compare à la mesure écrite. Les lectures au rapporteur
(direction du côté, graduation lue) et les alignements sont aussi enregistrés.
"""
import math

PREAMBULE_EXTRA = r"""
\tikzset{
  lab/.style={text=otInk,inner sep=0pt},
  txt/.style={font=\otMedium\fontsize{9}{11}\selectfont,inner sep=0pt},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otMuted,inner sep=0pt},
  grad/.style={font=\otRegular\fontsize{8}{9.5}\selectfont,text=otMuted,inner sep=0pt},
  heure/.style={font=\otMedium\fontsize{9}{10}\selectfont,text=otInk,inner sep=0pt},
  rep/.style={otGreenDark,line width=1.1pt,line join=round},
  aide/.style={otGreenDark,line width=.8pt,dash pattern=on 4pt off 2.5pt},
  constr/.style={otGreenDark,line width=.6pt},
  faux/.style={otRed!85!black,line width=1pt,dash pattern=on 4pt off 2.5pt},
  bord/.style={otMuted,line width=.6pt},
  tic/.style={otMuted,line width=.35pt},
}
"""

OR = "otOrange!90!black"
VE = "otGreenDark"
NA = "otNavy"
RG = "otRed!85!black"
GR = "otMuted"

FIGURES = {}
DONNEES = {}


# ====================================================================== outils
def f(v):
    s = ("%.3f" % v).rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def pol(p, L, deg):
    a = math.radians(deg)
    return (p[0] + L * math.cos(a), p[1] + L * math.sin(a))


def direc(p, q):
    return math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))


def deg(v):
    return r"$%s^{\circ}$" % v


def vert(t):
    return r"\textcolor{otGreenDark}{%s}" % t


class Fig:
    """Figure TikZ en cm. Les arcs portant une mesure sont enregistrés pour verif_141.py."""

    def __init__(self, nom):
        self.ident = nom
        self.s = []
        self.d = DONNEES.setdefault(nom, {"angles": [], "lectures": [], "alignes": [], "egaux": []})

    def P(self, p):
        return "(%s,%s)" % (f(p[0]), f(p[1]))

    def add(self, *l):
        self.s += list(l)

    def code(self):
        FIGURES[self.ident] = "\n".join([r"\begin{tikzpicture}[line cap=round,line join=round]"]
                                      + self.s + [r"\end{tikzpicture}"])
        return FIGURES[self.ident]

    # ---------------------------------------------------------------- tracés
    def seg(self, p, q, style="geoTrait"):
        self.add(r"\draw[%s] %s -- %s;" % (style, self.P(p), self.P(q)))

    def texte(self, p, txt, anchor="center", style="lab", coul=None):
        c = (",text=%s" % coul) if coul else ""
        self.add(r"\node[%s%s,anchor=%s] at %s {%s};" % (style, c, anchor, self.P(p), txt))

    def nom(self, p, txt, ang, d=0.14, coul="otInk"):
        """Étiquette posée à distance d de p, dans la direction ang (ancre opposée)."""
        q = pol(p, d, ang)
        noms = ["west", "south west", "south", "south east", "east", "north east", "north", "north west"]
        anc = noms[int(round((ang % 360) / 45)) % 8]
        self.add(r"\node[lab,text=%s,anchor=%s] at %s {%s};" % (coul, anc, self.P(q), txt))

    def pt(self, p, txt=None, ang=90, d=0.15, coul=NA, tc="otInk"):
        self.add(r"\fill[%s] %s circle (1.8pt);" % (coul, self.P(p)))
        if txt:
            self.nom(p, "$%s$" % txt, ang, d, tc)

    def croix(self, p, coul=VE, s=0.09):
        """Petite croix de repère (trait de construction)."""
        self.add(r"\draw[%s,line width=.9pt] %s -- %s %s -- %s;"
                 % (coul, self.P((p[0] - s, p[1] - s)), self.P((p[0] + s, p[1] + s)),
                    self.P((p[0] - s, p[1] + s)), self.P((p[0] + s, p[1] - s))))

    def bout(self, p, t, txt, coul="otInk", d=0.1):
        """Nom écrit dans le prolongement d'une demi-droite (au-delà de p, direction t)."""
        self.nom(p, txt, t, d, coul)

    # ---------------------------------------------------------------- angles
    def arc(self, o, p, q, r=0.45, txt=None, n=1, coul=OR, plein=True, lr=None, am=None,
            val=None, op=.16, marques=0, pm=0.5):
        """Angle de sommet o, de [op) à [oq) dans le sens direct ; texte sur la bissectrice
        (ou dans la direction am) à la distance lr ; val = mesure annoncée (contrôlée) ;
        marques = nombre de petits traits de codage (angles égaux)."""
        a1, a2 = direc(o, p), direc(o, q)
        sw = (a2 - a1) % 360
        assert 0 < sw <= 180.0001, (self.ident, sw)
        a2 = a1 + sw
        if val is not None:
            self.d["angles"].append((o, p, q, val))
        if plein:
            self.add(r"\fill[%s,opacity=%s] %s -- %s arc (%s:%s:%s) -- cycle;"
                     % (coul, op, self.P(o), self.P(pol(o, r, a1)), f(a1), f(a2), f(r)))
        for i in range(n):
            rr = r + 0.075 * i
            self.add(r"\draw[%s,line width=.8pt] %s arc (%s:%s:%s);"
                     % (coul, self.P(pol(o, rr, a1)), f(a1), f(a2), f(rr)))
        if marques:
            m = a1 + sw * pm
            ecart = min(5.0, sw / 6)
            for k in range(marques):
                t = m + (k - (marques - 1) / 2) * ecart
                self.seg(pol(o, r - 0.09, t), pol(o, r + 0.09, t), "%s,line width=.8pt" % coul)
        if txt:
            if am is None:
                am = a1 + sw / 2
            if lr is None:
                lr = max(r + 0.075 * (n - 1) + 0.3, 0.36 / math.sin(math.radians(max(sw, 8) / 2)))
                lr = min(lr, r + 1.2)
            self.add(r"\node[lab,text=%s,anchor=center] at %s {%s};" % (coul, self.P(pol(o, lr, am)), txt))
        return sw

    def droit(self, o, t1, t2, s=0.24, coul=NA):
        """Codage d'angle droit en o entre les directions t1 et t2."""
        u, v = pol(o, s, t1), pol(o, s, t2)
        w = (u[0] + v[0] - o[0], u[1] + v[1] - o[1])
        self.add(r"\draw[%s,line width=.6pt] %s -- %s -- %s;" % (coul, self.P(u), self.P(w), self.P(v)))

    def aligne(self, *pts):
        self.d["alignes"].append(pts)

    def egaux(self, *triplets):
        """Angles annoncés égaux (codés pareil) : liste de (o, p, q)."""
        self.d["egaux"].append(triplets)


def legende(F, p, txt, coul="otMuted"):
    F.texte(p, txt, "north", "petit", coul)


def titre(F, p, txt, coul=NA):
    F.texte(p, txt, "south", "txt", coul)


# ====================================================================== rapporteur
R_RAP = 3.4


def rapporteur(F, R=R_RAP, lab_ext=0.5, lab_int=0.95):
    """Rapporteur centré en (0,0), ligne du zéro sur l'axe horizontal.
    Graduation extérieure : 0 à droite ; graduation intérieure : 0 à gauche.
    Traits degré par degré, nombres de 20 en 20 (lisibles sur téléphone)."""
    O = (0.0, 0.0)
    F.add(r"\fill[otSky,opacity=.55] (%s,0) arc (0:180:%s) -- (%s,-.22) -- (%s,-.22) -- cycle;"
          % (f(R), f(R), f(-R), f(R)))
    F.add(r"\draw[bord] (%s,-.22) -- (%s,0) arc (0:180:%s) -- (%s,-.22) -- cycle;"
          % (f(R), f(R), f(R), f(-R)))
    F.add(r"\draw[bord] (%s,0) arc (0:180:%s);" % (f(R - 1.35), f(R - 1.35)))
    for t in range(0, 181):
        L = 0.3 if t % 10 == 0 else (0.2 if t % 5 == 0 else 0.11)
        F.seg(pol(O, R, t), pol(O, R - L, t), "tic")
    for t in range(0, 181, 20):
        for rr, v in ((R - lab_ext, t), (R - lab_int, 180 - t)):
            p = pol(O, rr, t)
            if t in (0, 180):   # graduations 0 et 180 : au-dessus de la ligne du zéro
                F.texte((p[0], 0.2), str(v), "center", "grad")
            else:
                F.texte(p, str(v), "center", "grad")
    F.seg((0, 0), (0, 0.32), "tic")
    F.seg((-0.18, 0), (0.18, 0), "tic")


def lecture(F, t_zero, t, R=R_RAP):
    """Chemin de lecture en vert : du zéro (côté t_zero = 0 ou 180) jusqu'au côté de direction t,
    le long de la graduation utilisée (extérieure si le zéro est à droite, intérieure sinon)."""
    O = (0.0, 0.0)
    if t_zero == 0:
        rr, a, b, val = R + 0.13, 0, t, t
    else:
        rr, a, b, val = R - 1.35, 180, t, 180 - t
    F.add(r"\draw[%s,line width=1.6pt,-{Stealth[length=2.2mm]}] %s arc (%s:%s:%s);"
          % (VE, F.P(pol(O, rr, a)), f(a), f(b), f(rr)))
    F.add(r"\fill[%s] %s circle (2.3pt);" % (VE, F.P(pol(O, rr if t_zero == 0 else R - 1.35, t))))
    F.d["lectures"].append((t_zero, t, val))
    return val


def fig_rapporteur(nom, t_x, t_y, val, corr=False, x="x", y="y", som="O", coulA=OR, montre=False,
                   marque=None, cote=None, am=None):
    """Angle posé sur le rapporteur : [Ox) sur la ligne du zéro (direction t_x = 0 ou 180), [Oy) en t_y.
    corr : lecture en vert. marque : direction d'une croix de construction (rapporteur pour construire)."""
    F = Fig(nom)
    R = R_RAP
    O = (0.0, 0.0)
    rapporteur(F, R)
    X = pol(O, R + 0.55, t_x)
    F.seg(O, X, "geoTrait,line width=1.1pt")
    F.bout(X, t_x, "$%s$" % x)
    if t_y is not None:
        Y = pol(O, R + 0.75, t_y)
        F.seg(O, Y, "geoTrait,line width=1.1pt" if not cote else cote)
        F.bout(Y, t_y, "$%s$" % y, coul=("otInk" if not cote else VE))
        p, q = (X, Y) if (t_y - t_x) % 360 <= 180 else (Y, X)
        coul = VE if corr else coulA
        F.arc(O, p, q, 0.55, (vert(deg(val)) if corr else (deg(val) if montre else None)), 1, coul, True,
              lr=1.05, val=val, am=am)
        if corr:
            lu = lecture(F, t_x, t_y)
            assert lu == val, (nom, lu, val)
    F.pt(O)
    F.nom((0, -0.22), "$%s$" % som, 270, 0.1)
    return F


# ====================================================================== COURS
def cours_angle():
    F = Fig("cours_angle")
    O = (0.0, 0.0)
    tx, ty = 8, 62
    X, Y = pol(O, 4.2, tx), pol(O, 3.4, ty)
    A, B = pol(O, 2.9, tx), pol(O, 2.3, ty)
    F.seg(O, X)
    F.seg(O, Y)
    F.arc(O, X, Y, 0.65, None, 1, OR)
    F.pt(O)
    F.nom(O, "$O$", 225, 0.14)
    F.pt(A)
    F.nom(A, "$A$", tx - 90, 0.18)
    F.pt(B)
    F.nom(B, "$B$", ty + 90, 0.18)
    F.bout(X, tx, "$x$")
    F.bout(Y, ty, "$y$")
    F.texte(pol(O, 0.55, 200), "sommet", "east", "petit", NA)
    F.texte(pol(O, 3.75, tx - 9), r"côté $[Ox)$", "north", "petit", NA)
    F.texte(pol(O, 3.05, ty + 13), r"côté $[Oy)$", "east", "petit", NA)
    return F.code()


def panneau_nature(F, c, kind):
    """Petit angle type centré autour de c (sommet en c)."""
    L = 1.25
    if kind == "nul":
        X = pol(c, L, 0)
        F.seg(c, X, "geoTrait,line width=1.4pt")
        F.pt(c)
        F.nom(X, "$x$", 60, 0.12)
        F.nom(X, "$y$", -60, 0.12)
    elif kind == "plein":
        X = pol(c, L, 0)
        F.seg(c, X)
        F.add(r"\draw[%s,line width=.8pt,-{Stealth[length=1.6mm]}] %s arc (2:352:0.42);" % (OR, F.P(pol(c, 0.42, 2))))
        F.pt(c)
    elif kind == "plat":
        X, Y = pol(c, L, 0), pol(c, L, 180)
        F.seg(Y, X)
        F.arc(c, X, Y, 0.45, None, 1, OR)
        F.pt(c)
    else:
        w = {"aigu": 45, "droit": 90, "obtus": 128}[kind]
        X, Y = pol(c, L, 0), pol(c, L, w)
        F.seg(c, X)
        F.seg(c, Y)
        if kind == "droit":
            F.droit(c, 0, 90, 0.26, OR)
        else:
            F.arc(c, X, Y, 0.42, None, 1, OR)
        F.pt(c)


def cours_natures():
    F = Fig("cours_natures")
    cases = [("nul", (0.3, 0.0), r"$0^{\circ}$"),
             ("aigu", (3.9, 0.0), r"entre $0^{\circ}$ et $90^{\circ}$"),
             ("droit", (0.3, -2.45), r"$90^{\circ}$"),
             ("obtus", (4.2, -2.45), r"entre $90^{\circ}$ et $180^{\circ}$"),
             ("plat", (1.0, -4.6), r"$180^{\circ}$"),
             ("plein", (4.35, -4.6), r"$360^{\circ}$")]
    for kind, c, txt in cases:
        panneau_nature(F, c, kind)
        cx = c[0] + {"nul": 0.62, "aigu": 0.62, "droit": 0.62, "obtus": 0.25, "plat": 0.0, "plein": 0.62}[kind]
        dy = 0.62 if kind == "plein" else 0.35
        F.add(r"\node[petit,text=otInk,anchor=north,align=center] at %s {{\otMedium %s}\\%s};"
              % (F.P((cx, c[1] - dy)), kind, txt))
    return F.code()


def cours_comparer():
    """Deux angles égaux : côtés de longueurs différentes, même codage."""
    F = Fig("cours_comparer")
    A = (0.0, 0.0)
    X1, Y1 = pol(A, 3.6, 5), pol(A, 3.6, 43)
    F.seg(A, X1)
    F.seg(A, Y1)
    F.arc(A, X1, Y1, 0.6, None, 1, OR, marques=1)
    F.pt(A, "A", 205, 0.16)
    B = (5.0, 0.3)
    X2, Y2 = pol(B, 1.5, 120), pol(B, 1.5, 158)
    F.seg(B, X2)
    F.seg(B, Y2)
    F.arc(B, X2, Y2, 0.6, None, 1, OR, marques=1)
    F.pt(B, "B", -41, 0.16)
    F.egaux((A, X1, Y1), (B, X2, Y2))
    F.add(r"\node[petit,anchor=north,align=center] at (2.6,-0.35) {$\widehat{A} = \widehat{B}$ : même ouverture,\\côtés de longueurs différentes};")
    return F.code()


def cours_rapporteur():
    F = fig_rapporteur("cours_rapporteur", 180, 28, 152, corr=True)
    return F.code()


def cours_construire():
    """Construire 70° : repère (croix) à 70 sur la graduation qui part de 0 sur [Ox), puis [Oy)."""
    F = fig_rapporteur("cours_construire", 0, 70, 70, corr=True, cote="rep")
    F.croix(pol((0, 0), R_RAP + 0.35, 70))
    return F.code()


def cours_adjacents():
    F = Fig("cours_adjacents")
    # adjacents
    O = (0.0, 0.0)
    A, B, C = pol(O, 2.2, 0), pol(O, 2.2, 40), pol(O, 2.2, 95)
    for P in (A, B, C):
        F.seg(O, P)
    F.seg(O, B, "geoTrait,line width=1.7pt")
    F.arc(O, A, B, 0.62, None, 1, OR)
    F.arc(O, B, C, 0.62, None, 1, VE)
    F.pt(O, "O", 240, 0.16)
    F.nom(A, "$A$", 0, 0.1)
    F.nom(B, "$B$", 40, 0.1)
    F.nom(C, "$C$", 95, 0.1)
    legende(F, (1.0, -0.42), "adjacents")
    # non adjacents
    O2 = (3.7, 0.0)
    A2, B2, C2 = pol(O2, 2.2, 0), pol(O2, 2.2, 40), pol(O2, 2.2, 95)
    for P in (A2, B2, C2):
        F.seg(O2, P)
    F.arc(O2, A2, B2, 0.5, None, 1, OR)
    F.arc(O2, A2, C2, 0.85, None, 1, VE, plein=False)
    F.pt(O2, "O", 240, 0.16)
    F.nom(A2, "$A$", 0, 0.1)
    F.nom(B2, "$B$", 40, 0.1)
    F.nom(C2, "$C$", 95, 0.1)
    legende(F, (4.7, -0.42), "non adjacents")
    # supplémentaires adjacents
    O3 = (3.0, -3.55)
    A3, B3, C3 = pol(O3, 2.4, 0), pol(O3, 2.4, 65), pol(O3, 2.4, 180)
    F.seg(C3, A3)
    F.seg(O3, B3)
    F.arc(O3, A3, B3, 0.6, deg(65), 1, OR, lr=1.05, val=65)
    F.arc(O3, B3, C3, 0.5, deg(115), 1, VE, lr=0.95, val=115)
    F.pt(O3, "O", 270, 0.16)
    F.nom(A3, "$A$", 0, 0.1)
    F.nom(B3, "$B$", 65, 0.1)
    F.nom(C3, "$C$", 180, 0.1)
    F.aligne(C3, O3, A3)
    legende(F, (O3[0], O3[1] - 0.4), r"supplémentaires : $65^{\circ} + 115^{\circ} = 180^{\circ}$")
    return F.code()


def cours_opposes():
    F = Fig("cours_opposes")
    O = (0.0, 0.0)
    B, C, A, D = pol(O, 2.4, 0), pol(O, 2.4, 50), pol(O, 2.4, 180), pol(O, 2.4, 230)
    F.seg(A, B)
    F.seg(D, C)
    F.arc(O, B, C, 0.62, deg(50), 1, OR, val=50, marques=1, lr=1.12)
    F.arc(O, A, D, 0.62, deg(50), 1, OR, val=50, marques=1, lr=1.12)
    F.arc(O, C, A, 0.55, deg(130), 1, VE, lr=1.05, val=130, marques=2, pm=0.72, am=150)
    F.arc(O, D, B, 0.55, deg(130), 1, VE, lr=1.05, val=130, marques=2, pm=0.72, am=330)
    F.egaux((O, B, C), (O, A, D))
    F.egaux((O, C, A), (O, D, B))
    F.pt(O)
    F.nom(O, "$O$", 112, 0.17)
    for P, n, t in ((A, "A", 180), (B, "B", 0), (C, "C", 50), (D, "D", 230)):
        F.nom(P, "$%s$" % n, t, 0.1)
    F.aligne(A, O, B)
    F.aligne(C, O, D)
    return F.code()


def cours_bissectrice():
    F = Fig("cours_bissectrice")
    O = (0.0, 0.0)
    tx, ty = 10, 90
    X, Y, Z = pol(O, 3.4, tx), pol(O, 3.4, ty), pol(O, 3.9, 50)
    F.seg(O, X)
    F.seg(O, Y)
    F.seg(O, Z, "rep")
    F.arc(O, X, Z, 0.8, deg(40), 1, VE, val=40, marques=1, lr=1.3)
    F.arc(O, Z, Y, 0.8, deg(40), 1, VE, val=40, marques=1, lr=1.3)
    F.egaux((O, X, Z), (O, Z, Y))
    F.pt(O, "O", 225, 0.15)
    F.bout(X, tx, "$x$")
    F.bout(Y, ty, "$y$")
    F.bout(Z, 50, vert("$z$"))
    F.texte(pol(O, 3.0, 44), r"bissectrice", "north west", "petit", VE)
    return F.code()


def cours_bis_rapporteur():
    """Bissectrice au rapporteur : angle de 106°, repère à 53°."""
    F = fig_rapporteur("cours_bis_rapporteur", 0, 106, 106, montre=True, am=82)
    O = (0.0, 0.0)
    Z = pol(O, R_RAP + 0.75, 53)
    F.croix(pol(O, R_RAP + 0.35, 53))
    F.seg(O, Z, "rep")
    F.bout(Z, 53, vert("$z$"))
    F.arc(O, pol(O, 1, 0), pol(O, 1, 53), 1.45, vert(deg(53)), 1, VE, plein=False, val=53, marques=1, lr=1.85)
    F.arc(O, pol(O, 1, 53), pol(O, 1, 106), 1.45, None, 1, VE, plein=False, val=53, marques=1)
    F.egaux((O, pol(O, 1, 0), pol(O, 1, 53)), (O, pol(O, 1, 53), pol(O, 1, 106)))
    return F.code()


def cours_compas():
    """Pour aller plus loin : bissectrice au compas (traits de construction)."""
    F = Fig("cours_compas")
    O = (0.0, 0.0)
    tx, ty = 0, 76
    h = (ty - tx) / 2
    r1, r2 = 2.0, 1.7
    X, Y = pol(O, 4.2, tx), pol(O, 4.0, ty)
    A, B = pol(O, r1, tx), pol(O, r1, ty)
    # M : intersection des cercles de centres A et B, de rayon r2, sur la bissectrice
    d = r1 * math.cos(math.radians(h)) + math.sqrt(r2 ** 2 - (r1 * math.sin(math.radians(h))) ** 2)
    M = pol(O, d, h)
    F.seg(O, X)
    F.seg(O, Y)
    # arc de centre O
    F.add(r"\draw[constr] %s arc (%s:%s:%s);" % (F.P(pol(O, r1, tx - 8)), f(tx - 8), f(ty + 8), f(r1)))
    # arcs de centres A et B passant par M
    aA, aB = direc(A, M), direc(B, M)
    F.add(r"\draw[constr] %s arc (%s:%s:%s);" % (F.P(pol(A, r2, aA - 16)), f(aA - 16), f(aA + 16), f(r2)))
    F.add(r"\draw[constr] %s arc (%s:%s:%s);" % (F.P(pol(B, r2, aB - 16)), f(aB - 16), f(aB + 16), f(r2)))
    Z = pol(O, d + 1.0, h)
    F.seg(O, Z, "rep")
    F.pt(O, "O", 225, 0.15)
    F.pt(A, "A", -60, 0.17)
    F.pt(B, "B", ty + 95, 0.17)
    F.pt(M, "M", h - 90, 0.2, coul=VE, tc=VE)
    F.bout(X, tx, "$x$")
    F.bout(Y, ty, "$y$")
    F.bout(Z, h, vert("$z$"))
    F.arc(O, A, M, 0.55, None, 1, VE, val=h, marques=1)
    F.arc(O, M, B, 0.55, None, 1, VE, val=h, marques=1)
    F.d["compas"] = (O, A, B, M, r1, r2)
    return F.code()


# ====================================================================== EXERCICES
# --- 3482 : nommer et reconnaître des angles
def ex3482(corr):
    F = Fig("ex3482_" + ("corrige" if corr else "enonce"))
    O = (0.0, 0.0)
    L = 2.7
    dirs = {"A": 0, "B": 35, "C": 90, "D": 150, "E": 180}
    P = {k: pol(O, L, t) for k, t in dirs.items()}
    F.seg(P["E"], P["A"])
    for k in ("B", "C", "D"):
        F.seg(O, P[k])
    F.droit(O, 0, 90, 0.28, VE if corr else NA)
    if corr:
        F.droit(O, 90, 180, 0.28, VE)
        F.arc(O, P["A"], P["B"], 0.7, None, 1, VE, op=.22)
        F.arc(O, P["C"], P["D"], 0.7, None, 1, VE, op=.22)
        F.arc(O, P["A"], P["D"], 1.15, None, 2, OR, plein=False)
    F.pt(O, "O", 270, 0.16)
    for k, t in dirs.items():
        F.pt(P[k])
        F.nom(P[k], "$%s$" % k, t + (90 if k in ("A", "E") else 0), 0.16 if k in ("A", "E") else 0.12)
    F.aligne(P["E"], O, P["A"])
    F.d["mesures"] = dirs
    return F.code()


# --- 3483 : comparer sans mesurer
D3483 = {  # sommet, direction du 1er côté, ouverture, longueur des côtés, direction du nom
    "A": ((0.0, 0.0), 8, 40, 3.4, 208),
    "B": ((5.3, 0.25), 18, 65, 1.45, 230),
    "C": ((2.9, -3.0), 122, 40, 2.2, 0),
    "D": ((6.4, -3.3), 32, 100, 1.75, 262),
}


def ex3483(corr):
    F = Fig("ex3483_" + ("corrige" if corr else "enonce"))
    if not corr:
        for n, (V, a, w, L, tn) in D3483.items():
            X, Y = pol(V, L, a), pol(V, L, a + w)
            F.seg(V, X)
            F.seg(V, Y)
            F.arc(V, X, Y, 0.42 if L > 1.6 else 0.36, None, 1, NA, op=.10, val=w)
            F.pt(V, n, tn, 0.17)
        return F.code()
    # corrigé : trois comparaisons
    A = D3483["A"]
    # 1. calque de A posé sur C
    V = (0.0, 0.0)
    L = 2.2
    X, Y = pol(V, L, 0), pol(V, L, 40)
    F.seg(V, X)
    F.seg(V, Y)
    F.seg(V, pol(V, 2.85, 0), "aide")
    F.seg(V, pol(V, 2.85, 40), "aide")
    F.arc(V, X, Y, 0.5, None, 1, VE, op=.2, val=40)
    F.pt(V, "C", 225, 0.17)
    legende(F, (1.3, -0.35), r"$\widehat{A} = \widehat{C}$")
    # 2. calque de A posé sur B
    V2 = (3.6, 0.0)
    L2 = 1.45
    X2, Y2 = pol(V2, L2, 0), pol(V2, L2, 65)
    F.seg(V2, X2)
    F.seg(V2, Y2)
    F.seg(V2, pol(V2, 2.4, 0), "aide")
    F.seg(V2, pol(V2, 2.4, 40), "aide")
    F.arc(V2, X2, Y2, 0.42, None, 1, NA, op=.10, val=65)
    F.arc(V2, pol(V2, 1, 0), pol(V2, 1, 40), 0.75, None, 1, VE, plein=False, val=40)
    F.pt(V2, "B", 225, 0.17)
    legende(F, (V2[0] + 1.3, -0.35), r"$\widehat{A} < \widehat{B}$")
    # 3. coin d'une feuille (angle droit) posé sur D
    V3 = (2.2, -2.75)
    L3 = 1.75
    X3, Y3 = pol(V3, L3, 0), pol(V3, L3, 100)
    F.add(r"\fill[otGreen,opacity=.18] %s rectangle %s;" % (F.P(V3), F.P((V3[0] + 1.25, V3[1] + 1.25))))
    F.add(r"\draw[constr] %s -- %s -- %s;" % (F.P((V3[0] + 1.25, V3[1])), F.P((V3[0] + 1.25, V3[1] + 1.25)),
                                             F.P((V3[0], V3[1] + 1.25))))
    F.seg(V3, X3)
    F.seg(V3, Y3)
    F.droit(V3, 0, 90, 0.22, VE)
    F.arc(V3, X3, Y3, 0.5, None, 1, NA, op=.10, plein=False, val=100)
    F.pt(V3, "D", 225, 0.17)
    legende(F, (V3[0] + 0.5, V3[1] - 0.35), r"$\widehat{D} > 90^{\circ}$")
    return F.code()


# --- 3485 : lire au rapporteur
def ex3485():
    for k, (tx, ty, val, x, y, som) in enumerate(((0, 30, 30, "x", "y", "O"), (180, 70, 110, "u", "v", "S")), 1):
        fig_rapporteur("ex3485_fig%d_enonce" % k, tx, ty, val, False, x, y, som).code()
        fig_rapporteur("ex3485_fig%d_corrige" % k, tx, ty, val, True, x, y, som).code()


# --- 3488 : estimer puis mesurer
D3488 = {  # nom (côté1, sommet, côté2), sommet, direction du 1er côté, mesure, longueur, direction du nom du sommet
    "RST": ((0.0, 0.0), 15, 32, 2.3, 200),
    "KLM": ((4.6, -0.4), 58, 72, 1.8, 280),
    "GFE": ((1.5, -3.0), 20, 132, 1.6, 270),
    "UVW": ((5.45, -2.75), 172, 166, 1.75, 90),
}


def ex3488_angles(corr):
    F = Fig("ex3488_angles_" + ("corrige" if corr else "enonce"))
    for n, (V, a, w, L, tn) in D3488.items():
        X, Y = pol(V, L, a), pol(V, L, a + w)
        F.seg(V, X)
        F.seg(V, Y)
        if corr:
            F.arc(V, X, Y, 0.45, vert(deg(w)), 1, VE, val=w, lr=(0.95 if w < 60 else 0.8))
        else:
            F.arc(V, X, Y, 0.45, None, 1, NA, op=.10, val=w)
        F.pt(V)
        F.nom(V, "$%s$" % n[1], tn, 0.16)
        F.pt(X)
        F.nom(X, "$%s$" % n[0], a + (-90 if w < 170 else 90), 0.17)
        F.pt(Y)
        F.nom(Y, "$%s$" % n[2], a + w + (90 if w < 170 else -90), 0.17)
    return F.code()


def ex3488():
    ex3488_angles(False)
    ex3488_angles(True)
    for corr in (False, True):
        s = "corrige" if corr else "enonce"
        fig_rapporteur("ex3488_klm_" + s, 0, 72, 72, corr, "K", "M", "L").code()
        fig_rapporteur("ex3488_efg_" + s, 180, 48, 132, corr, "E", "G", "F").code()


# --- 3489 : construire un angle de mesure donnée
def ex3489_enonce():
    F = Fig("ex3489_enonce")
    O = (0.0, 0.0)
    X = pol(O, 2.6, 0)
    F.seg(O, X)
    F.pt(O, "O", 225, 0.15)
    F.bout(X, 0, "$x$")
    legende(F, (1.3, -0.45), r"question 1 : $\widehat{xOy} = 50^{\circ}$")
    B = (6.6, 0.0)
    A = pol(B, 2.6, 180)
    F.seg(B, A)
    F.pt(B, "B", -45, 0.15)
    F.pt(A, "A", 225, 0.15)
    legende(F, (5.3, -0.45), r"question 2 : $\widehat{ABC} = 130^{\circ}$")
    return F.code()


def ex3489():
    ex3489_enonce()
    F = fig_rapporteur("ex3489_q1_corrige", 0, 50, 50, True, "x", "y", "O", cote="rep")
    F.croix(pol((0, 0), R_RAP + 0.35, 50))
    F.code()
    F = fig_rapporteur("ex3489_q2_corrige", 180, 50, 130, True, "A", "C", "B", cote="rep")
    F.croix(pol((0, 0), R_RAP + 0.35, 50))
    F.code()
    # 3. l'erreur de Chloé
    F = Fig("ex3489_q3_corrige")
    B = (0.0, 0.0)
    A = pol(B, 3.0, 180)
    C, C2 = pol(B, 2.8, 50), pol(B, 2.8, 130)
    F.seg(B, A)
    F.seg(B, C, "rep")
    F.seg(B, C2, "faux")
    F.arc(B, C2, A, 0.55, r"\textcolor{otRed!85!black}{$50^{\circ}$}", 1, RG, val=50, lr=0.88)
    F.arc(B, C, A, 1.35, vert(deg(130)), 1, VE, plein=False, val=130, lr=1.72, am=92)
    F.pt(B, "B", -45, 0.15)
    F.pt(A, "A", 225, 0.15)
    F.nom(C, vert("$C$"), 50, 0.1)
    F.nom(C2, r"\textcolor{otRed!85!black}{$C'$}", 130, 0.1)
    return F.code()


# --- 3491 : construire la bissectrice (134°, moitié 67°)
def ex3491():
    F = Fig("ex3491_enonce")
    O = (0.0, 0.0)
    X, Y = pol(O, 3.2, 0), pol(O, 3.2, 134)
    F.seg(O, X)
    F.seg(O, Y)
    F.arc(O, X, Y, 0.55, deg(134), 1, OR, val=134, lr=1.0)
    F.pt(O, "O", 270, 0.16)
    F.bout(X, 0, "$x$")
    F.bout(Y, 134, "$y$")
    F.code()
    F = fig_rapporteur("ex3491_corrige", 0, 134, 134, False, "x", "y", "O", montre=True, am=103)
    O = (0.0, 0.0)
    Z = pol(O, R_RAP + 0.75, 67)
    F.croix(pol(O, R_RAP + 0.35, 67))
    lecture(F, 0, 67)
    F.seg(O, Z, "rep")
    F.bout(Z, 67, vert("$z$"))
    F.arc(O, pol(O, 1, 0), pol(O, 1, 67), 1.45, vert(deg(67)), 1, VE, plein=False, val=67, marques=1, lr=1.85)
    F.arc(O, pol(O, 1, 67), pol(O, 1, 134), 1.45, None, 1, VE, plein=False, val=67, marques=1)
    F.egaux((O, pol(O, 1, 0), pol(O, 1, 67)), (O, pol(O, 1, 67), pol(O, 1, 134)))
    F.code()
    # Tom : 60° et 74°
    F = Fig("ex3491_tom")
    X, Y, T = pol(O, 3.2, 0), pol(O, 3.2, 134), pol(O, 3.5, 60)
    F.seg(O, X)
    F.seg(O, Y)
    F.seg(O, T, "faux")
    F.arc(O, X, T, 0.75, r"\textcolor{otRed!85!black}{$60^{\circ}$}", 1, RG, val=60, lr=1.2)
    F.arc(O, T, Y, 0.75, r"\textcolor{otRed!85!black}{$74^{\circ}$}", 1, RG, val=74, lr=1.2, op=.08)
    F.pt(O, "O", 270, 0.16)
    F.bout(X, 0, "$x$")
    F.bout(Y, 134, "$y$")
    F.bout(T, 60, r"\textcolor{otRed!85!black}{$t$}")
    return F.code()


# --- 3494 : angles adjacents et supplémentaires (42°, 63°)
def ex3494(corr):
    F = Fig("ex3494_" + ("corrige" if corr else "enonce"))
    O = (0.0, 0.0)
    L = 3.0
    A, B, C, E = pol(O, L, 0), pol(O, L, 42), pol(O, L, 105), pol(O, L, 180)
    F.seg(E, A)
    F.seg(O, B)
    F.seg(O, C)
    F.arc(O, A, B, 0.75, deg(42), 1, OR, val=42, lr=1.25)
    F.arc(O, B, C, 0.75, deg(63), 1, OR, val=63, lr=1.2)
    if corr:
        F.arc(O, C, E, 0.75, vert(deg(75)), 1, VE, val=75, lr=1.2)
        F.arc(O, A, C, 1.75, vert(deg(105)), 1, VE, plein=False, val=105, lr=2.1, am=90)
    F.pt(O, "O", 270, 0.16)
    for P, n, t in ((A, "A", 0), (B, "B", 42), (C, "C", 105), (E, "E", 180)):
        F.nom(P, "$%s$" % n, t, 0.1)
    F.aligne(E, O, A)
    return F.code()


def ex3494_pliage():
    """Angle plat partagé en 6 angles égaux par pliage."""
    F = Fig("ex3494_pliage")
    O = (0.0, 0.0)
    R = 2.6
    F.add(r"\fill[otSky] (%s,0) arc (0:180:%s) -- cycle;" % (f(R), f(R)))
    F.add(r"\draw[geoTrait] (%s,0) arc (0:180:%s) -- cycle;" % (f(R), f(R)))
    for k in range(1, 6):
        F.seg(O, pol(O, R, 30 * k), "aide")
    for k in range(6):
        F.arc(O, pol(O, 1, 30 * k), pol(O, 1, 30 * (k + 1)), 0.55, None, 1, VE, op=.18, val=30, marques=1)
    F.egaux(*[(O, pol(O, 1, 30 * k), pol(O, 1, 30 * (k + 1))) for k in range(6)])
    F.add(r"\node[lab,text=otGreenDark] at %s {%s};" % (F.P(pol(O, 1.55, 15)), deg(30)))
    F.pt(O, "O", 270, 0.16)
    F.nom((R, 0), "$A$", 0, 0.1)
    F.nom((-R, 0), "$E$", 180, 0.1)
    return F.code()


# --- 3497 : deux droites sécantes (48°)
def ex3497(etape):
    """etape : enonce, corrige (4 angles), bissectrices."""
    F = Fig("ex3497_" + etape)
    O = (0.0, 0.0)
    L = 2.7
    A, B, C, D = pol(O, L, 180), pol(O, L, 0), pol(O, L, 132), pol(O, L, 312)
    F.seg(A, B)
    F.seg(C, D)
    if etape == "bissectrices":
        X, Y = pol(O, L + 0.3, 156), pol(O, L + 0.3, 336)
        F.seg(O, X, "rep")
        F.seg(O, Y, "rep")
        F.arc(O, C, X, 0.95, None, 1, VE, val=24, marques=1)
        F.arc(O, X, A, 0.95, None, 1, VE, val=24, marques=1)
        F.arc(O, D, Y, 0.95, None, 1, VE, val=24, marques=1)
        F.arc(O, Y, B, 0.95, None, 1, VE, val=24, marques=1)
        F.arc(O, Y, X, 0.5, vert(deg(180)), 1, VE, plein=False, val=180, lr=0.88, am=50)
        F.egaux((O, C, X), (O, X, A), (O, D, Y), (O, Y, B))
        F.bout(X, 156, vert("$x$"))
        F.bout(Y, 336, vert("$y$"))
        F.aligne(X, O, Y)
        F.texte(pol(O, 1.55, 145), deg(24), "center", "lab", VE)
        F.texte(pol(O, 1.55, 325), deg(24), "center", "lab", VE)
    else:
        F.arc(O, C, A, 0.55, deg(48), 1, OR, val=48, lr=1.05)
        if etape == "corrige":
            F.arc(O, D, B, 0.55, vert(deg(48)), 1, VE, val=48, lr=1.05)
            F.arc(O, B, C, 0.6, vert(deg(132)), 2, VE, lr=1.1, val=132)
            F.arc(O, A, D, 0.6, vert(deg(132)), 2, VE, lr=1.1, val=132)
            F.egaux((O, C, A), (O, D, B))
            F.egaux((O, B, C), (O, A, D))
    F.pt(O)
    F.nom(O, "$O$", 90, {"enonce": 0.25, "corrige": 0.14, "bissectrices": 0.17}[etape])
    for P, n, t in ((A, "A", 180), (B, "B", 0), (C, "C", 132), (D, "D", 312)):
        F.nom(P, "$%s$" % n, t, 0.1)
    F.aligne(A, O, B)
    F.aligne(C, O, D)
    return F.code()


# --- 3500 : l'horloge
def horloge(F, c, h, R=1.9, arc_txt=None, corr=False, bis=False, nom_c="O"):
    """Cadran de centre c ; heure entière h : grande aiguille sur 12, petite sur h."""
    F.add(r"\fill[otSky] %s circle (%s);" % (F.P(c), f(R)))
    F.add(r"\draw[geoTrait] %s circle (%s);" % (F.P(c), f(R)))
    for m in range(60):
        t = 90 - 6 * m
        L = 0.2 if m % 5 == 0 else 0.09
        F.seg(pol(c, R, t), pol(c, R - L, t), "geoTrait,line width=%s" % (".9pt" if m % 5 == 0 else ".4pt"))
    for k in range(1, 13):
        F.texte(pol(c, R - 0.47, 90 - 30 * k), str(k), "center", "heure")
    th = 90 - 30 * h
    Mn = pol(c, R - 0.72, 90)
    Hr = pol(c, R - 1.0, th)
    F.seg(c, Mn, "otNavy,line width=1.6pt")
    F.seg(c, Hr, "otNavy,line width=2.6pt")
    if arc_txt is not None:
        p, q = (Hr, Mn) if (90 - th) % 360 <= 180 else (Mn, Hr)
        w = (direc(c, q) - direc(c, p)) % 360
        if bis:
            mid = direc(c, p) + w / 2
            Z = pol(c, R - 0.75, mid)
            F.seg(c, Z, "aide")
            F.arc(c, p, Z, 0.42, None, 1, VE, val=w / 2, marques=1, op=.22)
            F.arc(c, Z, q, 0.42, None, 1, VE, val=w / 2, marques=1, op=.22)
            F.egaux((c, p, Z), (c, Z, q))
        else:
            F.arc(c, p, q, 0.42, arc_txt, 1, VE if corr else OR, val=w, lr=0.72, op=.22)
    F.add(r"\fill[otNavy] %s circle (2.4pt);" % F.P(c))
    F.d.setdefault("horloges", []).append((c, h, Hr, Mn))


def ex3500():
    F = Fig("ex3500_enonce")
    horloge(F, (0, 0), 4)
    F.code()
    F = Fig("ex3500_corrige")
    horloge(F, (0, 0), 4, arc_txt="", corr=True, bis=True)
    F.texte(pol((0, 0), 0.82, 60), deg(60), "center", "lab", VE)
    F.texte(pol((0, 0), 0.82, 0), deg(60), "center", "lab", VE)
    F.code()
    F = Fig("ex3500_150")
    horloge(F, (0, 0), 5, R=1.7, arc_txt=vert(deg(150)), corr=True)
    legende(F, (0, -1.85), "5 h")
    horloge(F, (4.2, 0), 7, R=1.7, arc_txt=vert(deg(150)), corr=True)
    legende(F, (4.2, -1.85), "7 h")
    return F.code()


# --- 3502 : synthèse, programme de construction (xOz = 64°)
def ex3502(etape):
    F = Fig("ex3502_" + etape)
    O = (0.0, 0.0)
    L = 3.3
    X, Yp, Z = pol(O, L, 0), pol(O, L, 180), pol(O, L, 64)
    T = pol(O, L, 122)
    F.seg(Yp, X)
    F.seg(O, Z)
    F.arc(O, X, Z, 0.6, None, 1, OR, val=64)
    F.seg(O, T, "rep")
    F.arc(O, Z, T, 0.95, None, 1, VE, val=58, marques=2, op=.12)
    F.arc(O, T, Yp, 0.95, vert(deg(58)), 1, VE, val=58, marques=2, op=.12, lr=1.4)
    F.egaux((O, Z, T), (O, T, Yp))
    F.bout(T, 122, vert("$t$"))
    U = pol(O, L, 32)
    F.seg(O, U, "rep")
    F.bout(U, 32, vert("$u$"))
    F.arc(O, X, U, 1.55, vert(deg(32)), 1, VE, plein=False, val=32, marques=1, lr=1.95)
    F.arc(O, U, Z, 1.55, vert(deg(32)), 1, VE, plein=False, val=32, marques=1, lr=1.95)
    F.egaux((O, X, U), (O, U, Z))
    if etape == "fig2":
        Zp = pol(O, 2.6, 244)
        F.seg(O, Zp, "aide")
        F.bout(Zp, 244, vert("$z'$"))
        F.droit(O, 32, 122, 0.3, VE)
        F.arc(O, Yp, Zp, 0.6, vert(deg(64)), 1, VE, val=64, lr=1.05)
        F.aligne(Z, O, Zp)
        F.d["droit"] = (O, U, T)
    F.texte(pol(O, 1.4, 93), vert(deg(58)), "center", "lab", VE)
    F.pt(O, "O", 300 if etape == "fig2" else 270, 0.2 if etape == "fig2" else 0.16)
    F.bout(X, 0, "$x$")
    F.bout(Yp, 180, "$y$")
    F.bout(Z, 64, "$z$")
    F.aligne(Yp, O, X)
    return F.code()


# ====================================================================== appels
cours_angle()
cours_natures()
cours_comparer()
cours_rapporteur()
cours_construire()
cours_adjacents()
cours_opposes()
cours_bissectrice()
cours_bis_rapporteur()
cours_compas()

ex3482(False)
ex3482(True)
ex3483(False)
ex3483(True)
ex3485()
ex3488()
ex3489()
ex3491()
ex3494(False)
ex3494(True)
ex3494_pliage()
ex3497("enonce")
ex3497("corrige")
ex3497("bissectrices")
ex3500()
ex3502("fig1")
ex3502("fig2")


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
