# -*- coding: utf-8 -*-
"""Figures qu'il faut recompiler depuis la règle de lisibilité des traits (outils/lisibilite.py, 01/12).

Une figure change si : un de ses traits est renforcé ; elle utilise un style de PREAMBULE_EXTRA renforcé ; ou elle
utilise un style d'axe commun dont la grille a été renforcée (otWeb, otTrig, otBarres). Seules les figures utilisées
par le site (correspondance.json) sont listées.

    python outils/chaine/a_renforcer.py <niveau> [<niveau> …]          → « niveau dossier nb noms… » par chapitre
    python outils/chaine/a_renforcer.py --dossier <chemin>              → noms seuls (une ligne)
"""
import importlib.util
import json
import re
import sys
from pathlib import Path

OUTILS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(OUTILS))
from lisibilite import renforcer  # noqa: E402

RACINE = OUTILS.parent / "chantier"
AXES = ("otWeb", "otTrig", "otBarres")


def charger(dossier):
    fp = dossier / "figures" / "figures.py"
    sys.path.insert(0, str(fp.parent))
    try:
        spec = importlib.util.spec_from_file_location("fig_ren_%d" % abs(hash(str(fp))), fp)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
    finally:
        sys.path.pop(0)
    return mod


def styles_changes(extra):
    nouv, n = renforcer(extra)
    if not n:
        return set()
    noms = set()
    for nom in {m.group(1).strip() for m in re.finditer(r"([\w][\w ]*?)/\.style\s*=\s*\{", extra)}:
        a = re.search(re.escape(nom) + r"/\.style\s*=\s*\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}", extra)
        b = re.search(re.escape(nom) + r"/\.style\s*=\s*\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}", nouv)
        if a and b and a.group(1) != b.group(1):
            noms.add(nom)
    return noms


def a_recompiler(dossier):
    mod = charger(dossier)
    FIG = getattr(mod, "FIGURES", {})
    extra = getattr(mod, "PREAMBULE_EXTRA", "") or ""
    st = styles_changes(extra)
    cj = dossier / "figures" / "correspondance.json"
    utiles = None
    if cj.exists():
        corr = json.loads(cj.read_text(encoding="utf-8"))
        utiles = {v["fichier"][:-4] for zone in corr.values() for places in zone.values() for v in places.values()}
    out = []
    for nom, code in FIG.items():
        if utiles is not None and nom not in utiles:
            continue
        if renforcer(code)[1] or any(a in code for a in AXES) or any(re.search(r"[\[,]\s*" + re.escape(s) + r"\s*[,\]]", code) for s in st):
            out.append(nom)
    return out


if __name__ == "__main__":
    if sys.argv[1] == "--dossier":
        print(" ".join(a_recompiler(Path(sys.argv[2]).resolve())))
        raise SystemExit
    total = 0
    for niv in sys.argv[1:]:
        for fp in sorted((RACINE / niv).glob("*_*/figures/figures.py")):
            d = fp.parents[1]
            try:
                noms = a_recompiler(d)
            except Exception as exc:  # noqa: BLE001
                print(f"{niv} {d.name} ERREUR {type(exc).__name__}: {exc}"[:220])
                continue
            if noms:
                total += len(noms)
                print(f"{niv} {d.name} {len(noms)}")
    print(f"TOTAL {total}")
