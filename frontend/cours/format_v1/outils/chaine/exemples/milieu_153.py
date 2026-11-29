# Notion 153 « Suites numériques, modèles discrets » (Première) — reprise du 26/11 (programme 2026, 10 exercices au plus) :
# 2 Découverte, 5 Entraînement, 2 Problème, 1 DS.
TYPES_ATTENDUS = ["Découverte"] * 2 + ["Entraînement"] * 5 + ["Problème"] * 2 + ["DS"] * 1
# énoncés avec figure : 4602, 1424, 1351 (motif, escalier, rebonds), 1362 (deux contrats), 1347 (bilan du club) ; ailleurs, calculs purs ; corrigé de 1354 sans figure (calculs de termes)
SANS_FIGURE_ENONCE = {"1354", "7231", "1348", "1356", "1355"}
SANS_FIGURE_CORRIGE = {"1354"}

import json
import subprocess
import sys

for script, marque in (("verif_suites.py", "tout est juste"), ("verif_ajouts_20261126.py", "TOUT EST JUSTE")):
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
ok(TITRE == "Suites numériques, modèles discrets", f"titre {TITRE}")
ok(len(COURS) >= 14000, f"cours : {len(COURS)} caractères")
