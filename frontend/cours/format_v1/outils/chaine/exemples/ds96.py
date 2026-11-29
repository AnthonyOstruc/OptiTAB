# -*- coding: utf-8 -*-
"""Chapitre 96 : exercices à questions « **A1.** » (1288 « DS » et 5250 « Type examen ») → « Type bac » numérotés."""
import re
import sys
from pathlib import Path

p = Path(sys.argv[1]) / "exercices.txt"
t = p.read_text(encoding="utf-8")


def convertit(t, eid, titre=None, intro=None):
    blocs = t.split("\n===\n")
    k = [i for i, b in enumerate(blocs) if re.search(rf"^Id: {eid}$", b, re.M)][0]
    b = blocs[k]
    if titre:
        b = re.sub(r"^=== [^\n]*$", f"=== Type bac - {titre}", b, count=1, flags=re.M)
    else:
        b = b.replace("=== Type examen - ", "=== Type bac - ", 1)
    tete, reste = b.split("\nÉtapes:", 1)
    et, sol = reste.split("\nSolution:", 1)
    codes = re.findall(r"^\*\*([A-E][1-6])\.\*\* ", tete, re.M)
    num = {c: str(i) for i, c in enumerate(codes, 1)}
    if intro:
        lignes = tete.split("\n")
        i = lignes.index("<!-- optitab:1 -->")
        lignes[i + 1] = intro
        tete = "\n".join(lignes)
    tete = re.sub(r"^\*\*([A-E][1-6])\.\*\* ", lambda m: f"{num[m.group(1)]}. ", tete, flags=re.M)
    tete = re.sub(r"^- ([a-e]\) )", r"   - \1", tete, flags=re.M)
    tete = re.sub(r"^  - ([a-e]\) )", r"   - \1", tete, flags=re.M)
    et = re.sub(r"^## (Partie [A-E] : [^\n]*)$", r"**\1**", et, flags=re.M)
    et, n = re.subn(r"^## Question ([A-E][1-6]) :", lambda m: f"## Question {num[m.group(1)]} :", et, flags=re.M)
    assert n == len(codes), (eid, n, len(codes))
    corps = re.sub(r"\*\*Partie [A-E]\.\*\*", "", sol)
    morceaux = re.split(r"(?:^|\s)([A-E][1-6]) : ", corps)
    paires = [(morceaux[i], morceaux[i + 1].strip()) for i in range(1, len(morceaux), 2)]
    assert [c for c, _ in paires] == codes, ([c for c, _ in paires], codes)
    lignes = []
    for c, txt in paires:
        txt = txt.rstrip(" .")
        lignes.append(f"{num[c]}. {txt[0].upper() if txt[0].isalpha() and not txt.startswith('$') else txt[0]}{txt[1:]}.")
    sol = "\n<!-- optitab:1 -->\n" + "\n".join(lignes) + "\n"
    blocs[k] = tete + "\nÉtapes:" + et + "\nSolution:" + sol
    return "\n===\n".join(blocs)


t = convertit(t, "1288", "Synthèse : sommes de variables aléatoires",
              "Cet exercice de synthèse mobilise toutes les méthodes du chapitre. Les parties sont indépendantes.")
t = convertit(t, "5250")
p.write_text(t, encoding="utf-8")
print("ok")
