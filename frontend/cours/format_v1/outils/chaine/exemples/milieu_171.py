# Notion 171 « Se constituer un répertoire de fonctions de référence » (Seconde) — reprise du 26/11 (programme 2026).
# 17 exercices : 6 Découverte (dont 2 approfondissements : racine carrée, cube), 8 Entraînement, 2 Problème, 1 DS.
TYPES_ATTENDUS = ["Découverte"] * 6 + ["Entraînement"] * 8 + ["Problème"] * 2 + ["DS"] * 1
# énoncés avec figure : 3744 (courbe de l’inverse), 7184 (courbe de |x|), 7186 (QCM, 4 courbes), 7187 (DS)
SANS_FIGURE_ENONCE = {"2025", "2026", "2027", "2028", "2029", "2030", "3743", "2031", "2032", "7185", "2033",
                      "2034", "3745"}
SANS_FIGURE_CORRIGE = set()

import json
import subprocess
import sys

for script, marque in (("verif_fonctions.py", "tous corrects"), ("verif_ajouts_20261126.py", "TOUT EST JUSTE")):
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
ok(TITRE == "Se constituer un répertoire de fonctions de référence", f"titre {TITRE}")
ok(len(COURS) >= 14000, f"cours : {len(COURS)} caractères")
