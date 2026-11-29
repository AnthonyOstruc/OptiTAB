# Notion 565 « PGCD, théorèmes de Bézout et de Gauss » (option maths expertes) — créée le 26/11.
# 10 exercices : 1 Découverte, 5 Entraînement, 2 Problème, 2 DS (maths expertes : contrôle continu, onglet « DS »).
# 1144, 1148, 1152, 1160, 1153, 1146 repris de la notion 103 (même Id, déplacés), complétés (EF à chaque question, « À retenir », schémas).
TYPES_ATTENDUS = ["Découverte"] * 1 + ["Entraînement"] * 5 + ["Problème"] * 2 + ["DS"] * 2
SANS_FIGURE_ENONCE = {"1144", "1148", "1152", "1160", "1153", "1146", "nouveau-1", "nouveau-2", "nouveau-3", "nouveau-4",
                      "7155", "7156", "7157", "7158"}
SANS_FIGURE_CORRIGE = set()

import json
import subprocess
import sys

res = subprocess.run([sys.executable, str(ICI / "verif_pgcd_bezout.py")], capture_output=True, text=True, encoding="utf-8")
ok(res.returncode == 0 and "TOUT EST JUSTE" in res.stdout, "verif_pgcd_bezout.py : " + res.stdout[-800:] + res.stderr[-800:])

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
ok(TITRE == "PGCD, théorèmes de Bézout et de Gauss", f"titre {TITRE}")
ok(len(COURS) >= 14000, f"cours : {len(COURS)} caractères")
ok("Programme de Terminale, option Mathématiques expertes" in COURS, "cours : programme officiel cité")
