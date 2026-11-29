# Notion 176 « Échantillonnage » (Seconde) — reprise du 26/11 (hors programme 2026 : approfondissement, 10 exercices) :
# 2 Découverte, 6 Entraînement, 2 Problème (chapitre d’approfondissement : pas de DS ajouté).
TYPES_ATTENDUS = ["Découverte"] * 2 + ["Entraînement"] * 6 + ["Problème"] * 2
# énoncés : données numériques ou programmes, sauf le nuage de 3753 ; corrigés de 2004 et 2010 sans figure (calculs de fréquences, lecture de programme)
SANS_FIGURE_ENONCE = {"2004", "3752", "2009", "2010", "2007", "2006", "2005", "2008", "2011"}
SANS_FIGURE_CORRIGE = {"2004", "2010"}

import json
import subprocess
import sys

for script, marque in (("verif_echantillonnage.py", "tout est juste"), ("verif_ajouts_20261126.py", "TOUT EST JUSTE")):
    res = subprocess.run([sys.executable, str(ICI / script)], capture_output=True, text=True, encoding="utf-8")
    ok(res.returncode == 0 and marque in res.stdout, f"{script} : " + res.stdout[-600:] + res.stderr[-600:])

corr = json.loads((ICI / "figures" / "correspondance.json").read_text(encoding="utf-8"))
for b_ in EXOS.split("\n===\n"):
    if "Id: " not in b_:
        continue
    cle = re.search(r"^Id: (\S+)$", b_, re.M).group(1)
    nums = sorted({int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", b_)})
    ok(sorted(int(p) for p in corr["exercices"].get(cle, {})) == nums, f"{cle} : images du texte {nums} ≠ correspondance")
    for p, v in corr["exercices"].get(cle, {}).items():
        ok((ICI / "figures" / "images" / v["fichier"]).exists(), f"{cle} : image absente {v['fichier']}")
for genre, txt in (("cours", COURS), ("fiches", FICHE)):
    nums = sorted({int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", txt)})
    ok(sorted(int(p) for v in corr[genre].values() for p in v) == nums, f"{genre} : images {nums}")
ok(TITRE == "Échantillonnage", f"titre {TITRE}")
ok(len(COURS) >= 14000, f"cours : {len(COURS)} caractères")
