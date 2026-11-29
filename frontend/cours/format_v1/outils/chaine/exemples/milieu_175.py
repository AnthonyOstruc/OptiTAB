# Notion 175 « Modéliser le hasard, calculer des probabilités » (Seconde) — reprise du 26/11 (programme 2026).
# 18 exercices : 4 Découverte, 11 Entraînement, 2 Problème, 1 DS.
TYPES_ATTENDUS = ["Découverte"] * 4 + ["Entraînement"] * 11 + ["Problème"] * 2 + ["DS"] * 1
SANS_FIGURE_ENONCE = {"1993", "1994", "2001", "7175", "1995", "1996", "1997", "3755", "1998", "1999", "2000", "3754", "2002",
                      "7176", "7177", "7178", "2003", "7179"}
SANS_FIGURE_CORRIGE = set()

import json
import subprocess
import sys

for script, marque in (("verif_probas.py", "tout est juste"), ("verif_ajouts_20261126.py", "TOUT EST JUSTE")):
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
ok(TITRE == "Modéliser le hasard, calculer des probabilités", f"titre {TITRE}")
ok(len(COURS) >= 14000, f"cours : {len(COURS)} caractères")
