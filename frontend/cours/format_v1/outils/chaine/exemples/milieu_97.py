
# Notion 97 « Schéma de Bernoulli et loi binomiale » — reprise du 26/11.
# 12 exercices : 3 Découverte, 3 Entraînement, 3 Problème, 3 Type bac (1116 et 1118 réécrits, 1121 passé en Type bac).
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 3 + ["Problème"] * 3 + ["Type bac"] * 3
SANS_FIGURE_ENONCE = {"1111", "1120", "1117", "1115", "1113", "1112", "1114", "1119", "1121", "1116", "1118"}
SANS_FIGURE_CORRIGE = set()

import json
import subprocess
import sys

res = subprocess.run([sys.executable, str(ICI / "verif_loi_binomiale.py")], capture_output=True, text=True, encoding="utf-8")
ok(res.returncode == 0 and "Tous les résultats publiés sont justes." in res.stdout, "verif_loi_binomiale.py : " + res.stdout[-800:] + res.stderr[-800:])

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
ok("Type examen" not in EXOS and "=== DS" not in EXOS, "étiquettes")
ok(TITRE == "Schéma de Bernoulli et loi binomiale", f"titre {TITRE}")
ok("## V. Méthodes du bac" in COURS, "cours : partie V")
