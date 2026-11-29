# Notion 103 « Divisibilité, division euclidienne et congruences » (option maths expertes) — recentrée le 26/11
# (PGCD/Bézout/Gauss → notion 565, nombres premiers/Fermat → notion 566).
# 11 exercices : 3 Découverte, 6 Entraînement, 1 Problème, 1 DS (maths expertes : contrôle continu, onglet « DS »).
TYPES_ATTENDUS = ["Découverte"] * 3 + ["Entraînement"] * 6 + ["Problème"] * 1 + ["DS"] * 1
SANS_FIGURE_ENONCE = {"1143", "1145", "1156", "1147", "1158", "1159", "1151", "1157", "1150", "1161", "nouveau-1", "7166"}
SANS_FIGURE_CORRIGE = set()

import json
import subprocess
import sys

res = subprocess.run([sys.executable, str(ICI / "verif_divisibilite_congruences.py")], capture_output=True, text=True, encoding="utf-8")
ok(res.returncode == 0 and "TOUT EST JUSTE" in res.stdout, "verif_divisibilite_congruences.py : " + res.stdout[-800:] + res.stderr[-800:])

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
ok(TITRE == "Divisibilité, division euclidienne et congruences", f"titre {TITRE}")
ok(len(COURS) >= 14000, f"cours : {len(COURS)} caractères")
ok("Programme de Terminale, option Mathématiques expertes" in COURS, "cours : programme officiel cité")
for eid in ("1144", "1146", "1148", "1149", "1152", "1153", "1154", "1155", "1160"):
    ok(f"Id: {eid}\n" not in EXOS, f"{eid} : exercice déplacé vers 565/566, ne doit plus être ici")
