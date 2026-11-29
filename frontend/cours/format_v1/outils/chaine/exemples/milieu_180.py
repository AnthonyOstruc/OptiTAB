
# Notion 180 « Manipulation des vecteurs, des droites et des plans de l’espace » — reprise du 25/11.
# 12 exercices : 2 Découverte, 2 Entraînement, 5 Problème, 3 Type bac ; 1102 et 1103 complétés (questions 4-5 et 3-4).
TYPES_ATTENDUS = ["Découverte"] * 2 + ["Entraînement"] * 2 + ["Problème"] * 5 + ["Type bac"] * 3
SANS_FIGURE_ENONCE = {"1094", "1095", "1096", "1100"}  # une figure placerait déjà les points et donnerait la réponse (alignement, coplanarité, positions)
SANS_FIGURE_CORRIGE = set()

import json
import subprocess
import sys

res = subprocess.run([sys.executable, str(ICI / "verif_vecteurs_espace.py")], capture_output=True, text=True, encoding="utf-8")
ok(res.returncode == 0 and res.stdout.strip().endswith("TOUT EST JUSTE"), "verif_vecteurs_espace.py : " + res.stdout[-800:] + res.stderr[-800:])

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
    for v in corr[genre].values():
        for p, w in v.items():
            ok((ICI / "figures" / "images" / w["fichier"]).exists(), f"{genre} : image absente {w['fichier']}")
ok("Type examen" not in EXOS and "=== DS" not in EXOS, "étiquettes")
ok(TITRE == "Manipulation des vecteurs, des droites et des plans de l’espace", f"titre {TITRE}")
ok("## VI. Méthodes du bac" in COURS, "cours : partie VI")
for eid, n in (("1102", 5), ("1103", 4)):
    b_ = [b for b in EXOS.split("\n===\n") if f"Id: {eid}" in b][0]
    ok(len(re.findall(r"^\d\. ", b_.split("Étapes:")[0], re.M)) == n, f"{eid} : {n} questions")


