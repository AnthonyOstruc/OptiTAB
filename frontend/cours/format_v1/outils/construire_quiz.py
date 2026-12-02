# -*- coding: utf-8 -*-
"""Construit le quiz d'une notion pour le site (onglet « Quiz » du chapitre).

    python construire_quiz.py <dossier_notion>

Lit <dossier_notion>/quiz/quiz.py (QUIZ = {...}, voir format_v1/QUIZ.md),
contrôle tout, puis écrit :
  (format du 2026-12-02 : 3 quiz de 5 questions qui couvrent ensemble toutes les parties du cours,
   puis un 4e « exercice complet » type examen : exercice=True, contexte (énoncé commun), contexte_figure
   facultative, 6 à 10 questions enchaînées, jusqu'à 30 min)
  - frontend/src/data/quiz/<notion>.json            (contenu du quiz)
  - frontend/public/quiz/<notion>/<figure>.png       (figures, depuis quiz/figures/images/)
Les figures se compilent avant avec : python figures_livre.py <dossier_notion>/quiz

Contrôles : schéma de chaque type, figures présentes, et pour chaque question
« saisie » les exemples `acceptees` (doivent être justes) et `refusees` (doivent
être fausses) passés au vrai correcteur du site (src/utils/quizMath.js, via node).
Rien n'est écrit si un contrôle échoue. N'écrit jamais en base.
"""
import importlib.util
import json
import shutil
import struct
import subprocess
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[4]          # OptiTABV2/
FRONT = RACINE / "frontend"
DATA = FRONT / "src" / "data" / "quiz"
PUBLIC = FRONT / "public" / "quiz"
QUIZMATH = FRONT / "src" / "utils" / "quizMath.js"

TYPES = {"qcm", "multi", "vf", "saisie", "associer", "ordre"}
NIVEAUX = {"Découverte", "Entraînement", "Approfondissement"}
RANG = {"Découverte": 0, "Entraînement": 1, "Approfondissement": 2}
NB_QUIZ = 3            # quiz de cours
NB_QUESTIONS = 5
EXERCICE_QUESTIONS = (6, 10)
EXERCICE_DUREE_MAX = 30


def taille_png(chemin):
    with open(chemin, "rb") as f:
        tete = f.read(24)
    return struct.unpack(">II", tete[16:24])


def charger(dossier):
    src = dossier / "quiz" / "quiz.py"
    spec = importlib.util.spec_from_file_location("quiz_notion", src)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.QUIZ


def controler(quiz, images):
    err = []
    figures = set()

    def fig(nom, ou):
        if nom is None:
            return
        if not (images / f"{nom}.png").exists():
            err.append(f"{ou} : figure « {nom} » introuvable dans quiz/figures/images/")
        figures.add(nom)

    for cle in ("notion", "titre", "parties", "quiz"):
        if cle not in quiz:
            err.append(f"clé « {cle} » manquante")
    if "questions" in quiz:
        err.append("ancien format (une seule liste de questions) : écrire QUIZ['quiz'] = 3 quiz de 5 questions")
    blocs = quiz.get("quiz") or []
    if len(blocs) != NB_QUIZ + 1:
        err.append(f"{len(blocs)} quiz au lieu de {NB_QUIZ} quiz de cours + 1 exercice complet")
    couvertes = set()
    toutes = []
    for b, bloc in enumerate(blocs, 1):
        exo = b == NB_QUIZ + 1
        for cle in ("titre", "intro", "parties", "questions") + (("contexte",) if exo else ()):
            if not bloc.get(cle):
                err.append(f"quiz {b} : « {cle} » manquant")
        qs = bloc.get("questions") or []
        if exo:
            if bloc.get("exercice") is not True:
                err.append(f"quiz {b} : « exercice »: True attendu (exercice complet)")
            if not (EXERCICE_QUESTIONS[0] <= len(qs) <= EXERCICE_QUESTIONS[1]):
                err.append(f"quiz {b} (exercice) : {len(qs)} questions (attendu {EXERCICE_QUESTIONS[0]} à {EXERCICE_QUESTIONS[1]})")
            if not (0 < int(bloc.get("duree") or 0) <= EXERCICE_DUREE_MAX):
                err.append(f"quiz {b} (exercice) : durée entre 1 et {EXERCICE_DUREE_MAX} min")
            fig(bloc.get("contexte_figure"), f"quiz {b} (contexte)")
        else:
            if bloc.get("exercice"):
                err.append(f"quiz {b} : seul le dernier quiz est l'exercice complet")
            if len(qs) != NB_QUESTIONS:
                err.append(f"quiz {b} : {len(qs)} questions au lieu de {NB_QUESTIONS}")
        for p in bloc.get("parties") or []:
            if p not in (quiz.get("parties") or []):
                err.append(f"quiz {b} : partie « {p} » absente des parties du chapitre")
            if not any(q.get("partie") == p for q in qs):
                err.append(f"quiz {b} : partie « {p} » sans question")
            if not exo:
                couvertes.add(p)
        rangs = [RANG.get(q.get("niveau"), -1) for q in qs]
        if rangs != sorted(rangs):
            err.append(f"quiz {b} : niveaux à mettre dans l'ordre Découverte → Entraînement → Approfondissement")
        for q in qs:
            toutes.append((b, bloc, q))
    for p in quiz.get("parties") or []:
        if p not in couvertes:
            err.append(f"partie du cours « {p} » : couverte par aucun des 3 quiz de cours")
    if {q.get("type") for _, _, q in toutes} != TYPES:
        err.append(f"types présents dans le chapitre : {sorted({q.get('type') for _, _, q in toutes})} (les 6 sont attendus)")
    ids = set()
    for i, (b, bloc, q) in enumerate(toutes, 1):
        ou = f"quiz {b}, question {q.get('id', '?')}"
        if q.get("id") in ids or not q.get("id"):
            err.append(f"{ou} : id manquant ou en double")
        ids.add(q.get("id"))
        t = q.get("type")
        if t not in TYPES:
            err.append(f"{ou} : type « {t} » inconnu")
            continue
        if q.get("partie") not in (bloc.get("parties") or []):
            err.append(f"{ou} : « partie » doit être l'une des « parties » de ce quiz ({q.get('partie')!r})")
        if q.get("niveau") not in NIVEAUX:
            err.append(f"{ou} : niveau « {q.get('niveau')} » (attendu : {', '.join(sorted(NIVEAUX))})")
        for cle in ("enonce", "explication"):
            if not str(q.get(cle, "")).strip():
                err.append(f"{ou} : « {cle} » vide")
        fig(q.get("figure"), ou)
        fig(q.get("figure_corrige"), ou)
        if t in ("qcm", "multi"):
            n = len(q.get("choix") or q.get("choix_figures") or [])
            if n < 2:
                err.append(f"{ou} : au moins 2 choix")
            for nom in q.get("choix_figures") or []:
                fig(nom, ou)
            if t == "qcm" and not (isinstance(q.get("bonne"), int) and 0 <= q["bonne"] < n):
                err.append(f"{ou} : « bonne » doit être l'indice d'un choix")
            if t == "multi":
                b = q.get("bonnes") or []
                if not b or any(not (0 <= k < n) for k in b):
                    err.append(f"{ou} : « bonnes » = indices des bons choix")
        if t == "vf" and not isinstance(q.get("reponse"), bool):
            err.append(f"{ou} : « reponse » = True ou False")
        if t == "saisie":
            if q.get("nature") not in ("nombre", "expression"):
                err.append(f"{ou} : « nature » = nombre ou expression")
            if not q.get("reponses"):
                err.append(f"{ou} : « reponses » vide")
            if not q.get("acceptees") or not q.get("refusees"):
                err.append(f"{ou} : donner des exemples « acceptees » et « refusees »")
        if t == "associer":
            g, d = q.get("gauche") or [], q.get("droite") or q.get("droite_figures") or []
            if len(g) < 2 or len(g) != len(d):
                err.append(f"{ou} : « gauche » et « droite » de même longueur (≥ 2), gauche[i] ↔ droite[i]")
            for nom in q.get("droite_figures") or []:
                fig(nom, ou)
        if t == "ordre" and len(q.get("etapes") or []) < 3:
            err.append(f"{ou} : au moins 3 étapes")
    return err, figures


def controler_saisies(quiz):
    """Passe les exemples au correcteur du site (node + quizMath.js)."""
    cas = []
    for q in [q for bloc in quiz["quiz"] for q in bloc["questions"]]:
        if q.get("type") != "saisie":
            continue
        regle = {k: q.get(k) for k in ("reponses", "nature", "variable", "tolerance", "intervalle") if q.get(k) is not None}
        for s in q.get("acceptees", []):
            cas.append({"id": q["id"], "saisie": s, "regle": regle, "attendu": True})
        for s in q.get("refusees", []):
            cas.append({"id": q["id"], "saisie": s, "regle": regle, "attendu": False})
    if not cas:
        return []
    script = (
        f"import {{ comparer }} from '{QUIZMATH.as_uri()}';"
        "const cas = JSON.parse(process.argv[1]); const bad = [];"
        "for (const c of cas) { const r = comparer(c.saisie, c.regle); if (r.ok !== c.attendu) bad.push(c.id + ' : « ' + c.saisie + ' » ' + (c.attendu ? 'refusée à tort' : 'acceptée à tort') + (r.erreur ? ' (' + r.erreur + ')' : '')); }"
        "console.log(JSON.stringify(bad));"
    )
    out = subprocess.run(["node", "--input-type=module", "-e", script, json.dumps(cas, ensure_ascii=False)],
                         capture_output=True, text=True, encoding="utf-8")
    if out.returncode != 0:
        return [f"node : {out.stderr.strip()[:300]}"]
    return json.loads(out.stdout.strip() or "[]")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    dossier = Path(sys.argv[1]).resolve()
    quiz = charger(dossier)
    images = dossier / "quiz" / "figures" / "images"
    err, figures = controler(quiz, images)
    if not err:
        err += controler_saisies(quiz)
    if err:
        print("✗ quiz refusé :")
        for e in err:
            print("  -", e)
        sys.exit(1)

    notion = quiz["notion"]
    cible = PUBLIC / str(notion)
    cible.mkdir(parents=True, exist_ok=True)
    tailles = {}
    for nom in sorted(figures):
        shutil.copyfile(images / f"{nom}.png", cible / f"{nom}.png")
        w, h = taille_png(images / f"{nom}.png")
        tailles[nom] = {"src": f"/quiz/{notion}/{nom}.png", "w": round(w / 2), "h": round(h / 2)}
    # figures retirées du quiz : supprimées du dossier public
    for vieux in cible.glob("*.png"):
        if vieux.stem not in figures:
            vieux.unlink()

    def resoudre(nom):
        return tailles.get(nom) if nom else None

    def nettoyer(q):
        q = {k: v for k, v in q.items() if k not in ("acceptees", "refusees")}
        for cle in ("figure", "figure_corrige"):
            if q.get(cle):
                q[cle] = resoudre(q[cle])
        for cle in ("choix_figures", "droite_figures"):
            if q.get(cle):
                q[cle] = [resoudre(n) for n in q[cle]]
        return q

    sortie = {k: v for k, v in quiz.items() if k != "quiz"}
    sortie["quiz"] = []
    for b, bloc in enumerate(quiz["quiz"], 1):
        sb = {**{k: v for k, v in bloc.items() if k != "questions"}, "numero": b,
              "questions": [nettoyer(q) for q in bloc["questions"]]}
        if sb.get("contexte_figure"):
            sb["contexte_figure"] = resoudre(sb["contexte_figure"])
        sortie["quiz"].append(sb)
    DATA.mkdir(parents=True, exist_ok=True)
    (DATA / f"{notion}.json").write_text(json.dumps(sortie, ensure_ascii=False, indent=1), encoding="utf-8")
    toutes = [q for bloc in quiz["quiz"] for q in bloc["questions"]]
    types = sorted({q["type"] for q in toutes})
    print(f"✓ quiz {notion} : {len(quiz['quiz']) - 1} quiz + 1 épreuve de synthèse, {len(toutes)} questions ({', '.join(types)}), "
          f"{len(figures)} figures → src/data/quiz/{notion}.json")


if __name__ == "__main__":
    main()
