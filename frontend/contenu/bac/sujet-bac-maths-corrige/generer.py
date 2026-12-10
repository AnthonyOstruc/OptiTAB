# -*- coding: utf-8 -*-
"""Écrit formulaire.md de la page « Sujet de bac de maths corrigé » (ressources gratuites, rubrique bac).

    python -X utf8 contenu/bac/sujet-bac-maths-corrige/generer.py        (depuis frontend/)

NE PAS MODIFIER formulaire.md À LA MAIN : modifier ce fichier, puis le relancer.

Le texte du sujet, du corrigé et des réponses vient TEL QUEL du sujet 02 de la notion 369
(cours/format_v1/chantier/terminale/369_sujets-type-bac/exercices.txt, exercice 7133), dont chaque
valeur est recalculée par verif_sujets.py (376 contrôles le 26/11/2026). Ce script ne fait que :
- découper le bloc (énoncé, corrigé, réponses en bref) ;
- abaisser les titres (## Exercice → ###, ### Partie → #### dans l’énoncé, ## Question → ####) ;
- ajouter l'en-tête de la page, les parties numérotées, la FAQ et les informations de référencement.
Les figures sont celles du sujet (figures/figures.py les reprend de la notion 369).
"""
import json
import re
from pathlib import Path

ICI = Path(__file__).resolve().parent
FRONT = ICI.parents[2]
NOTION = FRONT / "cours" / "format_v1" / "chantier" / "terminale" / "369_sujets-type-bac"
ID = "7133"

texte = (NOTION / "exercices.txt").read_text(encoding="utf-8")
bloc = next(b for b in texte.split("\n===\n") if re.search(rf"^Id: {ID}$", b, re.M))
assert "=== Type bac - Sujet 02 :" in bloc, "le sujet 02 n'est plus l'exercice 7133"
MARQUE = "<!-- optitab:1 -->"
enonce = bloc.split("Énoncé:")[1].split("Étapes:")[0].replace(MARQUE, "").strip()
etapes = bloc.split("Étapes:")[1].split("Solution:")[0].replace(MARQUE, "").strip()
solution = bloc.split("Solution:")[1].replace(MARQUE, "").strip()

# ------------------------------------------------------------------ énoncé
enonce = re.sub(r"^### (Partie .*)$", r"#### \1", enonce, flags=re.M)
enonce = re.sub(r"^## (Exercice .*)$", r"### \1", enonce, flags=re.M)

# ------------------------------------------------------------------ corrigé, exercice par exercice
etapes = re.sub(r"^::: conseil Comment utiliser ce corrigé\n.*?\n:::\n", "", etapes, flags=re.S).strip()
morceaux = re.split(r"^## (Exercice \d+ : .*)$", etapes, flags=re.M)
assert morceaux[0].strip() == "" and len(morceaux) == 9, len(morceaux)
corriges = []
for titre, corps in zip(morceaux[1::2], morceaux[2::2]):
    # même style pour toutes les questions, sous les titres de partie (### Partie …)
    corps = re.sub(r"^## (Question .*)$", r"#### \1", corps, flags=re.M)
    corriges.append(corps.strip())

TITRES = [
    "Corrigé de l’exercice 1 : probabilités, loi binomiale et Bienaymé-Tchebychev",
    "Corrigé de l’exercice 2 : géométrie dans l’espace",
    "Corrigé de l’exercice 3 : suite et équation différentielle",
    "Corrigé de l’exercice 4 : fonction logarithme et intégrale",
]
ROMAINS = ["II", "III", "IV", "V"]
PROGRAMME = "*Programme de Terminale, spécialité mathématiques.*"

corps = [MARQUE, """::: conseil Par où commencer ?
- **Pour s’entraîner** : faire le sujet de la partie I en $4$ heures, calculatrice en mode examen, sans regarder le corrigé.
- **Pour se corriger** : parties II à V, exercice par exercice. Chaque question donne la méthode, le calcul détaillé, le résultat, l’erreur fréquente à éviter et les points du barème.
- **Pour vérifier vite** : la partie VI donne toutes les réponses en bref.
:::

::: remarque À propos de ce sujet
Ce sujet est **inédit** : il a été rédigé par l’équipe pédagogique OptiTAB sur le modèle de l’épreuve de mathématiques du baccalauréat (spécialité, Terminale) applicable à compter de la session 2027. Ce n’est pas un sujet officiel. Tous ses calculs ont été vérifiés par ordinateur.
:::""",
         f"## I. Le sujet : énoncé complet {{Lycée}}\n\n{PROGRAMME}\n\n{enonce}"]
for r, t, c in zip(ROMAINS, TITRES, corriges):
    corps.append(f"## {r}. {t} {{Lycée}}\n\n{PROGRAMME}\n\n{c}")
corps.append("## VI. Les réponses en bref {Lycée}\n\n"
             "Toutes les réponses, pour vérifier son travail en quelques minutes avant de lire le corrigé détaillé.\n\n"
             + solution)
contenu = "\n\n".join(corps).strip() + "\n"

# ------------------------------------------------------------------ figures (textes alternatifs du sujet)
corr = json.loads((NOTION / "figures" / "correspondance.json").read_text(encoding="utf-8"))["exercices"][ID]
figures = []
for k in sorted(corr, key=int):
    figures.append({"nom": corr[k]["fichier"].removesuffix(".png"), "alt": corr[k]["alt"]})
figures.append({"nom": "carte_sujet_bac", "carte": True,
                "alt": "Aperçu du sujet de bac de maths corrigé : spécialité Terminale, 4 heures, barème sur 20 ; exercice 1 probabilités (5 points), exercice 2 géométrie dans l’espace (4 points), exercice 3 suite et équation différentielle (4 points), exercice 4 fonction logarithme (5 points), 2 points de langue."})
appels = sorted({int(n) for n in re.findall(r"\[IMAGE_(\d+)\]", contenu)})
assert appels == list(range(1, len(figures))), appels
assert [f["nom"] for f in figures[:-1]] == [
    "s02_arbre_enonce", "s02_tetra_enonce", "s02_courbe_enonce", "s02_arbre", "s02_binomiale", "s02_bt",
    "s02_tetra", "s02_suite", "s02_edo", "s02_variations", "s02_tangente", "s02_aire"]

# ------------------------------------------------------------------ référencement
info = {
    "slug": "sujet-bac-maths-corrige",
    "titre": "Sujet de bac de maths corrigé : spécialité Terminale",
    "titreCourt": "Sujet de bac de maths corrigé",
    "titreSeo": "Sujet bac maths corrigé : spécialité Terminale, format 2027",
    "description": "Sujet de bac de maths corrigé gratuit, spécialité Terminale, au format 2027 : 4 exercices, barème sur 20 et corrigé détaillé, question par question.",
    "chapo": "Un sujet complet de bac de mathématiques, spécialité Terminale, au format de l’épreuve à partir de la session 2027 : quatre exercices indépendants notés sur 18 points, plus 2 points de maîtrise de la langue. Le corrigé détaille chaque question : la méthode, le calcul, le résultat, l’erreur fréquente à éviter et les points du barème.",
    "resume": "4 exercices, barème sur 20, corrigé détaillé",
    "vignette": "carte_sujet_bac",
    "theme": "Spécialité Terminale",
    "niveaux": ["Lycée"],
    "ordre": 1,
    "publie": "2026-11-26",
    "modifie": "2026-11-26",
    "motsCles": [
        "sujet bac maths corrigé", "sujet bac maths", "corrigé bac maths", "sujet type bac maths terminale",
        "sujet bac spécialité maths", "bac maths 2027", "épreuve de maths du bac", "bac blanc maths terminale",
        "exercice type bac Bienaymé-Tchebychev", "exercice type bac géométrie dans l’espace",
        "exercice type bac équation différentielle", "exercice type bac logarithme", "barème bac maths"],
    "figures": figures,
    "liees": ["formulaires/lois-de-probabilite", "formulaires/equations-differentielles", "formulaires/exponentielle-logarithme",
              "exercices-corriges/geometrie-espace-terminale"],
    "chapitresLies": [
        "terminale/schema-de-bernoulli-et-loi-binomiale",
        "terminale/sommes-de-variables-aleatoires",
        "terminale/concentration-loi-des-grands-nombres",
        "terminale/orthogonalite-et-distances-dans-l-espace",
        "terminale/representations-parametriques-et-equations-cartesiennes",
        "terminale/limites-et-convergence-des-suites",
        "terminale/equations-differentielles",
        "terminale/fonction-logarithme-neperien",
        "terminale/calcul-integral",
    ],
    "faq": [
        ["Comment se passe l’épreuve de maths du bac ?",
         "L’épreuve écrite de spécialité mathématiques dure 4 heures, avec la calculatrice en mode examen. À compter de la session 2027, le sujet comporte quatre exercices indépendants, et 2 points sur 20 évaluent la maîtrise de la langue : rédaction, vocabulaire et orthographe. Dans ce sujet, les exercices valent 5, 4, 4 et 5 points."],
        ["Quels chapitres tombent au bac de maths ?",
         "Tout le programme de spécialité de Terminale peut tomber : suites et récurrence, limites, exponentielle et logarithme, convexité, théorème des valeurs intermédiaires, intégrales, équations différentielles, probabilités (loi binomiale, sommes de variables, inégalité de Bienaymé-Tchebychev), géométrie dans l’espace et algorithmique en Python. Ce sujet en couvre la plupart."],
        ["Combien de temps passer sur chaque exercice ?",
         "Comptez environ 12 minutes par point : une heure pour un exercice sur 5 points, 45 à 50 minutes pour un exercice sur 4 points. Gardez 15 minutes à la fin pour relire les signes, les arrondis et l’orthographe. Commencez par l’exercice où vous êtes le plus à l’aise."],
        ["Comment utiliser l’inégalité de Bienaymé-Tchebychev au bac ?",
         "On écrit l’événement avec une valeur absolue centrée sur l’espérance, puis on majore la probabilité de s’écarter par la variance divisée par le carré de l’écart. Dans ce sujet, la masse S d’un sachet a pour espérance 720 g et pour variance 400 : la probabilité de s’écarter de 40 g ou plus est au plus 400 ÷ 1 600 = 0,25, donc la masse est comprise entre 680 g et 760 g avec une probabilité d’au moins 0,75."],
        ["Comment trouver l’équation cartésienne d’un plan ?",
         "On vérifie qu’un vecteur n(a ; b ; c) est orthogonal à deux vecteurs non colinéaires du plan, puis on écrit ax + by + cz + d = 0 et l’on trouve d avec un point du plan. Dans ce sujet, n(2 ; 1 ; 3) est normal au plan (ABC) et le point A(3 ; 0 ; 0) donne d = −6 : le plan a pour équation 2x + y + 3z − 6 = 0."],
        ["Comment résoudre une équation différentielle y′ = ay + b ?",
         "Si a n’est pas nul, les solutions sont les fonctions t ↦ Ce^(at) − b/a, où C est un réel. La condition initiale donne C. Dans ce sujet, y′ = −0,08y + 120 a pour solutions Ce^(−0,08t) + 1 500, et f(0) = 1 200 donne C = −300, soit f(t) = 1 500 − 300e^(−0,08t)."],
    ],
}
assert len(info["titreSeo"]) <= 65, len(info["titreSeo"])
assert 140 <= len(info["description"]) <= 160, len(info["description"])
(ICI / "formulaire.md").write_text("---\n" + json.dumps(info, ensure_ascii=False, indent=2) + "\n---\n" + contenu, encoding="utf-8")
print("formulaire.md écrit :", len(contenu), "caractères,", len(appels), "figures appelées,",
      len(re.findall(r"^#{3,4} Question ", contenu, re.M)), "questions corrigées")
