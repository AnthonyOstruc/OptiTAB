# -*- coding: utf-8 -*-
"""Outils communs de la reprise des chapitres (26/11).

ds_en_type_bac(texte, eid, nouveau_titre, phrase_intro=None)
    « DS » à questions A1, A2, B1… → « Type bac » à questions numérotées 1, 2, 3…
regrouper(texte, eid, titres)
    Sous-sections « Question 1a », « Question 1b »… → une section « Question 1 » (titres : {"1": "…"}).
parties_en_gras(texte, eid)
    « ## Partie A : … » dans les étapes → « **Partie A : …** ».
"""
import re


def _bloc(texte, eid):
    blocs = texte.split("\n===\n")
    k = [i for i, b in enumerate(blocs) if re.search(rf"^Id: {eid}$", b, re.M)]
    assert len(k) == 1, eid
    return blocs, k[0]


def ds_en_type_bac(texte, eid, nouveau_titre, phrase_intro=None):
    blocs, k = _bloc(texte, eid)
    b = blocs[k]
    b = re.sub(r"^=== DS - [^\n]*$", f"=== Type bac - {nouveau_titre}", b, count=1, flags=re.M)
    tete, reste = b.split("\nÉtapes:", 1)
    et, sol = reste.split("\nSolution:", 1)
    codes = re.findall(r"^- \*\*Question ([A-H][1-9]) :\*\*", tete, re.M)
    num = {c: str(i) for i, c in enumerate(codes, 1)}
    if phrase_intro:
        lignes = tete.split("\n")
        i = lignes.index("<!-- optitab:1 -->")
        lignes[i + 1] = phrase_intro
        tete = "\n".join(lignes)

    def f(m):
        t = m.group(2)
        return f"{num[m.group(1)]}. {t[0].upper()}{t[1:]}"
    tete = re.sub(r"^- \*\*Question ([A-H][1-9]) :\*\* (.+)$", f, tete, flags=re.M)
    tete = re.sub(r"^  - ([a-e]\))", r"   - \1", tete, flags=re.M)
    et = re.sub(r"^## Partie [A-H] : [^\n]*\n\n?", "", et, flags=re.M)
    et, n = re.subn(r"^## Question ([A-H][1-9]) :", lambda m: f"## Question {num[m.group(1)]} :", et, flags=re.M)
    assert n == len(codes), (n, len(codes))
    lignes_sol = re.findall(r"^- \*\*([A-H][1-9])\.\*\* (.+)$", sol, re.M)
    if not lignes_sol:
        lignes_sol = re.findall(r"^- ([A-H][1-9])\. (.+)$", sol, re.M)
    assert [c for c, _ in lignes_sol] == codes, lignes_sol
    sol = "\n<!-- optitab:1 -->\n" + "\n".join(f"{num[c]}. {t}" for c, t in lignes_sol) + "\n"
    blocs[k] = tete + "\nÉtapes:" + et + "\nSolution:" + sol
    return "\n===\n".join(blocs)


def parties_en_gras(texte, eid):
    blocs, k = _bloc(texte, eid)
    tete, reste = blocs[k].split("\nÉtapes:", 1)
    et, sol = reste.split("\nSolution:", 1)
    et = re.sub(r"^## (Partie [A-H] : [^\n]*)$", r"**\1**", et, flags=re.M)
    blocs[k] = tete + "\nÉtapes:" + et + "\nSolution:" + sol
    return "\n===\n".join(blocs)


def _decoupe(texte):
    out, lignes, i, tampon = [], texte.split("\n"), 0, []
    while i < len(lignes):
        m = re.match(r"^::: (\w+)(.*)$", lignes[i])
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
            tampon.append(lignes[i])
            i += 1
    if any(x.strip() for x in tampon):
        out.append(("texte", "\n".join(tampon).strip("\n")))
    return out


def regrouper(texte, eid, titres):
    blocs, k = _bloc(texte, eid)
    b = blocs[k]
    tete, reste = b.split("\nÉtapes:", 1)
    et, sol = reste.split("\nSolution:", 1)
    for n, titre in titres.items():
        subs = list(re.finditer(rf"^## Question {n}([a-e]) : ([^\n]*)\n(.*?)(?=^## |^::: retenir|\Z)", et, re.M | re.S))
        assert len(subs) >= 2, (eid, n, len(subs))
        methodes, milieu, resultats, efs = [], [], [], []
        for m in subs:
            lettre = m.group(1)
            for el in _decoupe(m.group(3)):
                if el[0] == "texte":
                    milieu.append(el[1])
                    continue
                _, nom, ttl, txt = el
                if nom == "methode":
                    methodes.append(f"- {lettre}) {txt.strip()}")
                elif nom in ("etape", "point"):
                    milieu.append(f"::: etape {lettre}) {ttl}\n{txt}\n:::")
                elif nom == "resultat":
                    s = txt.strip()
                    resultats.append(f"{lettre})\n{s}" if s.startswith("$$") else f"{lettre}) {s}")
                elif nom == "attention" and ttl == "Erreur fréquente":
                    efs.append(f"::: attention Erreur fréquente\n{lettre}) {txt.strip()}\n:::")
                else:
                    milieu.append(f"::: {nom}{(' ' + ttl) if ttl else ''}\n{txt}\n:::")
        assert methodes and resultats, (eid, n)
        sec = [f"## Question {n} : {titre}", "", "::: methode", "\n".join(methodes), ":::", ""]
        for x in milieu:
            sec += [x, ""]
        sec += ["::: resultat", "\n\n".join(resultats), ":::", ""]
        for x in efs:
            sec += [x, ""]
        debut, fin = subs[0].start(), subs[-1].end()
        et = et[:debut] + "\n".join(sec) + "\n" + et[fin:]
    blocs[k] = tete + "\nÉtapes:" + et + "\nSolution:" + sol
    nouveau = "\n===\n".join(blocs)
    assert nouveau.count("[IMAGE_") == texte.count("[IMAGE_")
    return nouveau
