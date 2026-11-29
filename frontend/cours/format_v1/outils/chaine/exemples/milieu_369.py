# Notion 369 « Sujets type bac » — sujets complets au format de la session 2027 (4 exercices, 18 points + 2 de langue).
# Sujet 01 : verif_bac.py ; sujets 02 à 06 : verif_sujets.py (chaque valeur recalculée, barème additionné, Python exécuté).
NB_SUJETS = 4
TYPES_ATTENDUS = ["Type bac"] * NB_SUJETS
SANS_FIGURE_ENONCE = set()
SANS_FIGURE_CORRIGE = set()

import json
import subprocess
import sys

for script, fin in (("verif_bac.py", "0 erreur(s)"), ("verif_sujets.py", "0 erreur(s)")):
    res = subprocess.run([sys.executable, str(ICI / script)], capture_output=True, text=True, encoding="utf-8")
    ok(res.returncode == 0 and fin in res.stdout, f"{script} : " + res.stdout[-600:] + res.stderr[-800:])

titres = re.findall(r"^=== Type bac - Sujet (\d\d) : ", EXOS, re.M)
ok(titres == [f"{k:02d}" for k in range(1, NB_SUJETS + 1)], f"sujets numérotés dans l'ordre : {titres}")
corr = json.loads((ICI / "figures" / "correspondance.json").read_text(encoding="utf-8"))
for b_ in EXOS.split("\n===\n"):
    if "Id: " not in b_:
        continue
    cle = re.search(r"^Id: (\S+)$", b_, re.M).group(1)
    nums = sorted({int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", b_)})
    ok(sorted(int(p) for p in corr["exercices"].get(cle, {})) == nums, f"{cle} : images du texte {nums} ≠ correspondance")
    for p, v in corr["exercices"].get(cle, {}).items():
        ok((ICI / "figures" / "images" / v["fichier"]).exists(), f"{cle} : image absente {v['fichier']}")
        ok(len(v["alt"]) >= 40, f"{cle} : texte alternatif trop court ({v['fichier']})")
    en = b_.split("Énoncé:")[1].split("Étapes:")[0]
    et = b_.split("Étapes:")[1].split("Solution:")[0]
    ok("::: remarque Consignes de l’épreuve" in en and "session 2027" in en, f"{cle} : consignes et barème 2027")
    ok(et.count("::: point Barème") == len(re.findall(r"^## Question \d+ : ", et, re.M)), f"{cle} : un barème par question")
    ok(et.count("::: retenir") == 4, f"{cle} : un « À retenir » par exercice")
for genre, txt in (("cours", COURS), ("fiches", FICHE)):
    nums = sorted({int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", txt)})
    ok(sorted(int(p) for v in corr[genre].values() for p in v) == nums, f"{genre} : images {nums}")
ok("Type examen" not in EXOS and "=== DS" not in EXOS, "étiquettes")
