
# Notion 92 « Orthogonalité et distances dans l’espace » — reprise du 25/11.
# 11 exercices : 5 Découverte, 2 Entraînement, 2 Problème, 2 Type bac (982 passé en « Type bac ») ;
# 1107 complété (questions 3-4), 1105 complété (questions 3-5).
TYPES_ATTENDUS = ["Découverte"] * 5 + ["Entraînement"] * 2 + ["Problème"] * 2 + ["Type bac"] * 2
SANS_FIGURE_ENONCE = {"978", "981", "979", "1107", "976", "975", "982"}  # exercices en coordonnées ou sans repère : figures dans les corrigés
SANS_FIGURE_CORRIGE = set()

import json
import subprocess
import sys

res = subprocess.run([sys.executable, str(ICI / "verif_produit_scalaire.py")], capture_output=True, text=True, encoding="utf-8")
ok(res.returncode == 0 and "toutes les assertions passent" in res.stdout, "verif_produit_scalaire.py : " + res.stdout[-800:] + res.stderr[-800:])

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
ok(TITRE == "Orthogonalité et distances dans l’espace", f"titre {TITRE}")
ok("## V. Méthodes du bac" in COURS, "cours : partie V")
for eid, n in (("1107", 4), ("1105", 5)):
    b_ = [b for b in EXOS.split("\n===\n") if f"Id: {eid}" in b][0]
    ok(len(re.findall(r"^\d\. ", b_.split("Étapes:")[0], re.M)) == n, f"{eid} : {n} questions")
