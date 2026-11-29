
# Notion 95 « Combinatoire et dénombrement » — reprise du 26/11.
# 12 exercices : 4 Découverte, 2 Entraînement, 4 Problème, 2 Type bac (5260 « Type examen » et 1272 « DS » passés en Type bac).
TYPES_ATTENDUS = ["Découverte"] * 4 + ["Entraînement"] * 2 + ["Problème"] * 4 + ["Type bac"] * 2
SANS_FIGURE_ENONCE = {"1263", "1264", "1265", "1266", "1268", "1267", "1270", "1269", "5260", "1272"}
SANS_FIGURE_CORRIGE = set()

import json
import subprocess
import sys

res = subprocess.run([sys.executable, str(ICI / "verif_combinatoire.py")], capture_output=True, text=True, encoding="utf-8")
ok(res.returncode == 0 and "tout est juste" in res.stdout, "verif_combinatoire.py : " + res.stdout[-800:] + res.stderr[-800:])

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
ok(TITRE == "Combinatoire et dénombrement", f"titre {TITRE}")
ok("## VI. Méthodes du bac" in COURS, "cours : partie VI")
b_ = [b for b in EXOS.split("\n===\n") if "Id: 1272" in b][0]
ok(len(re.findall(r"^\d+\. ", b_.split("Étapes:")[0], re.M)) == 10, "1272 : 10 questions")
