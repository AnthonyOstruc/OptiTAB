# -*- coding: utf-8 -*-
"""Outils communs aux vérifications sympy des quiz de chapitre (verif_quiz.py de chaque notion).

    from quiz_verif_commun import Verif
    V = Verif(__file__)                    # charge quiz.py et figures/figures.py du dossier quiz
    V.ok(condition, "message")
    V.saisies(q, valeur_attendue, tol=None)   # exemples « acceptees » justes, « refusees » fausses
    V.cle(q, [vrai/faux pour chaque choix])   # clé d'un qcm / multi / vf
    V.fin()

La lecture des saisies (lire) est indépendante du correcteur du site (src/utils/quizMath.js) :
construire_quiz.py passe en plus chaque exemple au vrai correcteur.
"""
import importlib.util
import re
from pathlib import Path

import sympy as sp
from sympy.parsing.sympy_parser import (convert_xor, implicit_multiplication_application,
                                        parse_expr, standard_transformations)

x, n, t, k = sp.symbols("x n t k", real=True)
E = sp.E
TRANS = standard_transformations + (implicit_multiplication_application, convert_xor)


def charger(chemin, nom):
    spec = importlib.util.spec_from_file_location(nom, chemin)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def lire(saisie, variables=None):
    """Lecture sympy d'une saisie d'élève : virgule décimale, ×, −, e, exp, ln, sqrt, √, π, implicite."""
    s = saisie.replace("×", "*").replace("−", "-").replace("÷", "/").replace(" ", "")
    s = s.replace("π", "pi").replace("√", "sqrt").replace("²", "^2")
    s = re.sub(r"(\d),(\d)", r"\1.\2", s)
    s = re.sub(r"(ln|sqrt|exp|cos|sin|tan)(\d+(?:\.\d+)?)", r"\1(\2)", s)   # ln 7, sqrt5 : comme quizMath.js
    s = re.sub(r"e\^(-?\d+(?:\.\d+)?)([a-z(])", r"(e^\1)*\2", s)   # e^2x se lit e²·x
    s = re.sub(r"e\^(-?)([a-z])", r"e^(\1\2)", s)
    for nom in ("exp", "sqrt", "ln", "cos", "sin", "tan", "abs", "pi"):
        s = s.replace(nom, nom.upper())
    s = re.sub(r"(?<![A-Z])e", "E", s)
    for nom in ("exp", "sqrt", "ln", "cos", "sin", "tan", "abs", "pi"):
        s = s.replace(nom.upper(), nom)
    loc = {"x": x, "n": n, "t": t, "k": k, "E": E, "exp": sp.exp, "ln": sp.log, "sqrt": sp.sqrt,
           "cos": sp.cos, "sin": sp.sin, "tan": sp.tan, "abs": sp.Abs, "pi": sp.pi}
    if variables:
        loc.update(variables)
    return parse_expr(s, local_dict=loc, transformations=TRANS)


# Marques du vert « réponse » : couleur directe, ou styles verts de l'outil 3D espace.py (eDroiteV, ePlanV…)
VERTS = ("otGreenDark", "eDroiteV", "eRep", "ePlanV", "eLblV", "eAngleV", "eVecV", "ptV",
         "caseV", "valV", "idxV", "legendeV", "nombreV",   # styles verts des figures d'algorithmique (listes)
         "flecheV", "ouinonV",                             # organigrammes (conditions)
         "arcV")                                           # graphes (chemins, chaînes de Markov)


def vert(fig):
    return any(m in fig for m in VERTS)


class Verif:
    def __init__(self, fichier, quiz="quiz.py"):
        ici = Path(fichier).resolve().parent
        self.ici = ici
        self.QUIZ = charger(ici / quiz, "quiz_" + ici.parent.name[:3]).QUIZ
        fig = charger(ici / "figures" / "figures.py", "fig_" + ici.parent.name[:3])
        self.FIGM = fig
        self.FIG = fig.FIGURES
        # format du 2026-12-02 : 3 quiz de 5 questions (QUIZ["quiz"])
        self.QUESTIONS = [q for bloc in self.QUIZ["quiz"] for q in bloc["questions"]]
        self.Q = {q["id"]: q for q in self.QUESTIONS}
        self.BLOC = {q["id"]: b for b, bloc in enumerate(self.QUIZ["quiz"], 1) for q in bloc["questions"]}
        self.bilan = {"ok": 0, "ko": 0}

    # ------------------------------------------------------------------ contrôles
    def ok(self, cond, msg):
        self.bilan["ok" if cond else "ko"] += 1
        print(("  ✓ " if cond else "  ✗ ") + msg)

    def titre(self, texte):
        print(texte)

    @staticmethod
    def egal(a, b):
        return sp.simplify(sp.expand(a - b)) == 0

    @staticmethod
    def egal_num(a, b, var=x, pts=(-1.3, -0.4, 0.3, 0.9, 1.7, 2.6)):
        a, b = sp.sympify(a), sp.sympify(b)
        if not (a.free_symbols or b.free_symbols):
            return abs(complex(sp.N(a - b))) < 1e-9
        return all(abs(complex(sp.N((a - b).subs(var, p)))) < 1e-9 for p in pts)

    def saisies(self, q, attendu, tol=None, var=x, pts=(-1.3, -0.4, 0.3, 0.9, 1.7, 2.6)):
        for s in q.get("acceptees", []):
            v = lire(s)
            juste = self.egal_num(v, attendu, var, pts) if tol is None else abs(float(v) - float(attendu)) <= tol + 1e-12
            self.ok(juste, f"{q['id']} acceptée « {s} » = {sp.sstr(v)} est juste")
        for s in q.get("refusees", []):
            try:
                v = lire(s)
                juste = self.egal_num(v, attendu, var, pts) if tol is None else abs(float(v) - float(attendu)) <= tol + 1e-12
            except Exception:
                v, juste = "illisible", False
            self.ok(not juste, f"{q['id']} refusée « {s} » = {v} est fausse")
        ref = lire(q["reponses"][0])
        juste = self.egal_num(ref, attendu, var, pts) if tol is None else abs(float(ref) - float(attendu)) <= tol + 1e-12
        self.ok(juste, f"{q['id']} réponse de référence « {q['reponses'][0]} » juste")

    def cle(self, q, verites):
        bonnes = [i for i, v in enumerate(verites) if v]
        if q["type"] == "qcm":
            self.ok(bonnes == [q["bonne"]], f"{q['id']} : seule la réponse n° {q['bonne']} est juste (calcul : {bonnes})")
        elif q["type"] == "multi":
            self.ok(sorted(q["bonnes"]) == bonnes, f"{q['id']} : bonnes = {q['bonnes']} (calcul : {bonnes})")
        else:
            raise ValueError(q["type"])

    def vf(self, q, verite):
        self.ok(q["reponse"] is bool(verite), f"{q['id']} : clé {'Vrai' if verite else 'Faux'}")

    def structure(self):
        tous = self.QUIZ["quiz"]
        blocs, exo = tous[:3], tous[3] if len(tous) > 3 else None
        qs = self.QUESTIONS
        types = {q["type"] for q in qs}
        self.ok(len(tous) == 4 and all(len(b["questions"]) == 5 for b in blocs), "3 quiz de 5 questions + 1 exercice complet")
        if exo:
            self.ok(exo.get("exercice") is True and 6 <= len(exo["questions"]) <= 10 and 0 < exo.get("duree", 0) <= 30
                    and bool(exo.get("contexte")), f"exercice complet : {len(exo['questions'])} questions, {exo.get('duree')} min, contexte")
            if exo.get("contexte_figure"):
                self.ok(exo["contexte_figure"] in self.FIG and not vert(self.FIG[exo["contexte_figure"]]),
                        "exercice : figure du contexte définie et sans réponse")
            self.ok(all(q.get("partie") in self.QUIZ["parties"] for q in exo["questions"]), "exercice : parties connues")
        self.ok(types == {"qcm", "multi", "vf", "saisie", "associer", "ordre"}, f"les 6 types sont présents ({sorted(types)})")
        ordre = {"Découverte": 0, "Entraînement": 1, "Approfondissement": 2}
        for b, bloc in enumerate(blocs, 1):
            rangs = [ordre[q["niveau"]] for q in bloc["questions"]]
            self.ok(rangs == sorted(rangs), f"quiz {b} : progression Découverte → Entraînement → Approfondissement")
            self.ok(all(q.get("partie") in bloc["parties"] for q in bloc["questions"]), f"quiz {b} : parties des questions dans celles du quiz")
            self.ok(all(any(q.get("partie") == p for q in bloc["questions"]) for p in bloc["parties"]), f"quiz {b} : chaque partie a une question")
        couvertes = {p for bloc in blocs for p in bloc["parties"]}
        self.ok(couvertes == set(self.QUIZ["parties"]), "les 3 quiz couvrent toutes les parties du cours")
        self.ok(len({q["id"] for q in qs}) == len(qs), "identifiants uniques")
        for q in qs:
            e = q.get("explication", "")
            self.ok("::: resultat" in e, f"{q['id']} : explication avec résultat")
            if q["type"] == "ordre":
                self.ok(3 <= len(q["etapes"]) <= 6, f"{q['id']} : 3 à 6 étapes")
            if q["type"] == "associer":
                d = q.get("droite") or q.get("droite_figures")
                self.ok(len(q["gauche"]) == len(d) and len(set(d)) == len(d), f"{q['id']} : paires complètes et distinctes")
            for champ in ("figure", "figure_corrige"):
                nom = q.get(champ)
                if nom:
                    self.ok(nom in self.FIG, f"{q['id']} : figure « {nom} » définie")
            if q.get("figure"):
                self.ok(not vert(self.FIG[q["figure"]]), f"{q['id']} : figure d'énoncé sans vert (pas de réponse)")
            if q.get("figure_corrige"):
                self.ok(vert(self.FIG[q["figure_corrige"]]), f"{q['id']} : figure de correction complétée en vert")
            for nom in q.get("choix_figures", []) + q.get("droite_figures", []):
                self.ok(nom in self.FIG and not vert(self.FIG[nom]), f"{q['id']} : figure de choix « {nom} » neutre")

    def fin(self):
        print(f"\nBilan : {self.bilan['ok']} contrôle(s) juste(s), {self.bilan['ko']} erreur(s).")
        raise SystemExit(1 if self.bilan["ko"] else 0)
