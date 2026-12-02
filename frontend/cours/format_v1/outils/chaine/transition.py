# -*- coding: utf-8 -*-
"""Transition texte → images (consigne du 29/11, 3e → CE2) : outil reproductible.

    python transition.py vue <dossier> [Id ...]        vue compacte des exercices (questions, méthode / erreur / images)
    python transition.py appliquer <dossier>          applique <dossier>/transition_<id>.py

Le fichier transition_<id>.py du chapitre décrit TOUT le changement, appliqué à partir de la sauvegarde
sauvegardes/avant_transition_<date>/ (exercices.txt et correspondance.json d'origine), donc relançable à volonté :

    SAUVEGARDE = "avant_transition_20261130"
    RETIRES = {2690: "même démarche que 2695 : …"}            # bloc ôté + Id dans exercices_retires.txt
    REMPLACE = [(2684, "ancien texte", "nouveau texte"), …]   # remplacement exact (1 occurrence) dans le bloc
    Q = {(2684, 1): dict(m="méthode", a="erreur fréquente", img="tr2684_q1"), …}
        m   : encadré ::: methode ajouté juste sous le titre de la question (si la question n'en a pas)
        a   : encadré ::: attention Erreur fréquente ajouté après le ::: resultat (si la question n'en a pas)
        img : figure ajoutée juste avant le ::: resultat de la question
    ENONCE = {2686: "en2686"}                                 # figure ajoutée dans l'énoncé, avant la question 1
    ETAPES = {2709: "## Question 1 : …"}                      # corrigé (Étapes) RÉÉCRIT en entier (30/11, 5e → CE2) :
        # les [IMAGE_N] y gardent l'ancienne numérotation de l'exercice, les nouvelles figures s'écrivent [IMAGE:nom].
    ALT = {"tr2684_q1": "texte alternatif (≥ 15 caractères)", …}

Les [IMAGE_N] de chaque exercice sont renumérotés dans l'ordre d'apparition (énoncé, étapes, solution) et
correspondance.json est réécrit en conséquence. Le cours et la fiche : `python transition.py images <dossier>`
renumérote les [IMAGE_N] et les jetons [IMAGE:nom] écrits à la main dans cours_*.txt et fiche_*.txt (ALT requis).
"""
import importlib.util
import json
import re
import sys
from pathlib import Path


def ecrire(chemin, texte):
    """Écrit en gardant les fins de ligne du fichier existant (les chapitres sont en CRLF)."""
    crlf = chemin.exists() and b"\r\n" in chemin.read_bytes()[:4000]
    chemin.write_text(texte, encoding="utf-8", newline="\r\n" if crlf else "\n")


def blocs_de(texte):
    return texte.split("\n===\n")


def id_de(bloc):
    m = re.search(r"^Id: (\S+)$", bloc, re.M)
    return int(m.group(1)) if m and m.group(1).isdigit() else (m.group(1) if m else None)


def parties(bloc):
    tete, reste = bloc.split("\nÉtapes:", 1)
    et, sol = reste.split("\nSolution:", 1)
    return tete, et, sol


def sections(etapes):
    """[(k, debut, fin)] des sections « ## Question … » des étapes ; k = rang de la section (1, 2, 3…),
    égal au numéro de la question sauf dans un exercice en parties (Partie B : Question 1 → k = 5…)."""
    pos = [m.start() for m in re.finditer(r"^## Question \d+\b", etapes, re.M)]
    return [(i + 1, d, pos[i + 1] if i + 1 < len(pos) else len(etapes)) for i, d in enumerate(pos)]


def vue(dossier, ids):
    import textwrap
    t = (dossier / "exercices.txt").read_text(encoding="utf-8")
    for b in blocs_de(t):
        if "Énoncé:" not in b:
            continue
        eid = id_de(b)
        if ids and eid not in ids:
            continue
        titre = re.search(r"^=== (.+)$", b, re.M).group(1)
        tete, et, sol = parties(b)
        en = tete.split("Énoncé:", 1)[1].replace("<!-- optitab:1 -->", "").strip()
        print(f"\n##### {eid} — {titre}")
        print(textwrap.shorten(re.sub(r"\s+", " ", en), 1400, placeholder=" …"))
        for n, d, f in sections(et):
            s = et[d:f]
            nom = s.splitlines()[0][3:]
            res = re.search(r"::: resultat\n(.*?)\n:::", s, re.S)
            res = re.sub(r"\s+", " ", res.group(1)) if res else "—"
            img = len(re.findall(r"\[IMAGE_\d+\]", s))
            flags = ("M" if "::: methode" in s else "·") + ("A" if "::: attention" in s else "·") + (str(img) if img else "·")
            print(f"  Q{n} [{flags}] {nom} ⇒ {textwrap.shorten(res, 160, placeholder=' …')}")


def charger(chemin):
    spec = importlib.util.spec_from_file_location("transition_chapitre", chemin)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def renumeroter(texte, ancienne, alts, ou):
    """[IMAGE_N] (ancienne numérotation, ancienne[N] = {fichier, alt}) et [IMAGE:nom] → [IMAGE_k] dans l'ordre."""
    nouvelle, vus = {}, {}

    def f(m):
        cle = m.group(0)
        if cle not in vus:
            k = len(vus) + 1
            vus[cle] = k
            if m.group(1):
                ent = ancienne.get(m.group(1))
                assert ent, f"{ou} : [IMAGE_{m.group(1)}] absent de correspondance.json"
                nouvelle[str(k)] = ent
            else:
                nom = m.group(2)
                alt = alts.get(nom)
                assert alt and len(alt) >= 15, f"{ou} : texte alternatif manquant ou trop court pour {nom}"
                nouvelle[str(k)] = {"fichier": nom + ".png", "alt": alt}
        return f"[IMAGE_{vus[cle]}]"
    texte = re.sub(r"\[IMAGE_(\d+)\]|\[IMAGE:([\w-]+)\]", f, texte)
    return texte, nouvelle


def appliquer(dossier):
    num = re.match(r"(\d+)_", dossier.name).group(1)
    T = charger(dossier / f"transition_{num}.py")
    sauve = dossier / "sauvegardes" / T.SAUVEGARDE
    texte = (sauve / "exercices.txt").read_text(encoding="utf-8")
    corr = json.loads((sauve / "correspondance.json").read_text(encoding="utf-8"))
    actuel = json.loads((dossier / "figures" / "correspondance.json").read_text(encoding="utf-8"))
    RETIRES = getattr(T, "RETIRES", {})
    REMPLACE = getattr(T, "REMPLACE", [])
    Q = getattr(T, "Q", {})
    ENONCE = getattr(T, "ENONCE", {})
    ETAPES = getattr(T, "ETAPES", {})
    ALT = getattr(T, "ALT", {})
    utilises = set()
    sortie = []
    nouv_ex = {}
    manques = []
    for b in blocs_de(texte):
        eid = id_de(b) if "Énoncé:" in b else None
        if eid is None:
            sortie.append(b)
            continue
        if eid in RETIRES:
            continue
        for e, a, n in REMPLACE:
            if e == eid:
                # Les chapitres mettent une espace insécable avant les unités (« $55$ mm », « 6 500 € ») :
                # la recherche ignore la différence, et le texte nouveau reçoit les mêmes espaces insécables.
                NB = chr(160)
                bn, an = b.replace(NB, " "), a.replace(NB, " ")
                assert bn.count(an) == 1, f"{eid} : remplacement introuvable ou ambigu : {a[:70]!r}"
                k = bn.index(an)
                n = re.sub(r"(\$|\d) (mm|€|h|min|ans|cm|°C)\b", lambda m: m.group(1) + NB + m.group(2), n)
                b = b[:k] + n + b[k + len(an):]
                utilises.add((e, a))
        tete, et, sol = parties(b)
        if eid in ETAPES:
            # espaces insécables avant les unités, comme dans le reste du chapitre (« $54{,}50$ € », « $0{,}1$ L »)
            neuf = re.sub(r"(\$|\d) (mm|cm|dm|km|m|mL|cL|L|kg|g|h|min|€|ans|°C)(?!\w)",
                          lambda m: m.group(1) + chr(160) + m.group(2), ETAPES[eid].strip("\n"))
            et = "\n<!-- optitab:1 -->\n" + neuf + "\n"
        if eid in ENONCE:
            noms = ENONCE[eid] if isinstance(ENONCE[eid], (list, tuple)) else [ENONCE[eid]]
            m = re.search(r"^1\. ", tete, re.M)
            assert m, f"{eid} : pas de question 1 dans l'énoncé"
            tete = tete[:m.start()] + "".join(f"[IMAGE:{x}]\n\n" for x in noms) + tete[m.start():]
        # questions, de la dernière à la première (les positions restent justes)
        for n, d, f in reversed(sections(et)):
            s = et[d:f]
            q = Q.get((eid, n), {})
            if q.get("img"):
                noms = q["img"] if isinstance(q["img"], (list, tuple)) else [q["img"]]
                i = s.find("::: resultat")
                assert i >= 0, f"{eid} Q{n} : pas de ::: resultat"
                s = s[:i] + "".join(f"[IMAGE:{x}]\n\n" for x in noms) + s[i:]
            if q.get("a"):
                assert "::: attention" not in s, f"{eid} Q{n} : erreur fréquente déjà présente"
                m = re.search(r"::: resultat\n.*?\n:::\n", s, re.S)
                assert m, f"{eid} Q{n} : ::: resultat mal fermé"
                s = s[:m.end()] + "\n::: attention Erreur fréquente\n" + q["a"].strip() + "\n:::\n" + s[m.end():]
            if q.get("m"):
                assert "::: methode" not in s, f"{eid} Q{n} : méthode déjà présente"
                l1 = s.index("\n") + 1
                while s[l1:l1 + 1] == "\n":
                    l1 += 1
                s = s[:l1 - 1] + "\n::: methode\n" + q["m"].strip() + "\n:::\n\n" + s[l1:]
            if "::: methode" not in s or "::: attention" not in s:
                manques.append(f"{eid} Q{n}" + (" méthode" if "::: methode" not in s else "")
                               + (" erreur" if "::: attention" not in s else ""))
            et = et[:d] + s + et[f:]
        b = tete + "\nÉtapes:" + et + "\nSolution:" + sol
        b, nouv_ex[str(eid)] = renumeroter(b, corr["exercices"].get(str(eid), {}), ALT, str(eid))
        sortie.append(b)
    pas_vus = [(e, a[:60]) for e, a, _ in REMPLACE if (e, a) not in utilises]
    assert not pas_vus, f"remplacements non appliqués : {pas_vus}"
    connus = {id_de(b) for b in blocs_de(texte)}
    for (e, n) in Q:
        assert e in connus and e not in RETIRES, f"Q vise un exercice absent ou retiré : {e}"
    ecrire(dossier / "exercices.txt", "\n===\n".join(sortie))
    actuel["exercices"] = nouv_ex
    ecrire(dossier / "figures" / "correspondance.json", json.dumps(actuel, ensure_ascii=False, indent=1))
    if RETIRES:
        lignes = [f"# Notion {dossier.name} : exercices retirés car en double avec un autre exercice du chapitre "
                  f"(consigne du 2026-11-29)"]
        for b in blocs_de(texte):
            e = id_de(b) if "Énoncé:" in b else None
            if e in RETIRES:
                titre = re.search(r"^=== (.+)$", b, re.M).group(1)
                lignes.append(f"{e}  # {titre} — {RETIRES[e]}")
        ecrire(dossier / "exercices_retires.txt", "\n".join(lignes) + "\n")
    print(f"{len(sortie) - 1} exercices écrits, {len(RETIRES)} retirés, {len(Q)} questions modifiées")
    if manques:
        print(f"✗ {len(manques)} question(s) sans méthode ou sans erreur fréquente :")
        for x in manques:
            print("   ", x)
    noms = set(re.findall(r'"fichier": "([^"]+)"', json.dumps(actuel, ensure_ascii=False)))
    absents = sorted(x for x in noms if not (dossier / "figures" / "images" / x).exists())
    if absents:
        print(f"⚠ {len(absents)} image(s) pas encore compilée(s) : {', '.join(absents[:30])}")


def images(dossier):
    """Cours et fiche : renumérote [IMAGE_N] + [IMAGE:nom] et met à jour correspondance.json (ALT du fichier transition)."""
    num = re.match(r"(\d+)_", dossier.name).group(1)
    T = charger(dossier / f"transition_{num}.py")
    ALT = getattr(T, "ALT", {})
    cj = dossier / "figures" / "correspondance.json"
    corr = json.loads(cj.read_text(encoding="utf-8"))
    for cle, motif in (("cours", "cours_*.txt"), ("fiches", "fiche_*.txt")):
        f = next(dossier.glob(motif))
        ident = re.search(r"_(\d+)\.txt$", f.name).group(1)
        t, nouv = renumeroter(f.read_text(encoding="utf-8"), corr[cle].get(ident, {}), ALT, f.name)
        ecrire(f, t)
        corr[cle][ident] = nouv
        print(f"{f.name} : {len(nouv)} images")
    ecrire(cj, json.dumps(corr, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    cmd, d = sys.argv[1], Path(sys.argv[2])
    if cmd == "vue":
        vue(d, {int(x) for x in sys.argv[3:]})
    elif cmd == "appliquer":
        appliquer(d)
    elif cmd == "images":
        images(d)
