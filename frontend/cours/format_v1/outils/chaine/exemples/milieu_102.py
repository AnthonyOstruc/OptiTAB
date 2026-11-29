# Notion 102 « Nombres complexes : point de vue algébrique » (option maths expertes) — recentrée le 26/11.
# 10 exercices : 2 Découverte, 4 Entraînement, 2 Problème, 2 DS (maths expertes : contrôle continu, onglet « DS »).
# 954, 955, 958 gardés (EF à chaque question) ; 956, 957, 960, 961 passés en 563, 959, 962, 963, 1133 en 564 ; 7 nouveaux.
TYPES_ATTENDUS = ["Découverte"] * 2 + ["Entraînement"] * 4 + ["Problème"] * 2 + ["DS"] * 2
SANS_FIGURE_ENONCE = {"954", "955", "958", "7148", "7149", "7150", "7151", "7152", "7153", "7154"}
SANS_FIGURE_CORRIGE = {"7148", "7150", "7154"}  # équations et vrai ou faux : calculs algébriques, pas de schéma utile

import json
import subprocess
import sys

res = subprocess.run([sys.executable, str(ICI / "verif_algebrique.py")], capture_output=True, text=True, encoding="utf-8")
ok(res.returncode == 0 and "TOUT EST JUSTE" in res.stdout, "verif_algebrique.py : " + res.stdout[-800:] + res.stderr[-800:])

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
ok("Type examen" not in EXOS and "Type bac" not in EXOS, "étiquettes (maths expertes : pas de « Type bac »)")
ok(TITRE == "Nombres complexes : point de vue algébrique", f"titre {TITRE}")
ok(len(COURS) >= 14000, f"cours : {len(COURS)} caractères")
