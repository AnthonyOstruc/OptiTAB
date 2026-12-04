"""Repère les formules en ligne trop longues pour un téléphone (rendu réduit par MathJax).

    python formules_longues.py <dossier quiz> [seuil]
"""
import importlib.util
import re
import sys
from pathlib import Path

d = Path(sys.argv[1])
seuil = int(sys.argv[2]) if len(sys.argv) > 2 else 34
spec = importlib.util.spec_from_file_location("q", d / "quiz.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
n = 0
for bloc in m.QUIZ["quiz"]:
    textes = [("contexte", bloc.get("contexte", ""))]
    for q in bloc["questions"]:
        for champ in ("explication", "enonce"):
            textes.append((q["id"] + " " + champ, q.get(champ, "")))
        for c in q.get("choix", []) + q.get("etapes", []) + q.get("gauche", []) + q.get("droite", []):
            textes.append((q["id"] + " choix", c))
    for nom, texte in textes:
        for seg in re.findall(r"\$([^$]+)\$", texte):
            t = re.sub(r"\\mathrm\{([^}]*)\}", r"\1", seg)
            t = re.sub(r"\\(dfrac|tfrac|frac|left|right|cdot|times|approx|rho|pi|Delta|ell|sqrt|mathrm|vec)", "x", t)
            t = re.sub(r"\\[,; ]", "", t)
            t = re.sub(r"[{}\\ ^_]", "", t)
            if len(t) > seuil:
                n += 1
                print(f"{nom} ({len(t)}) : {seg[:140]}")
print(f"{n} formule(s) longue(s)")
