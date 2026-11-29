# -*- coding: utf-8 -*-
"""Exercice 1110 : regroupe les sous-sections « Question 1a », « Question 1b »… en une section
« Question 1 » par question de l'énoncé (méthode commune, étapes a), b), c), un seul résultat,
erreurs fréquentes après le résultat). python regrouper_1110.py <dossier> [--appliquer]"""
import re
import sys
from pathlib import Path

D = Path(sys.argv[1])
p = D / "exercices.txt"
t = p.read_text(encoding="utf-8")
blocs = t.split("\n===\n")
k = [i for i, b in enumerate(blocs) if re.search(r"^Id: 1110$", b, re.M)][0]
b = blocs[k]
tete, reste = b.split("\nÉtapes:", 1)
et, sol = reste.split("\nSolution:", 1)

titres = dict(re.findall(r"^(\d)\. (.+?)\.?$", tete.split("Énoncé:")[1], re.M))
assert sorted(titres) == [str(i) for i in range(1, 8)], titres

m0 = re.search(r"^## Question 1a :", et, re.M)
debut, corps = et[:m0.start()], et[m0.start():]
ret = corps.index("::: retenir")
corps, fin = corps[:ret], corps[ret:]
subs = []
for m in re.finditer(r"^## Question (\d)([a-c]) : ([^\n]*)\n(.*?)(?=^## Question |\Z)", corps, re.M | re.S):
    subs.append((m.group(1), m.group(2), m.group(3), m.group(4)))
assert len(subs) == 16, len(subs)


def decoupe(texte):
    """Liste d'éléments : ('bloc', nom, titre, contenu) ou ('texte', contenu)."""
    out, lignes, i = [], texte.split("\n"), 0
    tampon = []
    while i < len(lignes):
        l = lignes[i]
        m = re.match(r"^::: (\w+)(.*)$", l)
        if m:
            if any(x.strip() for x in tampon):
                out.append(("texte", "\n".join(tampon).strip("\n")))
            tampon = []
            j = i + 1
            while lignes[j] != ":::":
                j += 1
            out.append(("bloc", m.group(1), m.group(2).strip(), "\n".join(lignes[i + 1:j])))
            i = j + 1
        else:
            tampon.append(l)
            i += 1
    if any(x.strip() for x in tampon):
        out.append(("texte", "\n".join(tampon).strip("\n")))
    return out


nouveau = []
for n in "1234567":
    groupe = [s for s in subs if s[0] == n]
    methodes, milieu, resultats, efs = [], [], [], []
    for _, lettre, titre, contenu in groupe:
        for el in decoupe(contenu):
            if el[0] == "texte":
                milieu.append(el[1])
                continue
            _, nom, ttl, txt = el
            if nom == "methode":
                methodes.append(f"- {lettre}) {txt.strip()}")
            elif nom == "etape":
                milieu.append(f"::: etape {lettre}) {ttl}\n{txt}\n:::")
            elif nom == "resultat":
                resultats.append(f"{lettre}) " + txt.strip() if not txt.strip().startswith("$$") else f"{lettre})\n{txt.strip()}")
            elif nom == "attention" and ttl == "Erreur fréquente":
                efs.append(f"::: attention Erreur fréquente\n{lettre}) {txt.strip()}\n:::")
            else:
                milieu.append(f"::: {nom}{(' ' + ttl) if ttl else ''}\n{txt}\n:::")
    assert methodes and resultats and efs, n
    sec = [f"## Question {n} : {titres[n]}", "", "::: methode", "\n".join(methodes), ":::", ""]
    for x in milieu:
        sec += [x, ""]
    sec += ["::: resultat", "\n\n".join(resultats), ":::", ""]
    for x in efs:
        sec += [x, ""]
    nouveau.append("\n".join(sec))

et2 = debut + "\n".join(nouveau) + "\n" + fin
b2 = tete + "\nÉtapes:" + et2 + "\nSolution:" + sol
assert b2.count("[IMAGE_") == b.count("[IMAGE_")
assert b2.count("::: attention Erreur fréquente") == b.count("::: attention Erreur fréquente")
blocs[k] = b2
print("sections :", len(re.findall(r"^## Question \d : ", et2, re.M)))
if "--appliquer" in sys.argv:
    p.write_text("\n===\n".join(blocs), encoding="utf-8")
    print("écrit")
else:
    print(nouveau[0][:1500])
