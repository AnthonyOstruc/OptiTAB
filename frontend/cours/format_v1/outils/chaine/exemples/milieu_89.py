
# Notion 89 « Calcul intégral » — reprise du 25/11 (audit des types du bac).
# 14 exercices : 2 Découverte, 9 Entraînement, 1 Problème, 2 Type bac
# (1233 réécrit : fonction définie par une intégrale ; 1242 et 5256 passés de « Type examen » à « Type bac »).
TYPES_ATTENDUS = ["Découverte"] * 2 + ["Entraînement"] * 9 + ["Problème"] + ["Type bac"] * 2
SANS_FIGURE_ENONCE = {"1231", "1232", "1235", "1234", "1239", "1237", "1241", "1238", "1240", "1236", "5257", "1242", "5256"}
SANS_FIGURE_CORRIGE = {"1237"}  # liste de calculs par formes composées : pas de lecture graphique

import json
import subprocess
import sys

res = subprocess.run([sys.executable, str(ICI / "verif_calcul-integral.py")], capture_output=True, text=True, encoding="utf-8")
ok(res.returncode == 0 and " 0 erreur(s)" in res.stdout, "verif_calcul-integral.py : " + res.stdout[-800:] + res.stderr[-400:])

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
ok(TITRE == "Calcul intégral", f"titre {TITRE}")
for mot in ("## VIII. Fonction définie par une intégrale", "## IX. Encadrer une intégrale", "## X. Vrai ou faux"):
    ok(mot in COURS, f"cours : partie manquante {mot}")
