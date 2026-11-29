# Notion 571 « Automatismes : évolutions, calcul, graphiques et probabilités » (Première) — chapitre créé le 27/11
# (programme 2026, partie « Automatismes » ; épreuve anticipée de juin 2027) : 2 Découverte, 5 Entraînement, 2 Problème, 1 DS.
TYPES_ATTENDUS = ["Découverte"] * 2 + ["Entraînement"] * 5 + ["Problème"] * 2 + ["DS"] * 1
# énoncés : figures pour la lecture graphique, les droites, le diagramme, l’arbre, le triangle et les formules (ce sont
# les données) ; questions flash d’évolutions et de calcul, enquête en tableau croisé : données numériques, sans figure ;
# chaque corrigé a sa figure.
SANS_FIGURE_ENONCE = {"7247", "7248", "7255"}
SANS_FIGURE_CORRIGE = set()

import json
import subprocess
import sys

for script, marque in (("verif_ajouts_20261127.py", "TOUT EST JUSTE"),):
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
        ok(len(v["alt"]) >= 40, f"{cle} : texte alternatif trop court ({v['fichier']})")
for genre, txt in (("cours", COURS), ("fiches", FICHE)):
    nums = sorted({int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", txt)})
    ok(sorted(int(p) for v in corr[genre].values() for p in v) == nums, f"{genre} : images {nums}")
    for v in corr[genre].values():
        for w in v.values():
            ok((ICI / "figures" / "images" / w["fichier"]).exists(), f"{genre} : image absente {w['fichier']}")
ok(TITRE == "Automatismes : évolutions, calcul, graphiques et probabilités", f"titre {TITRE}")
ok(len(COURS) >= 14000, f"cours : {len(COURS)} caractères")
ok("QCM" not in EXOS, "questions à réponses courtes : pas de QCM (épreuve 2027)")
