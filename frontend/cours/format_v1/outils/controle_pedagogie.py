# -*- coding: utf-8 -*-
"""Contrôle de la PROFONDEUR PÉDAGOGIQUE d'une notion (consigne du 2026-11-11).

Usage : python outils/controle_pedagogie.py <dossier_notion> [<dossier> …]

Bloquant (code de sortie 1) si l'un des critères n'est pas atteint :
- chaque exercice : au moins 4 questions numérotées dans l'énoncé ;
- chaque « ## Question … » des Étapes : un `::: methode`, au moins un `::: etape`, un `::: resultat` ;
- par notion : au moins 10 `::: attention` (erreurs fréquentes) dans les corrigés,
  au moins 6 `::: retenir`, au moins 4 figures appelées dans les corrigés ;
- cours d'au moins 14 000 caractères, avec au moins 3 `::: methode` ou `::: exemple` résolus,
  au moins 3 figures ;
- corrigé moyen d'au moins 3 000 caractères par exercice.
Modèle de référence : chantier/terminale-pc/432_transformations-acide-base.
"""
import re
import sys
from pathlib import Path

SEUILS_LYCEE = dict(questions_min=4, attention_min=10, retenir_min=6, figures_corriges_min=4,
                    cours_min=14000, cours_methodes_min=3, cours_figures_min=3, corrige_moyen_min=3000)
# Format « album » du CE1 (demande du propriétaire, 23/11) : peu de texte, beaucoup d'images.
# On impose donc aussi des MAXIMUMS de texte, et une image par question dans les corrigés.
SEUILS_ALBUM = dict(questions_min=3, attention_min=10, retenir_min=6, figures_corriges_min=25,
                    cours_min=2000, cours_methodes_min=3, cours_figures_min=10, corrige_moyen_min=500,
                    cours_max=6000, corrige_moyen_max=2500)
# Physique-chimie de 4e et de 5e (question du propriétaire, 24/11 : « un cours un peu plus petit n'est pas mieux ? ») :
# cours plus court et plus illustré pour des élèves de 12-14 ans (9 000 à 12 500 caractères, au moins 8 figures) ;
# exercices et corrigés inchangés (méthode, étapes, résultat, erreur fréquente à chaque question).
SEUILS_COLLEGE = dict(SEUILS_LYCEE, cours_min=9000, cours_max=12500, cours_figures_min=8)
SEUILS = SEUILS_LYCEE

# TRANSITION TEXTE → IMAGES, maths de la 3e au CE2 (demande du propriétaire, 29/11) : de la Seconde (plus de texte)
# au CE1 « album » (une image par question), chaque classe a un peu moins de texte et un peu plus d'images que la
# classe au-dessus. Mesures de départ (29/11) : images par question dans les corrigés 2nde 0,23 · 3e 0,13 · 4e 0,16 ·
# 5e 0,25 · 6e 0,27 · CM2 0,51 · CM1 0,51 · CE2 0,55 · CE1 1,00 ; caractères de corrigé par question 2nde 625 ·
# 3e 344 · 4e 379 · 5e 528 · 6e 582 · CM 761 · CE1 291 ; cours 2nde 14,7 k · 3e 7,4 k · 6e 12 k · CM-CE2 14 k · CE1 2 k.
# Clés : cours (min, max) en caractères, figures du cours (min), images par question dans les corrigés (min),
# part des énoncés illustrés (min), caractères de corrigé par question (max), fiche (max car., min images).
# 30/11 : car_q compte le texte LU (texte_lu : sans le code des formules) ; seuils d'avant (caractères du fichier)
# multipliés par 0,76 (rapport mesuré sur les chapitres de 3e les plus bavards) : aucun seuil n'est plus sévère
# qu'avant pour un texte sans formules, et un chapitre riche en fractions n'est plus pénalisé par le code LaTeX.
GRADUES = {
    "3e":  dict(cours=(6000, 9500), cours_fig=8,  img_q=0.30, enonces=0.60, car_q=395, fiche=(2600, 2)),
    "4e":  dict(cours=(5500, 9000), cours_fig=9,  img_q=0.40, enonces=0.70, car_q=365, fiche=(2500, 2)),
    "5e":  dict(cours=(5000, 8000), cours_fig=10, img_q=0.50, enonces=0.80, car_q=335, fiche=(2300, 3)),
    "6e":  dict(cours=(4500, 7000), cours_fig=11, img_q=0.60, enonces=0.90, car_q=310, fiche=(2100, 3)),
    "cm2": dict(cours=(4000, 6000), cours_fig=12, img_q=0.70, enonces=1.00, car_q=290, fiche=(1700, 4)),
    "cm1": dict(cours=(3500, 5500), cours_fig=12, img_q=0.80, enonces=1.00, car_q=265, fiche=(1500, 4)),
    "ce2": dict(cours=(3000, 5000), cours_fig=12, img_q=0.90, enonces=1.00, car_q=245, fiche=(1300, 5)),
}


def texte_lu(s):
    """Texte que l'élève LIT (30/11) : sans le code des formules ni les marques de mise en page.
    \\dfrac{3}{4} (12 caractères dans le fichier) compte « 3/4 » (3 caractères) ; une image compte 0.
    Sans cela, un chapitre de fractions paraissait deux fois plus bavard qu'il ne l'est à l'écran."""
    s = re.sub(r"\[IMAGE_\d+\]", "", s)
    s = re.sub(r"^::: ?\w*", "", s, flags=re.M)
    avant = None
    while avant != s:
        avant = s
        s = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}", r"\1/\2", s)
    s = re.sub(r"\\(left|right|displaystyle|quad|qquad|limits)\b", "", s)
    s = re.sub(r"\\[,;:! ]", "", s)
    s = re.sub(r"\\begin\{[^}]*\}|\\end\{[^}]*\}", "", s)
    s = re.sub(r"\\[a-zA-Z]+", "x", s)  # \times, \div, \pi… : un signe à l'écran
    s = re.sub(r"\\\\|[{}$&]", "", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def niveau_gradue(parties):
    """Dossier « chantier/<niveau>/<notion> » des maths 3e → CE2 (pas la physique-chimie « 3e-pc »…)."""
    for niv in GRADUES:
        if niv in parties:
            return niv
    return None


def controler(dossier):
    global SEUILS
    d = Path(dossier)
    parties = d.resolve().parts
    niv = niveau_gradue(parties)
    if niv:
        G = GRADUES[niv]
        SEUILS = dict(questions_min=3, attention_min=10, retenir_min=6, figures_corriges_min=4,
                      cours_min=G["cours"][0], cours_max=G["cours"][1], cours_methodes_min=3,
                      cours_figures_min=G["cours_fig"], corrige_moyen_min=500)
        return controler_gradue(d, niv, G)
    SEUILS = (SEUILS_ALBUM if "ce1" in parties else
              SEUILS_COLLEGE if ("4e-pc" in parties or "5e-pc" in parties) else SEUILS_LYCEE)
    defauts = []
    ex = (d / "exercices.txt").read_text(encoding="utf-8")
    blocs = [b for b in ex.split("\n===\n") if "Énoncé:" in b]
    total_corrige = 0
    for b in blocs:
        titre = re.search(r"^=== (.+)$", b, re.M)
        titre = titre.group(1) if titre else "?"
        enonce = b.split("Énoncé:")[1].split("Étapes:")[0]
        etapes = b.split("Étapes:")[1].split("Solution:")[0]
        total_corrige += len(etapes)
        nq = len(re.findall(r"^\d+\. ", enonce, re.M))
        if nq < SEUILS["questions_min"]:
            defauts.append(f"{titre} : {nq} questions dans l'énoncé (min {SEUILS['questions_min']})")
        sections = re.split(r"^## ", etapes, flags=re.M)[1:]
        for s in sections:
            nom = s.splitlines()[0]
            if not nom.startswith("Question") and not nom.startswith("Partie"):
                continue
            manque = [k for k in ("::: methode", "::: etape", "::: resultat") if k not in s]
            if manque:
                defauts.append(f"{titre} / {nom} : manque {', '.join(manque)}")
    n = max(len(blocs), 1)
    corriges = "\n".join(b.split("Étapes:")[1].split("Solution:")[0] for b in blocs)
    na = corriges.count("::: attention")
    nr = corriges.count("::: retenir")
    nf = len(re.findall(r"\[IMAGE_\d+\]", corriges))
    if na < SEUILS["attention_min"]:
        defauts.append(f"{na} erreurs fréquentes (::: attention) dans les corrigés (min {SEUILS['attention_min']})")
    if nr < SEUILS["retenir_min"]:
        defauts.append(f"{nr} « à retenir » dans les corrigés (min {SEUILS['retenir_min']})")
    if nf < SEUILS["figures_corriges_min"]:
        defauts.append(f"{nf} figures dans les corrigés (min {SEUILS['figures_corriges_min']})")
    if total_corrige / n < SEUILS["corrige_moyen_min"]:
        defauts.append(f"corrigé moyen {total_corrige // n} caractères (min {SEUILS['corrige_moyen_min']})")
    cours = next(d.glob("cours_*.txt")).read_text(encoding="utf-8")
    if len(cours) < SEUILS["cours_min"]:
        defauts.append(f"cours de {len(cours)} caractères (min {SEUILS['cours_min']})")
    nm = len(re.findall(r"^::: (methode|exemple)", cours, re.M))
    if nm < SEUILS["cours_methodes_min"]:
        defauts.append(f"{nm} méthodes ou exemples dans le cours (min {SEUILS['cours_methodes_min']})")
    nfc = len(re.findall(r"\[IMAGE_\d+\]", cours))
    if nfc < SEUILS["cours_figures_min"]:
        defauts.append(f"{nfc} figures dans le cours (min {SEUILS['cours_figures_min']})")
    if "cours_max" in SEUILS and len(cours) > SEUILS["cours_max"]:
        defauts.append(f"cours de {len(cours)} caractères (max {SEUILS['cours_max']})")
    if "corrige_moyen_max" in SEUILS and total_corrige / n > SEUILS["corrige_moyen_max"]:
        defauts.append(f"corrigé moyen {total_corrige // n} caractères (max {SEUILS['corrige_moyen_max']} en format album)")
    if SEUILS is SEUILS_ALBUM:
        for b in blocs:
            etapes = b.split("Étapes:")[1].split("Solution:")[0]
            for s in re.split(r"^## ", etapes, flags=re.M)[1:]:
                if s.startswith("Question") and "[IMAGE_" not in s:
                    defauts.append(f"{s.splitlines()[0]} : pas d'image (format album : une image par question)")
    bilan = (f"{d.name} : {len(blocs)} exos, corrigé moyen {total_corrige // n} car., "
             f"{corriges.count('::: etape')} étapes, {na} attention, {nr} retenir, {nf} fig. corrigés ; "
             f"cours {len(cours)} car., {nm} méthodes/exemples, {nfc} fig.")
    return bilan, defauts


def controler_gradue(d, niv, G):
    """Contrôle commun (méthode, étapes, résultat, erreur fréquente) + dosage texte / images de la classe."""
    defauts = []
    ex = (d / "exercices.txt").read_text(encoding="utf-8")
    blocs = [b for b in ex.split("\n===\n") if "Énoncé:" in b]
    nq_tot = 0
    car_tot = 0
    img_tot = 0
    illustres = 0
    for b in blocs:
        titre = re.search(r"^=== (.+)$", b, re.M)
        titre = titre.group(1) if titre else "?"
        enonce = b.split("Énoncé:")[1].split("Étapes:")[0]
        etapes = b.split("Étapes:")[1].split("Solution:")[0]
        illustres += "[IMAGE_" in enonce
        nq = len(re.findall(r"^\d+\. ", enonce, re.M))
        if nq < SEUILS["questions_min"]:
            defauts.append(f"{titre} : {nq} questions dans l'énoncé (min {SEUILS['questions_min']})")
        for s in re.split(r"^## ", etapes, flags=re.M)[1:]:
            nom = s.splitlines()[0]
            if not nom.startswith("Question") and not nom.startswith("Partie"):
                continue
            nq_tot += 1
            car_tot += len(texte_lu(s))  # 30/11 : texte lu par l'élève (voir texte_lu)
            img_tot += len(re.findall(r"\[IMAGE_\d+\]", s))
            manque = [k for k in ("::: methode", "::: etape", "::: resultat", "::: attention") if k not in s]
            if manque:
                defauts.append(f"{titre} / {nom} : manque {', '.join(manque)}")
    n = max(len(blocs), 1)
    nq_tot = max(nq_tot, 1)
    corriges = "\n".join(b.split("Étapes:")[1].split("Solution:")[0] for b in blocs)
    nr = corriges.count("::: retenir")
    if nr < SEUILS["retenir_min"]:
        defauts.append(f"{nr} « à retenir » dans les corrigés (min {SEUILS['retenir_min']})")
    img_q, car_q, part = img_tot / nq_tot, car_tot / nq_tot, illustres / n
    if img_q < G["img_q"] - 1e-9:
        defauts.append(f"{img_q:.2f} image par question dans les corrigés (min {G['img_q']:.2f} en {niv})")
    if car_q > G["car_q"]:
        defauts.append(f"corrigé de {car_q:.0f} caractères par question (max {G['car_q']} en {niv})")
    if part < G["enonces"] - 1e-9:
        defauts.append(f"{part:.0%} des énoncés illustrés (min {G['enonces']:.0%} en {niv})")
    cours = next(d.glob("cours_*.txt")).read_text(encoding="utf-8")
    nfc = len(re.findall(r"\[IMAGE_\d+\]", cours))
    nm = len(re.findall(r"^::: (methode|exemple)", cours, re.M))
    if not G["cours"][0] <= len(cours) <= G["cours"][1]:
        defauts.append(f"cours de {len(cours)} caractères (attendu {G['cours'][0]} à {G['cours'][1]} en {niv})")
    if nfc < G["cours_fig"]:
        defauts.append(f"{nfc} figures dans le cours (min {G['cours_fig']} en {niv})")
    if nm < SEUILS["cours_methodes_min"]:
        defauts.append(f"{nm} méthodes ou exemples dans le cours (min {SEUILS['cours_methodes_min']})")
    fiche = next(d.glob("fiche_*.txt")).read_text(encoding="utf-8")
    nff = len(re.findall(r"\[IMAGE_\d+\]", fiche))
    if "sujets-type-brevet" in d.name:
        # Exception (30/11) : la fiche des sujets type brevet résume TOUT le programme de 3e pour le jour J ;
        # le plafond d'une fiche de chapitre la viderait. Plafond 6 500 car., et au moins 4 images.
        G = dict(G, fiche=(6500, 4))
    if len(fiche) > G["fiche"][0]:
        defauts.append(f"fiche de {len(fiche)} caractères (max {G['fiche'][0]} en {niv})")
    if nff < G["fiche"][1]:
        defauts.append(f"{nff} images dans la fiche (min {G['fiche'][1]} en {niv})")
    bilan = (f"{d.name} [{niv}] : {len(blocs)} exos, {nq_tot} questions, {img_q:.2f} image/question, "
             f"{car_q:.0f} car./question, {part:.0%} énoncés illustrés ; cours {len(cours)} car., {nfc} fig. ; "
             f"fiche {len(fiche)} car., {nff} images")
    return bilan, defauts


if __name__ == "__main__":
    code = 0
    for dossier in sys.argv[1:]:
        bilan, defauts = controler(dossier)
        print(bilan)
        if defauts:
            code = 1
            print(f"  ✗ {len(defauts)} défaut(s) :")
            for x in defauts[:25]:
                print("    -", x)
            if len(defauts) > 25:
                print(f"    … et {len(defauts) - 25} autres")
        else:
            print("  ✓ profondeur pédagogique conforme")
    sys.exit(code)
