# -*- coding: utf-8 -*-
"""Modèles chimiques de la notion 434 (titrages pH-métriques et conductimétriques).

Toutes les courbes des figures sont CALCULÉES ici (et revérifiées par verif_434.py) :
- pH : électroneutralité exacte, autoprotolyse de l'eau (Ke = 1,0e-14 à 25 °C),
  acides et bases forts (totalement dissociés), couples faibles de Ka donné ;
- conductivité : loi de Kohlrausch, sigma = somme des lambda_i [X_i], avec la dilution.

Unités : volumes en mL, concentrations en mol/L, lambda en mS.m2.mol-1,
sigma renvoyée en mS.cm-1 (1 mS.cm-1 = 100 mS.m-1).
"""
from math import log10

KE = 1.0e-14
# Conductivités molaires ioniques à 25 °C (mS.m2.mol-1), valeurs des tables usuelles
LAMBDA = {"H3O+": 35.0, "HO-": 19.9, "Na+": 5.01, "Cl-": 7.63, "NO3-": 7.14,
          "Ag+": 6.19, "CH3COO-": 4.09, "NH4+": 7.35, "K+": 7.35}
PKA = {"CH3COOH": 4.76, "NH4+": 9.25, "aspirine": 3.5}


def _h_solution(bilan):
    """Résout bilan(h) = 0, bilan croissante de h = [H3O+] (mol/L), par dichotomie sur log h."""
    bas, haut = -15.0, 1.0
    for _ in range(120):
        m = (bas + haut) / 2
        if bilan(10 ** m) > 0:
            haut = m
        else:
            bas = m
    return 10 ** ((bas + haut) / 2)


def h_melange(cations_forts=0.0, anions_forts=0.0, acides_faibles=(), bases_faibles=()):
    """[H3O+] d'un mélange (concentrations dans le mélange, mol/L).

    cations_forts : somme des concentrations des cations spectateurs (Na+…)
    anions_forts  : somme des concentrations des anions spectateurs (Cl-, NO3-…)
    acides_faibles: [(c_totale, Ka)] couples AH/A- introduits sous forme AH (ou A-, peu importe : c totale)
    bases_faibles : [(c_totale, Ka)] couples BH+/B (c totale de B + BH+)
    Électroneutralité : h + cat + sum[BH+] = Ke/h + an + sum[A-].
    """
    def bilan(h):
        s = h + cations_forts - KE / h - anions_forts
        for c, ka in bases_faibles:
            s += c * h / (h + ka)
        for c, ka in acides_faibles:
            s -= c * ka / (ka + h)
        return s
    return _h_solution(bilan)


def ph(h):
    return -log10(h)


# ------------------------------------------------------------------ titrages pH-métriques
def ph_acide_par_soude(v, va, ca, cb, pka=None, eau=0.0):
    """pH après ajout de v mL de soude (cb) à va mL d'acide (ca) ; pka=None : acide fort."""
    vt = va + v + eau
    na = cb * v / vt
    c = ca * va / vt
    if pka is None:
        h = h_melange(cations_forts=na, anions_forts=c)
    else:
        h = h_melange(cations_forts=na, acides_faibles=[(c, 10 ** -pka)])
    return ph(h)


def ph_base_par_acide(v, vb, cb, ca, pka=None, eau=0.0):
    """pH après ajout de v mL d'acide chlorhydrique (ca) à vb mL de base (cb) ; pka=None : soude."""
    vt = vb + v + eau
    cl = ca * v / vt
    c = cb * vb / vt
    if pka is None:
        h = h_melange(cations_forts=c, anions_forts=cl)
    else:
        h = h_melange(anions_forts=cl, bases_faibles=[(c, 10 ** -pka)])
    return ph(h)


def serie(fonction, v_max, pas=0.05):
    """Liste de (V, pH) de 0 à v_max."""
    n = int(round(v_max / pas))
    return [(round(k * pas, 4), fonction(k * pas)) for k in range(n + 1)]


def derivee(points):
    """Dérivée numérique (différences centrées) : liste de (V, dpH/dV)."""
    out = []
    for k in range(1, len(points) - 1):
        (v0, y0), (v1, _), (v2, y2) = points[k - 1], points[k], points[k + 1]
        out.append((v1, (y2 - y0) / (v2 - v0)))
    return out


def tangentes(points, ve, frac=0.85):
    """Méthode des tangentes parallèles, appliquée à la courbe calculée.

    La pente commune est celle de la courbe au point d'abscisse frac x VE (dans le
    « coude » qui précède le saut) ; on cherche le point du coude qui suit le saut
    où la courbe a la même pente. Renvoie
    (V1, pH1, V2, pH2, pente signée, b1, b2, bm, VE_lu, pHE_lu)
    avec les droites pH = p V + b1, p V + b2 et la parallèle équidistante p V + bm.
    """
    d = derivee(points)
    signe = 1 if points[-1][1] > points[0][1] else -1
    pente = abs(min(d, key=lambda t: abs(t[0] - frac * ve))[1])
    # coude avant : dernier point avant VE où |dpH/dV| passe au-dessus de la pente
    avant = [(v, y) for v, y in d if v < ve and abs(y) <= pente]
    apres = [(v, y) for v, y in d if v > ve and abs(y) <= pente]
    v1 = max(v for v, _ in avant)
    v2 = min(v for v, _ in apres)
    p = signe * pente
    y1 = dict(points)[v1]
    y2 = dict(points)[v2]
    b1, b2 = y1 - p * v1, y2 - p * v2
    bm = (b1 + b2) / 2
    # intersection de la parallèle médiane avec la courbe
    best = None
    for (va_, ya), (vb_, yb) in zip(points, points[1:]):
        fa, fb = ya - (p * va_ + bm), yb - (p * vb_ + bm)
        if fa == 0 or fa * fb < 0:
            t = fa / (fa - fb) if fa != fb else 0
            best = (va_ + t * (vb_ - va_), ya + t * (yb - ya))
            break
    return v1, y1, v2, y2, p, b1, b2, bm, best[0], best[1]


# ------------------------------------------------------------------ conductimétrie
def sigma_mS_cm(especes, vt_ml):
    """especes = {ion: quantité en mmol} ; vt en mL → sigma en mS/cm.

    [X] (mol/m3) = n (mmol) / V (L) ; sigma (mS/m) = sum lambda x [X] ; /100 pour mS/cm.
    """
    vt = vt_ml / 1000
    return sum(LAMBDA[ion] * n / vt for ion, n in especes.items()) / 100


def sigma_acide_fort_par_soude(v, va, ca, cb, eau):
    """HCl (va, ca) + eau, titré par la soude (cb) : réaction totale, ions H3O+ et HO- en excès."""
    n0, nb = ca * va, cb * v
    h, oh = max(n0 - nb, 0.0), max(nb - n0, 0.0)
    return sigma_mS_cm({"H3O+": h, "Cl-": n0, "Na+": nb, "HO-": oh}, va + eau + v)


def sigma_soude_par_acide_fort(v, vb, cb, ca, eau):
    n0, na = cb * vb, ca * v
    oh, h = max(n0 - na, 0.0), max(na - n0, 0.0)
    return sigma_mS_cm({"HO-": oh, "Na+": n0, "Cl-": na, "H3O+": h}, vb + eau + v)


def sigma_chlorure_par_argent(v, v0, c_cl, c_ag, eau):
    """Cl- (et Na+) titrés par le nitrate d'argent : Ag+ + Cl- -> AgCl(s)."""
    n0, nag = c_cl * v0, c_ag * v
    return sigma_mS_cm({"Na+": n0, "Cl-": max(n0 - nag, 0.0), "Ag+": max(nag - n0, 0.0), "NO3-": nag},
                       v0 + eau + v)


def sigma_exacte(v, v0, eau, cb_soude=0.0, c_acide_fort=0.0, c_ethanoique=0.0,
                 c_ammoniac=0.0, ca_hcl=0.0):
    """Conductivité calculée avec l'équilibre exact (acides/bases faibles), en mS/cm.

    v0 mL de solution titrée (c_acide_fort de HCl, c_ethanoique, c_ammoniac) + eau,
    titrée par v mL de soude (cb_soude) OU d'acide chlorhydrique (ca_hcl).
    """
    vt = v0 + eau + v
    na = cb_soude * v / vt
    cl = (c_acide_fort * v0 + ca_hcl * v) / vt
    acides = [(c_ethanoique * v0 / vt, 10 ** -PKA["CH3COOH"])] if c_ethanoique else []
    bases = [(c_ammoniac * v0 / vt, 10 ** -PKA["NH4+"])] if c_ammoniac else []
    h = h_melange(cations_forts=na, anions_forts=cl, acides_faibles=acides, bases_faibles=bases)
    oh = KE / h
    conc = {"H3O+": h, "HO-": oh, "Na+": na, "Cl-": cl}
    if c_ethanoique:
        c, ka = acides[0]
        conc["CH3COO-"] = c * ka / (ka + h)
    if c_ammoniac:
        c, ka = bases[0]
        conc["NH4+"] = c * h / (h + ka)
    # concentrations en mol/L -> mol/m3 (x1000) ; mS/m -> mS/cm (/100)
    return sum(LAMBDA[i] * x * 1000 for i, x in conc.items()) / 100


def droite(points):
    """Droite des moindres carrés (pente, ordonnée à l'origine)."""
    n = len(points)
    sx = sum(x for x, _ in points)
    sy = sum(y for _, y in points)
    sxx = sum(x * x for x, _ in points)
    sxy = sum(x * y for x, y in points)
    a = (n * sxy - sx * sy) / (n * sxx - sx * sx)
    return a, (sy - a * sx) / n


def intersection(d1, d2):
    (a1, b1), (a2, b2) = d1, d2
    x = (b2 - b1) / (a1 - a2)
    return x, a1 * x + b1


# ------------------------------------------------------------------ données des titrages du chapitre
# Cours : acide éthanoïque et acide chlorhydrique à 5,00e-2 mol/L (20,0 mL), soude à 0,100 mol/L
COURS_PH = dict(va=20.0, ca=5.00e-2, cb=0.100)          # VE = 10,0 mL
# Cours : 20,0 mL d'acide chlorhydrique à 1,00e-2 mol/L + 180 mL d'eau, soude à 0,100 mol/L
COURS_SIGMA = dict(va=20.0, ca=1.00e-2, cb=0.100, eau=180.0)   # VE = 2,00 mL
# Exercice 3 : 20,0 mL d'acide chlorhydrique à 1,50e-2, soude à 2,00e-2   -> VE = 15,0 mL
EX3 = dict(va=20.0, ca=1.50e-2, cb=2.00e-2)
# Exercice 4 : 10,0 mL d'acide éthanoïque à 0,100, soude à 0,100            -> VE = 10,0 mL
EX4 = dict(va=10.0, ca=0.100, cb=0.100)
# Exercice 5 : vinaigre dilué dix fois (1,00e-1 mol/L), 10,0 mL, soude 0,100 -> VE = 10,0 mL
EX5 = dict(va=10.0, ca=0.100, cb=0.100)
# Les concentrations « vraies » des titrages conductimétriques sont réglées pour que
# l'intersection des deux droites (lecture de l'élève, dilution comprise) tombe sur une
# valeur ronde ; verif_434.py recalcule cette lecture à partir des points tracés.
# Exercice 6 : 20,0 mL de soude + 180 mL d'eau, HCl à 5,00e-2                -> VE lu = 10,0 mL
EX6 = dict(vb=20.0, cb=2.534e-2, ca=5.00e-2, eau=180.0)
# Exercice 8 : 10,0 mL de sérum + 200 mL d'eau, AgNO3 à 0,100              -> VE lu = 15,2 mL
EX8 = dict(v0=10.0, c_cl=0.1533, c_ag=0.100, eau=200.0)
# Exercice 9 : aspirine, 25,0 mL de S (n = m/(10 M), m = 495 mg), soude 2,00e-2, pKa 3,5
M_ASPIRINE = 180.16
EX9 = dict(va=25.0, ca=0.495 / M_ASPIRINE / 10 / 0.0250, cb=2.00e-2)      # VE ≈ 13,7 mL
# Exercice 10 : S = vinaigre dilué 20 fois : HCl 0,0150 + CH3COOH 0,0400 ; 20,0 mL + 180 mL, soude 0,100
EX10 = dict(v0=20.0, eau=180.0, c_acide_fort=0.01447, c_ethanoique=0.04106, cb=0.100)  # VE1 lu = 3,0 ; VE2 lu = 11,0
# Exercice 11 : déboucheur dilué 50 fois (soude 8,60e-2), 20,0 mL, HCl 0,100 -> VE = 17,2 mL
EX11 = dict(vb=20.0, cb=8.60e-2, ca=0.100)
# Exercice 12 : ammoniaque diluée 20 fois, 10,0 mL + 190 mL d'eau, HCl 0,100 -> VE lu = 14,0 mL
EX12 = dict(v0=10.0, eau=190.0, c_ammoniac=0.1417, ca=0.100)
