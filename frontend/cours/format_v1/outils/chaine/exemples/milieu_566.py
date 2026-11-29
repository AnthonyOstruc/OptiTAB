# Notion 566 « Nombres premiers et petit théorème de Fermat » (option maths expertes) — créée le 26/11.
# 10 exercices : 2 Découverte, 4 Entraînement, 2 Problème, 2 DS (maths expertes : contrôle continu, onglet « DS »).
# 1149, 1154, 1155 repris de la notion 103 (même Id, déplacés), complétés (EF à chaque question, « À retenir »,
# question 7 de 1154 sur le déchiffrement, 1155 renuméroté en DS de synthèse).
TYPES_ATTENDUS = ["Découverte"] * 2 + ["Entraînement"] * 4 + ["Problème"] * 2 + ["DS"] * 2
SANS_FIGURE_ENONCE = {"1149", "1154", "1155", "nouveau-1", "nouveau-2", "nouveau-3", "nouveau-4", "nouveau-5", "nouveau-6", "nouveau-7",
                      "7159", "7160", "7161", "7162", "7163", "7164", "7165"}
SANS_FIGURE_CORRIGE = set()

import json
import subprocess
import sys

res = subprocess.run([sys.executable, str(ICI / "verif_premiers_fermat.py")], capture_output=True, text=True, encoding="utf-8")
ok(res.returncode == 0 and "TOUT EST JUSTE" in res.stdout, "verif_premiers_fermat.py : " + res.stdout[-800:] + res.stderr[-800:])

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
ok(TITRE == "Nombres premiers et petit théorème de Fermat", f"titre {TITRE}")
ok(len(COURS) >= 14000, f"cours : {len(COURS)} caractères")
ok("Programme de Terminale, option Mathématiques expertes" in COURS, "cours : programme officiel cité")
