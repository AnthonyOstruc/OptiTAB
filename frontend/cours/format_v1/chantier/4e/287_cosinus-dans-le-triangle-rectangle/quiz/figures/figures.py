# -*- coding: utf-8 -*-
r"""Figures du quiz « Cosinus dans le triangle rectangle » (4e, notion 287).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes outils et conventions que le cours (../../figures/figures.py) : figure et données en bleu marine,
hypoténuse et côté adjacent repérés en vert (trait épais + nom) dans les corrigés, résultats en vert, pièges en
orange. Triangles tracés à l'échelle ; DONNEES garde les longueurs et angles réels, relus par verif_quiz.py.
Figures d'énoncé et du contexte sans vert ; largeur ≤ 7 cm.
"""
import importlib.util
import math
import sys
from pathlib import Path

_dir = Path(__file__).resolve().parents[2] / "figures"
sys.path.insert(0, str(_dir))
_spec = importlib.util.spec_from_file_location("fig287_cours", _dir / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)
f, P, add, mil, pt, lab, lseg, ext, figure = _c.f, _c.P, _c.add, _c.mil, _c.pt, _c.lab, _c.lseg, _c.ext, _c.figure
angle_droit, arc, tri_pts, TRI, sol, mot, V, DEG = _c.angle_droit, _c.arc, _c.tri_pts, _c.TRI, _c.sol, _c.mot, _c.V, _c.DEG

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  noteV/.style={text=otGreenDark,anchor=north west,align=left},
  noteN/.style={text=otInk,anchor=north west,align=left},
  noteO/.style={text=otOrange!85!black,anchor=north west,align=left},
}
"""

FIGURES = {}
DONNEES = {}   # longueurs et angles réels, relus par verif_quiz.py
SANS = ["", "", ""]   # triangle sans noms de sommets
ORANGE = "otOrange!85!black"


def notes(x, y, lignes, dy=.55):
    return [r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(y - dy * i), t) for i, (t, st) in enumerate(lignes)]


def notes_v(x, y, lignes):
    """Notes de hauteurs variables : (texte, style, hauteur de la ligne)."""
    s, yy = [], y
    for t, st, h in lignes:
        s += [r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(yy), t)]
        yy -= h
    return s


def mirroir(adj, opp, U):
    """Sommets (S, R, T) avec l'angle marqué S à droite, l'angle droit R à gauche, T au-dessus de R."""
    return tri_pts(adj, opp, U, theta=180, sens=-1, O=(adj * U, 0))


# ================================================================== épreuve : l'antenne et ses haubans (en m)
MA_, MAH_ = 30, 50
AH_, MH_ = MA_ * math.cos(MAH_ * DEG), MA_ * math.sin(MAH_ * DEG)
HB_, NBH_ = 12, 54
NH_ = HB_ * math.tan(NBH_ * DEG)
HC_, PC_ = 3, 11
PH_ = math.sqrt(PC_ ** 2 - HC_ ** 2)
UC = .16
H0, M0, A0 = (0, 0), (0, MH_ * UC), (AH_ * UC, 0)
N0, B0 = (0, NH_ * UC), (-HB_ * UC, 0)
P0, C0 = (0, PH_ * UC), (HC_ * UC, 0)
DONNEES["antenne"] = {"U": UC, "H": H0, "M": M0, "A": A0, "N": N0, "B": B0, "P": P0, "C": C0,
                      "MA": MA_, "MAH": MAH_, "HB": HB_, "NBH": NBH_, "HC": HC_, "PC": PC_}


def antenne():
    s = sol(B0[0] - .45, A0[0] + .55)
    s += [r"\draw[otMuted!80,line width=3pt] %s -- %s;" % (P(H0), P(M0))]
    for p, q in ((M0, A0), (N0, B0), (P0, C0)):
        s += [r"\draw[otNavy,line width=1pt] %s -- %s;" % (P(p), P(q))]
    s += angle_droit(A0, H0, M0, r=.2)
    s += arc(A0, H0, M0, r"$50^\circ$", r=.5)
    s += lseg(A0, M0, "30 m", ext(A0, M0, H0))
    s += pt(M0, "M", 180, d=.17) + pt(N0, "N", 0, d=.16) + pt(P0, "P", 180, d=.17)
    for p, nom in ((A0, "A"), (B0, "B"), (C0, "C"), (H0, "H")):
        s += pt(p, nom, 270, d=.3)
    return s


FIGURES["x_contexte"] = figure(antenne())

UX = .12
SA, RH, TM = mirroir(AH_, MH_, UX)          # A (angle 50°), H (angle droit), M
DONNEES["mha"] = {"U": UX, "A": SA, "H": RH, "M": TM}
FIGURES["x1_corrige"] = figure(TRI(SA, RH, TM, "AHM", ang=r"$50^\circ$", cotes={"hyp": "30 m"},
                                   roles=("hyp", "adj"), traits=("hyp", "adj"), roles_muets=("opp",)))
FIGURES["x2_corrige"] = figure(TRI(SA, RH, TM, "AHM", ang=r"$50^\circ$", roles=("hyp", "adj"), traits=("hyp", "adj"))
                               + notes(2.0, 3.1, [(r"$\cos \widehat{MAH} = \dfrac{AH}{MA}$", "noteV")]))


def ecran(x0, mode, lignes, w=2.9, h=1.55):
    s = [r"\draw[otNavy,line width=.8pt,rounded corners=3pt,fill=otSky] %s rectangle %s;" % (P((x0, 0)), P((x0 + w, h))),
         r"\node[txt,text=otMuted,anchor=north west] at %s {%s};" % (P((x0 + .15, h - .13)), mode)]
    for k, (t, coul) in enumerate(lignes):
        s += [r"\node[lab,text=%s,anchor=east] at %s {%s};" % (coul, P((x0 + w - .15, h - .66 - .5 * k)), t)]
    return s


FIGURES["x3_corrige"] = figure(
    ecran(0, "RAD", [(r"$30\times\cos(50)$", "otInk"), (r"$28{,}94\ldots$", ORANGE)])
    + ecran(3.3, "DEG", [(r"$30\times\cos(50)$", "otInk"), (r"$19{,}28\ldots$", "otGreenDark")])
    + [r"\node[txt,text=%s,anchor=north] at (1.45,-.15) {radians : faux};" % ORANGE,
       r"\node[txt,text=otGreenDark,anchor=north] at (4.75,-.15) {degrés : juste};"])
DONNEES["x3"] = {"rad": 30 * math.cos(50), "deg": AH_}

FIGURES["x4_corrige"] = figure(TRI(SA, RH, TM, "AHM", ang=r"$50^\circ$",
                                   cotes={"hyp": "30 m", "adj": r"$AH \approx 19{,}3$ m"}, vert=("adj",),
                                   roles=("hyp", "adj"), traits=("hyp", "adj")))

U5 = .17
SB5, RH5, TN5 = tri_pts(HB_, NH_, U5)        # B (angle 54°), H, N
DONNEES["x5"] = {"U": U5, "B": SB5, "H": RH5, "N": TN5, "NB": HB_ / math.cos(NBH_ * DEG)}
FIGURES["x5_corrige"] = figure(TRI(SB5, RH5, TN5, "BHN", ang=r"$54^\circ$",
                                   cotes={"adj": "12 m", "hyp": r"$NB \approx 20{,}4$ m"}, vert=("hyp",),
                                   roles=("hyp", "adj"), traits=("hyp", "adj")))

U6 = .3
SC6, RH6, TP6 = mirroir(HC_, PH_, U6)         # C (angle cherché), H, P
DONNEES["x6"] = {"U": U6, "C": SC6, "H": RH6, "P": TP6, "PCH": math.degrees(math.acos(HC_ / PC_))}
FIGURES["x6_corrige"] = figure(
    TRI(SC6, RH6, TP6, "CHP", ang="", ang_vert=True, arc_r=.35, cotes={"adj": "3 m", "hyp": "11 m"},
        roles=("hyp", "adj"), traits=("hyp", "adj"), noms_ang=(30, 150, 90))
    + notes_v(1.5, 1.15, [(r"$\cos \widehat{PCH} = \dfrac{3}{11}$", "noteN", .95),
                          (r"$\widehat{PCH} \approx 74^\circ$", "noteV", .55)]))

U7 = .11
SA7, RH7, TM7 = mirroir(AH_, MH_, U7)
FIGURES["x7_corrige"] = figure(
    TRI(SA7, RH7, TM7, "AHM", ang=r"$50^\circ$", angT=r"$40^\circ$", angT_vert=True, cotes={"hyp": "30 m"})
    + notes(-.4, -.55, [(r"$\widehat{AMH} = 90^\circ - 50^\circ = 40^\circ$", "noteV"),
                        (r"à $60^\circ$ : $30 \times \cos 60^\circ = 15$ m", "noteN"),
                        (r"et non $25$ m", "noteO"),
                        (r"hauban doublé : $60 \times \cos 50^\circ = 2 \times AH$", "noteV")]))

FIGURES["x8_corrige"] = figure(
    TRI(SA7, RH7, TM7, "AHM", ang=r"$50^\circ$",
        cotes={"hyp": "30 m", "adj": r"$19{,}283\ldots$ m", "opp": r"$MH \approx 23{,}0$ m"}, vert=("adj", "opp"),
        traits=("opp",))
    + notes(-.4, -.75, [(r"$MH^2 = 30^2 - AH^2 \approx 528{,}1$", "noteN"),
                        (r"$MH \approx 23{,}0$ m", "noteV")]))
DONNEES["x8"] = {"MH2": MA_ ** 2 - AH_ ** 2, "MH": MH_}

# ================================================================== quiz 1 : vocabulaire, cosinus
U1 = .7
K1, L1, M1 = tri_pts(3.5, 2.5, U1, theta=90, sens=-1)      # K en bas, L en haut à gauche, M en haut à droite
NA1 = (250, 180, 0)   # L à gauche, M à droite : place pour « côté opposé » au-dessus de [LM]
FIGURES["a1"] = figure(TRI(K1, L1, M1, "KLM", ang="", arc_r=.5, noms_ang=NA1))
FIGURES["a1_corrige"] = figure(TRI(K1, L1, M1, "KLM", ang="", arc_r=.5, noms_ang=NA1, roles=("hyp", "adj"), traits=("hyp", "adj"),
                                   roles_muets=("opp",)))

S2, R2, T2 = tri_pts(4, 2.6, .55)
FIGURES["a2_corrige"] = figure(
    TRI(S2, R2, T2, SANS, ang="", roles=("hyp", "adj"), traits=("hyp", "adj"))
    + notes_v(-.3, -.6, [(r"côté adjacent $<$ hypoténuse", "noteN", .55),
                         (r"donc $\cos = \dfrac{\text{côté adjacent}}{\text{hypoténuse}} < 1$", "noteV", 1.0)]))

X3, Y3, Z3 = tri_pts(4, 3, .6)
FIGURES["a3_corrige"] = figure(
    TRI(X3, Y3, Z3, "XYZ", ang="", angT="", arc_r=.5, arcT_r=.42,
        cotes={"adj": r"{\rl adjacent à $\widehat{YXZ}$}", "opp": r"{\rl adjacent}\\{\rl à $\widehat{YZX}$}",
               "hyp": r"{\rl hypoténuse}"},
        traits=("hyp", "adj", "opp"))
    + notes(-.6, 2.75, [(r"$\cos \widehat{YXZ} = \dfrac{XY}{XZ}$", "noteV")]))

GK_, GH_ = 8, 2.8
HK_ = math.sqrt(GK_ ** 2 - GH_ ** 2)
U4 = .36
G4, H4, K4 = tri_pts(GH_, HK_, U4, theta=90, sens=-1)        # G en bas, H au-dessus, K à droite
DONNEES["a4"] = {"U": U4, "G": G4, "H": H4, "K": K4, "cos": GH_ / GK_}
FIGURES["a4_corrige"] = figure(
    TRI(G4, H4, K4, "GHK", ang="", arc_r=.4, d_cote=.24, cotes={"adj": "2,8 cm", "hyp": "8 cm"},
        roles=("hyp", "adj"), traits=("hyp", "adj"))
    + notes_v(.3, 3.15, [(r"$\cos \widehat{HGK} = \dfrac{GH}{GK}$", "noteN", .95),
                         (r"$\cos \widehat{HGK} = \dfrac{2{,}8}{8} = 0{,}35$", "noteV", .9)]))

# a5 : même angle, même cosinus (2 / 2,5 = 4 / 5 = 0,8)
U5a = .6
p1 = tri_pts(2, 1.5, U5a)
p2 = tri_pts(4, 3, U5a, O=(2.0, 0))
DONNEES["a5"] = {"petit": p1, "grand": p2}
FIGURES["a5_corrige"] = figure(
    TRI(*p1, SANS, ang="", arc_r=.4, cotes={"adj": "2 cm", "hyp": "2,5 cm"}, vert=("adj",), traits=("adj",))
    + TRI(*p2, SANS, ang="", arc_r=.55, cotes={"adj": "4 cm", "hyp": "5 cm"}, vert=("adj",), traits=("adj",))
    + notes_v(-.3, -.6, [(r"$\dfrac{2}{2{,}5} = \dfrac{4}{5} = 0{,}8$", "noteV", 1.0),
                         (r"même angle, même cosinus", "noteV", .55)]))

# ================================================================== quiz 2 : calculatrice, longueur
def boite(x, y, w, h, txt):
    return [r"\draw[otNavy,line width=.8pt,rounded corners=3pt,fill=otSky] %s rectangle %s;" % (P((x, y)), P((x + w, y + h))),
            r"\node[lab] at %s {%s};" % (P((x + w / 2, y + h / 2)), txt)]


FIGURES["b1_corrige"] = figure(
    boite(0, 0, 1.9, .95, r"angle\\$42^\circ$") + boite(3.9, 0, 1.9, .95, r"cosinus\\$0{,}743$")
    + [r"\draw[otNavy,line width=1pt,-{Stealth[length=2.2mm]}] (2.05,.7) -- (3.75,.7);",
       r"\node[lab,anchor=south] at (2.9,.86) {touche $\cos$};",
       r"\draw[otGreenDark,line width=1.2pt,-{Stealth[length=2.2mm]}] (3.75,.25) -- (2.05,.25);",
       r"\node[lab,text=otGreenDark,anchor=north] at (2.9,.09) {touche $\cos^{-1}$};"])
DONNEES["b1"] = {"cos42": math.cos(42 * DEG)}

FIGURES["b2_corrige"] = figure(
    ecran(0, "DEG", [(r"$\cos(72)$", "otInk"), (r"$0{,}309\,016\ldots$", "otGreenDark")], w=3.2)
    + notes(-.1, -.3, [(r"au millième : $\cos 72^\circ \approx 0{,}309$", "noteV"),
                       (r"en mode RAD : $-0{,}967$, impossible", "noteO")]))
DONNEES["b2"] = {"deg": math.cos(72 * DEG), "rad": math.cos(72)}

PR_, QPR_ = 12, 38
PQ_, QR_ = PR_ * math.cos(QPR_ * DEG), PR_ * math.sin(QPR_ * DEG)
SP, RQ, TR = mirroir(PQ_, QR_, .25)
DONNEES["b3"] = {"U": .25, "P": SP, "Q": RQ, "R": TR, "PQ": PQ_}
FIGURES["b3_corrige"] = figure(TRI(SP, RQ, TR, "PQR", ang=r"$38^\circ$",
                                   cotes={"hyp": "12 cm", "adj": r"$PQ \approx 9{,}5$ cm"}, vert=("adj",),
                                   roles=("hyp", "adj"), traits=("hyp", "adj")))

EF_, FEG_ = 7, 48
FG_ = EF_ * math.tan(FEG_ * DEG)
SE, RF, TG = tri_pts(EF_, FG_, .27)
DONNEES["b4"] = {"U": .27, "E": SE, "F": RF, "G": TG, "EG": EF_ / math.cos(FEG_ * DEG)}
FIGURES["b4_corrige"] = figure(TRI(SE, RF, TG, "EFG", ang=r"$48^\circ$",
                                   cotes={"adj": "7 cm", "hyp": r"$EG \approx 10{,}5$ cm"}, vert=("hyp",),
                                   roles=("hyp", "adj"), traits=("hyp", "adj")))

SU_, TSU_ = 10, 36
ST_, TU_ = SU_ * math.cos(TSU_ * DEG), SU_ * math.sin(TSU_ * DEG)
SS, RT, TU = tri_pts(ST_, TU_, .28)
DONNEES["b5"] = {"U": .28, "S": SS, "T": RT, "U_": TU, "ST": ST_, "TU": TU_}
FIGURES["b5_corrige"] = figure(
    TRI(SS, RT, TU, "STU", ang=r"$36^\circ$", cotes={"hyp": "10 cm", "adj": r"$\approx 8{,}1$ cm", "opp": r"$\approx 5{,}9$ cm"},
        vert=("adj", "opp"), roles=("hyp", "adj"), traits=("hyp", "adj"))
    + notes(-.3, -.85, [(r"$TU^2 = 10^2 - ST^2 \approx 34{,}55$", "noteV"),
                        (r"avec $0{,}8$ : $ST = 8{,}0$ cm, faux", "noteO")]))

# ================================================================== quiz 3 : angle, problèmes concrets
LN_, LM_ = 11, 6
MN_ = math.sqrt(LN_ ** 2 - LM_ ** 2)
SL, RM, TN = tri_pts(LM_, MN_, .3)
DONNEES["c1"] = {"U": .3, "L": SL, "M": RM, "N": TN, "MLN": math.degrees(math.acos(LM_ / LN_))}
FIGURES["c1_corrige"] = figure(
    TRI(SL, RM, TN, "LMN", ang=r"$\approx 57^\circ$", ang_vert=True, cotes={"adj": "6 cm", "hyp": "11 cm"},
        roles=("hyp", "adj"), traits=("hyp", "adj"))
    + notes_v(2.15, 2.3, [(r"$\cos \widehat{MLN} = \dfrac{6}{11}$", "noteN", .95),
                          (r"$\widehat{MLN} = \cos^{-1}\left(\dfrac{6}{11}\right)$", "noteV", .95)]))

BD_, BC_ = 6, 4.8
CD_ = math.sqrt(BD_ ** 2 - BC_ ** 2)
SB, RC, TD = mirroir(BC_, CD_, .45)
DONNEES["c2"] = {"U": .45, "B": SB, "C": RC, "D": TD, "CBD": math.degrees(math.acos(BC_ / BD_))}
FIGURES["c2_corrige"] = figure(
    TRI(SB, RC, TD, "BCD", ang=r"$\approx 37^\circ$", ang_vert=True, cotes={"adj": "4,8 cm", "hyp": "6 cm"},
        roles=("hyp", "adj"), traits=("hyp", "adj"))
    + notes_v(-.3, -.85, [(r"$\cos \widehat{CBD} = \dfrac{4{,}8}{6} = 0{,}8$", "noteN", 1.0),
                          (r"$\widehat{CBD} = \cos^{-1}(0{,}8) \approx 37^\circ$", "noteV", .55),
                          (r"et non $53^\circ$ : c'est l'angle $\widehat{CDB}$", "noteO", .55)]))


# c3 : l'escalator (15 m, 34°)
def escalator():
    U = .32
    dh, dv = 15 * math.cos(34 * DEG), 15 * math.sin(34 * DEG)
    A, H, B = (0, 0), (dh * U, 0), (dh * U, dv * U)
    DONNEES["c3"] = {"U": U, "A": A, "H": H, "B": B, "horizontal": dh, "hauteur": dv}
    s = sol(-.4, H[0] + 1.25)
    s += [r"\fill[otRule!60] %s rectangle %s;" % (P((B[0], B[1] - .16)), P((B[0] + 1.25, B[1]))),
          r"\draw[otMuted,line width=.8pt] %s -- %s;" % (P(B), P((B[0] + 1.25, B[1])))]
    s += [r"\fill[otSky] %s -- %s -- %s -- cycle;" % (P(A), P(H), P(B)),
          r"\draw[geoReponse,line width=1.6pt] %s -- %s;" % (P(A), P(H)),
          r"\draw[aide] %s -- %s;" % (P(H), P(B)),
          r"\draw[otMuted!85!black,line width=2.6pt] %s -- %s;" % (P(A), P(B))]
    s += angle_droit(A, H, B)
    s += arc(A, H, B, r"$34^\circ$", r=.6)
    s += lseg(A, B, "15 m", ext(A, B, H), d=.2)
    s += [r"\node[lab,anchor=north] at %s {%s\\{\rl côté adjacent}};" % (P((H[0] / 2, -.3)), V % r"$\approx 12{,}4$ m"),
          r"\node[lab,text=%s,anchor=west] at %s {$\approx 8{,}4$ m\\côté opposé};" % (ORANGE, P((H[0] + .15, B[1] / 2)))]
    return figure(s)


FIGURES["c3_corrige"] = escalator()


# c4 : l'avion (3 km à l'horizontale, 15°)
def avion():
    U = 1.45
    D, H = (0, 0), (3 * U, 0)
    Vp = (3 * U, 3 * math.tan(15 * DEG) * U)
    DONNEES["c4"] = {"U": U, "D": D, "H": H, "V": Vp, "vol": 3 / math.cos(15 * DEG)}
    s = sol(-.3, H[0] + .5)
    s += [r"\fill[otSky] %s -- %s -- %s -- cycle;" % (P(D), P(H), P(Vp)),
          r"\draw[otNavy,line width=1.2pt] %s -- %s;" % (P(D), P(H)),
          r"\draw[aide] %s -- %s;" % (P(H), P(Vp)),
          r"\draw[geoReponse,line width=1.6pt] %s -- %s;" % (P(D), P(Vp))]
    s += angle_droit(D, H, Vp)
    s += arc(D, H, Vp, r"$15^\circ$", r=1.2, dl=2.2)
    s += lseg(D, Vp, (V % r"$\approx 3{,}11$ km") + r"\\{\rl hypoténuse}", ext(D, Vp, H), t=.4, d=.3)
    s += [r"\node[lab,anchor=north] at %s {3 km\\{\rl côté adjacent}};" % P((H[0] / 2, -.3))]
    s += pt(Vp, "", 0) + mot((Vp[0] + .15, Vp[1]), "avion", "west")
    return figure(s)


FIGURES["c4_corrige"] = avion()


# c5 : la piste de ski (800 m, 20°)
def ski():
    U = .0058
    dh, dv = 800 * math.cos(20 * DEG), 800 * math.sin(20 * DEG)
    K, S, A = (0, 0), (0, dv * U), (dh * U, 0)
    DONNEES["c5"] = {"U": U, "K": K, "S": S, "A": A, "horizontal": dh, "denivele": dv}
    s = [r"\fill[otSky] %s -- %s -- %s -- cycle;" % (P(K), P(S), P(A)),
         r"\draw[geoReponse,line width=1.6pt] %s -- %s;" % (P(K), P(A)),
         r"\draw[geoReponse,line width=1.4pt,dash pattern=on 4pt off 2.5pt] %s -- %s;" % (P(K), P(S)),
         r"\draw[otMuted!85!black,line width=2.6pt] %s -- %s;" % (P(S), P(A))]
    s += angle_droit(S, K, A)
    s += arc(A, K, S, r"$20^\circ$", r=1.0, dl=2.0)
    s += lseg(S, A, "800 m", ext(S, A, K), d=.2)
    s += [r"\node[lab,anchor=north] at %s {%s\\{\rl côté adjacent}};" % (P((A[0] / 2, -.16)), V % r"$\approx 752$ m"),
          r"\node[lab,anchor=east] at %s {%s\\{\rl dénivelé}};" % (P((-.16, S[1] / 2)), V % r"$\approx 274$ m")]
    s += pt(S, "", 0) + pt(A, "", 0)
    s += mot((S[0], S[1] + .15), "départ", "south") + mot((A[0], -.16), "arrivée", "north")
    s += notes(-1.3, -1.05, [(r"$\sqrt{800^2 - 751{,}75\ldots^2} \approx 274$ m", "noteV"),
                             (r"et non $800 - 752 = 48$ m", "noteO")])
    return figure(s)


FIGURES["c5_corrige"] = ski()
