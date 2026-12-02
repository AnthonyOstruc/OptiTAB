# -*- coding: utf-8 -*-
"""Règle de lisibilité des traits (consigne du propriétaire du 01/12 : « les traits ne sont pas bien visibles »).

Appliquée par figures_livre.py à CHAQUE figure avant compilation (tous niveaux) : un trait dont le contraste visible
est trop faible (couleur trop claire × trait trop fin, à la taille d'affichage du site) est renforcé — couleur plus
foncée de la même famille, épaisseur au moins 0,55 pt. Cas typique : le quadrillage 10 × 10 du chapitre 129
(otNavy!30, 0,3 pt) ou les quadrillages en otRule (0,5 pt) sur lesquels l'élève compte des carreaux.

Contraste visible = (1 − luminance de la couleur) × min(1, épaisseur en pixels affichés) ; export à 240 ppp,
affichage à la moitié. Seuil : SEUIL ; cible après renforcement : CIBLE.
"""
import math
import re

SEUIL = 0.22
CIBLE = 0.30
EPAISSEUR_MIN = 0.55
PX_PAR_PT = 240 / 72 / 2
HEX = {"otNavy": "1B3C8E", "otInk": "1C2130", "otMuted": "6B7385", "otRule": "D5DAE3", "otGreen": "5FAC60",
       "otGreenDark": "3B8544", "otOrange": "F0A23B", "otRed": "E0574C", "black": "000000", "gray": "808080"}
# couleurs de remplacement : les gris clairs deviennent du gris (otMuted), les autres gardent leur famille
FAMILLE = {"otRule": "otMuted", "gray": "otMuted", "black": "otMuted", "otInk": "otMuted"}
COUL = re.compile(r"^(otNavy|otInk|otMuted|otRule|otGreenDark|otGreen|otOrange|otRed|black|gray)(?:!(\d+(?:\.\d+)?))?(?:!(white))?$")


def _lum(hexa):
    r, g, b = (int(hexa[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def _sombre(nom):
    return 1 - _lum(HEX[nom])


def _decouper(opts):
    """Découpe une liste d'options TikZ au premier niveau (virgules hors accolades et crochets)."""
    out, cur, prof = [], "", 0
    for ch in opts:
        if ch in "{[(":
            prof += 1
        elif ch in "}])":
            prof -= 1
        if ch == "," and prof == 0:
            out.append(cur)
            cur = ""
        else:
            cur += ch
    out.append(cur)
    return out


def _epaisseur(toks):
    for t in toks:
        m = re.match(r"\s*line width\s*=\s*([\d.]+)\s*pt\s*$", t)
        if m:
            return float(m.group(1))
    for t in toks:
        s = t.strip()
        for mot, v in (("ultra thin", .1), ("very thin", .2), ("semithick", .6), ("very thick", 1.2),
                       ("ultra thick", 1.6), ("thick", .8), ("thin", .4)):
            if s == mot:
                return v
    return .4


def _traiter(opts, genre="draw"):
    """Renforce une liste d'options si sa couleur de trait est trop pâle ; renvoie (options, changé).
    genre : « draw », « filldraw » (seule la couleur draw= compte : la couleur nue colore aussi le fond)
    ou « style » (seulement les styles de trait : avec une épaisseur, draw=, step ou un pointillé)."""
    toks = _decouper(opts)
    if genre == "style" and not any(re.match(r"\s*(line width|draw\s*=|step|dash|dashed|dotted)", t) for t in toks):
        return opts, False
    idx, prefixe, m = None, "", None
    for k, t in enumerate(toks):
        s = t.strip()
        if s.startswith(("draw=", "color=")):
            p, c = s.split("=", 1)
            mm = COUL.match(c.strip())
            if mm:
                idx, prefixe, m = k, p + "=", mm
        elif idx is None and genre != "filldraw":
            mm = COUL.match(s)
            if mm:
                idx, prefixe, m = k, "", mm
    if idx is None:
        return opts, False
    if any(t.strip().startswith(("draw opacity", "opacity")) for t in toks):
        return opts, False
    base = m.group(1)
    pct = float(m.group(2)) / 100 if m.group(2) else 1.0
    w = _epaisseur(toks)
    contraste = _sombre(base) * pct * min(1.0, w * PX_PAR_PT)
    if contraste >= SEUIL:
        return opts, False
    w2 = max(w, EPAISSEUR_MIN)
    fam = FAMILLE.get(base, base)
    p2 = min(100, math.ceil(100 * CIBLE / (_sombre(fam) * min(1.0, w2 * PX_PAR_PT))))
    toks[idx] = (" " if toks[idx].startswith(" ") else "") + prefixe + ("%s!%d" % (fam, p2) if p2 < 100 else fam)
    toks = [t for t in toks if not re.match(r"\s*(line width\s*=.*|ultra thin|very thin|thin)\s*$", t)]
    toks.append("line width=%.2fpt" % w2)
    return ",".join(toks), True


def _crochet_fermant(texte, i):
    """Indice du « ] » qui ferme le « [ » en position i (accolades et crochets imbriqués)."""
    prof = 0
    for j in range(i, len(texte)):
        c = texte[j]
        if c in "[{":
            prof += 1
        elif c in "]}":
            prof -= 1
            if prof == 0:
                return j
    return -1


def renforcer(texte):
    """Renvoie (texte renforcé, nombre de traits renforcés)."""
    n = 0
    out, i = [], 0
    motif = re.compile(r"\\(?:draw|filldraw)\s*\[|(?:/\.(?:append )?style|grid style|major grid style|minor grid style)\s*=\s*\{")
    for mo in motif.finditer(texte):
        if mo.start() < i:
            continue
        ouvre = mo.end() - 1
        ferme = _crochet_fermant(texte, ouvre)
        if ferme < 0:
            continue
        opts = texte[ouvre + 1:ferme]
        tete = mo.group(0)
        genre = "filldraw" if "filldraw" in tete else ("draw" if tete.startswith(chr(92) + "draw") else "style")
        opts, n_dedans = renforcer(opts)          # listes imbriquées (grid style dans un style d'axe…)
        nouv, ch = _traiter(opts, genre)
        out.append(texte[i:ouvre + 1])
        out.append(nouv)
        i = ferme
        n += ch + n_dedans
    out.append(texte[i:])
    return "".join(out), n


if __name__ == "__main__":
    for essai in (r"\draw[otNavy!30,line width=.3pt] (0,0) -- (1,0);", r"\draw[quad,step=1] (0,0) grid (3,3);",
                  r"\tikzset{quad/.style={otRule,line width=.5pt}}", r"\draw[otMuted,line width=.6pt] (0,0)--(1,1);",
                  r"\filldraw[fill=otSky,draw=otNavy!25,line width=.4pt] (0,0) rectangle (1,1);",
                  r"grid style={otRule!75,line width=0.35pt}", r"\draw[otRule] (0,0) grid (2,2);",
                  r"\draw[otGreen!40,line width=.4pt,dash pattern=on 2pt off 1pt] (0,0) -- (1,1);",
                  chr(92) + "tikzset{zone/.style={otOrange!28}}", chr(92) + "filldraw[otGreen!20] (0,0) circle (1);",
                  r"quad/.style={otRule,line width=.5pt},"):
        print(renforcer(essai))
