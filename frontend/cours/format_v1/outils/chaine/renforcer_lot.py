# -*- coding: utf-8 -*-
"""Recompile, chapitre par chapitre, les figures touchées par la règle de lisibilité (01/12), puis relance la
vérification du chapitre. N'écrit RIEN en base : la publication se fait ensuite niveau par niveau avec
publier_lot.ps1, seulement pour les chapitres « ok ».

    python outils/chaine/renforcer_lot.py <journal.jsonl> <niveau> [<niveau> …] [--sauf 6e/137]

Journal : une ligne JSON par chapitre {niveau, dossier, id, figures, echecs, verif, ok}. Relançable : les chapitres
déjà « ok » dans le journal sont sautés.
"""
import json
import subprocess
import sys
from pathlib import Path

CHAINE = Path(__file__).resolve().parent
FV1 = CHAINE.parents[1]
sys.path.insert(0, str(CHAINE))
from a_renforcer import a_recompiler  # noqa: E402

args = sys.argv[1:]
journal = Path(args.pop(0))
sauf = set()
if "--sauf" in args:
    k = args.index("--sauf")
    sauf = set(args[k + 1].split(","))
    del args[k:k + 2]
faits = set()
if journal.exists():
    for l in journal.read_text(encoding="utf-8").splitlines():
        r = json.loads(l)
        if r.get("ok"):
            faits.add((r["niveau"], r["dossier"]))


def verif(d):
    pref = d.name.split("_")[0]
    cand = d / f"verif_{pref}.py"
    if not cand.exists():
        autres = [p for p in sorted(d.glob("verif_*.py")) if "origine" not in p.name and "transition" not in p.name]
        if not autres:
            return None, "pas de verif"
        cand = autres[0]
    r = subprocess.run([sys.executable, cand.name], cwd=d, capture_output=True, text=True, encoding="utf-8", errors="replace",
                       env={**__import__("os").environ, "PYTHONUTF8": "1"}, timeout=1200)
    der = (r.stdout.strip().splitlines() or [""])[-1][:160]
    return r.returncode == 0, der


for niv in args:
    for fp in sorted((FV1 / "chantier" / niv).glob("*_*/figures/figures.py")):
        d = fp.parents[1]
        cle = f"{niv}/{d.name.split('_')[0]}"
        if cle in sauf or (niv, d.name) in faits:
            continue
        try:
            noms = a_recompiler(d)
        except Exception as exc:  # noqa: BLE001
            ligne = {"niveau": niv, "dossier": d.name, "id": d.name.split("_")[0], "erreur": f"{type(exc).__name__}: {exc}"[:200], "ok": False}
            journal.open("a", encoding="utf-8").write(json.dumps(ligne, ensure_ascii=False) + "\n")
            continue
        if not noms:
            continue
        r = subprocess.run([sys.executable, str(FV1 / "outils" / "figures_livre.py"), ".", "--jobs", "6", *noms], cwd=d,
                           capture_output=True, text=True, encoding="utf-8", errors="replace",
                           env={**__import__("os").environ, "PYTHONUTF8": "1"}, timeout=7200)
        echecs = [l[:300] for l in r.stdout.splitlines() if l.startswith("✗")]
        ok_v, der = verif(d)
        ligne = {"niveau": niv, "dossier": d.name, "id": d.name.split("_")[0], "figures": len(noms), "echecs": echecs,
                 "verif": der, "ok": (not echecs) and bool(ok_v)}
        journal.open("a", encoding="utf-8").write(json.dumps(ligne, ensure_ascii=False) + "\n")
        print(f"{niv}/{d.name} : {len(noms)} figures, {len(echecs)} échec(s), verif {'ok' if ok_v else 'KO'}", flush=True)
