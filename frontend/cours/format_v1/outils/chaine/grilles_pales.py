# -*- coding: utf-8 -*-
"""Relevé des quadrillages trop pâles (consigne du 01/12 : « les traits ne sont pas bien visibles »).

Pour chaque figure de chaque chapitre (figures/figures.py, transitions comprises), on estime le contraste
visible de chaque trait : (1 − luminance de la couleur) × min(1, épaisseur en pixels affichés). Une figure est
signalée si elle contient au moins SEUIL_N traits de grille (ou une commande « grid ») dont le contraste est
inférieur à SEUIL_C — c'est le cas du carré 10 × 10 du chapitre 129 avant correction (otNavy!30, 0,3 pt).

    python outils/chaine/grilles_pales.py [niveau …]        → tableau chapitre / figures signalées
"""
import importlib.util
import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2] / "chantier"
COULEURS = {"otNavy": "1B3C8E", "otInk": "1F2937", "otMuted": "6B7385", "otRule": "D5DAE3", "otSky": "EAF0FA",
            "otGreen": "2E9E5B", "otGreenDark": "2E7D32", "otOrange": "F2994A", "black": "000000", "gray": "808080",
            "white": "FFFFFF"}
SEUIL_C = 0.22
SEUIL_N = 6
PX_PAR_PT = 240 / 72 / 2          # export à 240 ppp, affiché à moitié


def lum(hexa):
    r, g, b = (int(hexa[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def couleur(opts):
    m = re.search(r"\b(otNavy|otInk|otMuted|otRule|otSky|otGreenDark|otGreen|otOrange|black|gray)(?:!(\d+))?(?:!(\w+))?", opts)
    if not m:
        return None
    base = 1 - lum(COULEURS[m.group(1)])
    pct = int(m.group(2)) / 100 if m.group(2) else 1.0
    return base * pct


def epaisseur(opts):
    m = re.search(r"line width=([\d.]+)\s*pt", opts)
    if m:
        return float(m.group(1))
    for mot, v in (("ultra thin", .1), ("very thin", .2), ("semithick", .6), ("very thick", 1.2), ("ultra thick", 1.6),
                   ("thick", .8), ("thin", .4)):
        if mot in opts:
            return v
    return .4


def styles(code_entier):
    return {m.group(1): m.group(2) for m in re.finditer(r"(\w[\w ]*)/\.style=\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}", code_entier)}


def resoudre(opts, st):
    morceaux = [o.strip() for o in opts.split(",")]
    out = []
    for o in morceaux:
        out.append(st.get(o, o))
    return ",".join(out)


def contraste(opts, st):
    o = resoudre(opts, st)
    c = couleur(o)
    if c is None:
        return None
    return c * min(1.0, epaisseur(o) * PX_PAR_PT)


def figures_du_chapitre(dossier):
    fp = dossier / "figures" / "figures.py"
    sys.path.insert(0, str(fp.parent))
    try:
        spec = importlib.util.spec_from_file_location("fig_audit_%d" % abs(hash(str(fp))), fp)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
    finally:
        sys.path.pop(0)
    preambule = getattr(mod, "PREAMBULE_EXTRA", "") or ""
    return getattr(mod, "FIGURES", {}), styles(preambule)


def figures_utilisees(dossier):
    cj = dossier / "figures" / "correspondance.json"
    if not cj.exists():
        return None
    corr = json.loads(cj.read_text(encoding="utf-8"))
    return {v["fichier"][:-4] for zone in corr.values() for places in zone.values() for v in places.values()}


def auditer(dossier):
    FIG, st = figures_du_chapitre(dossier)
    utiles = figures_utilisees(dossier)
    sortie = []
    for nom, code in FIG.items():
        if utiles is not None and nom not in utiles:
            continue
        st2 = dict(st)
        st2.update(styles(code))
        pales = 0
        for m in re.finditer(r"\\draw\[([^\]]*)\]([^;]*);", code):
            c = contraste(m.group(1), st2)
            if c is not None and c < SEUIL_C:
                pales += 10 if " grid " in m.group(2) else 1
        if pales >= SEUIL_N:
            sortie.append((nom, pales))
    return sortie


if __name__ == "__main__":
    niveaux = sys.argv[1:] or sorted(p.name for p in RACINE.iterdir() if p.is_dir())
    total = 0
    for niv in niveaux:
        for d in sorted((RACINE / niv).glob("*_*/figures/figures.py")):
            dossier = d.parents[1]
            try:
                res = auditer(dossier)
            except Exception as exc:  # noqa: BLE001
                print(f"{niv}/{dossier.name} : ERREUR {type(exc).__name__} {exc}"[:200])
                continue
            if res:
                total += len(res)
                print(f"{niv}/{dossier.name} : {len(res)} figure(s) — " + ", ".join(n for n, _ in res[:8]) + (" …" if len(res) > 8 else ""))
    print(f"TOTAL : {total} figure(s) à quadrillage pâle")
