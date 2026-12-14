# -*- coding: utf-8 -*-
"""Contrôles communs des pages d'exercices corrigés du supérieur
(contenu/exercices-corriges-<maths|physique|chimie>-superieur/<slug>/).

Chaque page a son verifier.py, qui recalcule ses propres résultats (registre
des formules, figures) et appelle ce module pour tout ce qui est commun :

    from verif_exercices_superieur import Page, VRAI, approx
    P = Page(Path(__file__).resolve().parent, matiere="physique")
    P.registre({...})                  # chaque formule chiffrée de la page, recalculée
    P.textes_images([...], enonces={...})
    P.forme(questions=(4, 3, 4, 4), retours=[...], nb_liens=3)
    P.faq([...], deja=[...])
    P.fin()

Le registre : chaque formule de la page (entre $…$ ou $$…$$) qui contient un
chiffre et une relation (=, <, >, ⩽, ⩾, ≈, ≠) doit y figurer, écrite telle
quelle (espaces réduits), avec True si elle a été recalculée et trouvée juste,
ou VRAI pour une définition, une notation ou une hypothèse. Une formule
modifiée, ajoutée ou retirée est donc signalée.
"""
import json
import re
import sys
from pathlib import Path

VRAI = "hypothèse"   # définition, notation ou hypothèse (contrôlée ailleurs quand elle porte un nombre)
RELATION = re.compile(r"=|<|>|\\leqslant|\\geqslant|\\approx|\\neq")
EXAMEN = "Type concours"


def approx(v, s):
    """« ≈ s » : la valeur v arrondie au nombre de décimales de s (virgule décimale, espaces fines tolérées)."""
    s = s.replace("\\,", "").replace(" ", "").replace("{,}", ",")
    dec = len(s.split(",")[1]) if "," in s else 0
    return f"{float(v):.{dec}f}".replace(".", ",") == s


class Page:
    def __init__(self, ici, matiere):
        self.ici = Path(ici)
        self.front = self.ici.parents[2]
        self.matiere = matiere
        self.texte = (self.ici / "formulaire.md").read_text(encoding="utf-8")
        self.info = json.loads(self.texte.split("---")[1])
        self.corps = self.texte.split("<!-- optitab:1 -->", 1)[1]
        self.src = (self.ici / "figures" / "figures.py").read_text(encoding="utf-8")
        self.erreurs = []
        self.controles = 0
        self.nb_formules = self.nb_calculees = 0

    # ------------------------------------------------------------ bases
    def ok(self, cond, quoi):
        self.controles += 1
        if not cond:
            self.erreurs.append(quoi)

    def ecrit(self, fragment, quoi=""):
        self.ok(fragment in self.corps, f"absent du texte : {quoi or fragment}")

    def formules(self):
        blocs = re.findall(r"\$\$(.+?)\$\$", self.corps, re.S)
        sans_blocs = re.sub(r"\$\$.+?\$\$", " ", self.corps, flags=re.S)
        en_ligne = re.findall(r"\$([^$]+)\$", sans_blocs)
        return [" ".join(b.split()) for b in blocs] + [" ".join(i.split()) for i in en_ligne]

    # ------------------------------------------------------------ 1. registre
    def registre(self, registre):
        a_controler = {f for f in self.formules() if re.search(r"\d", f) and RELATION.search(f)}
        for f in sorted(a_controler):
            self.ok(f in registre, f"formule non contrôlée (modifiée ou nouvelle) : {f[:100]}")
        for f, verdict in registre.items():
            self.ok(f in a_controler, f"formule du registre absente de la page : {f[:100]}")
            self.ok(verdict is True or verdict is VRAI, f"formule fausse : {f[:100]}")
        self.nb_formules = len(a_controler)
        self.nb_calculees = sum(1 for v in registre.values() if v is True)

    # ------------------------------------------------------------ 2. textes des images
    def textes_images(self, valeurs, enonces):
        """valeurs : morceaux qui doivent figurer dans les textes alternatifs ;
        enonces : {indice de la figure d'énoncé : expression des réponses interdites}."""
        alts = {f["nom"]: f["alt"] for f in self.info["figures"]}
        tous = " ".join(alts.values())
        for v in valeurs:
            self.ok(v in tous, f"textes des images : « {v} » absent")
        noms = list(alts)
        for i, interdit in enonces.items():
            self.ok(re.search(rf"^    \"{re.escape(noms[i])}\": ex\d_enonce\(\),", self.src, re.M) is not None,
                    f"figure d’énoncé {i + 1} : {noms[i]} doit venir d’une fonction ex<k>_enonce")
            self.ok(not re.search(interdit, alts[noms[i]]), f"énoncé, figure {i + 1} : l’image donne une réponse")

    # ------------------------------------------------------------ 3. forme et référencement
    def forme(self, questions, retours, nb_liens, commandes=()):
        from PIL import Image
        info, corps, ici = self.info, self.corps, self.ici
        ok = self.ok
        ok(len(info["titreSeo"]) <= 65, f"titreSeo trop long ({len(info['titreSeo'])})")
        ok(140 <= len(info["description"]) <= 160, f"description : {len(info['description'])} caractères")
        nb_ex = len(questions)
        ok(all(re.search(rf"\b{nb_ex} exercices\b", info[c]) for c in ("description", "chapo", "resume")), "nombre d'exercices annoncé")
        ok(info["niveaux"] == ["Supérieur"] and info["theme"] == info["titreCourt"], "niveau Supérieur, thème = titre court")
        ok(len(info["motsCles"]) == 12 and len(set(info["motsCles"])) == 12, "12 mots-clés différents")
        ok(len(info["faq"]) == 6, "6 questions de FAQ")
        mjs = (self.front / "scripts" / "ressources" / "formulaires.mjs").read_text(encoding="utf-8")
        cle = {"maths": "superieurMaths", "physique": "superieurPhysique", "chimie": "superieurChimie"}[self.matiere]
        bloc = mjs.split(f"RUBRIQUES.{cle} = rubriqueSuperieur(", 1)[1].split("})", 1)[0]
        ok(f"['{info['section']}'," in bloc, f"le thème « {info['section']} » doit être une section de la rubrique {self.matiere} du supérieur")
        ok(ici.parent.name == f"exercices-corriges-{self.matiere}-superieur" and ici.name == info["slug"], "dossier de la page")
        # niveaux précis (cursus) : liste fermée du générateur, comme les classes de l'école
        permis = re.findall(r"'([^']+)'", mjs.split("export const CURSUS_SUPERIEUR = [", 1)[1].split("]", 1)[0]) if "CURSUS_SUPERIEUR" in mjs else []
        cursus = info.get("cursus", [])
        ok(2 <= len(cursus) <= 6 and len(set(cursus)) == len(cursus), "cursus : de 2 à 6 niveaux différents")
        ok(permis and all(c in permis for c in cursus), f"cursus inconnu : {[c for c in cursus if c not in permis]}")
        ok(permis and [c for c in permis if c in cursus] == cursus, "cursus dans l’ordre de la liste du générateur")
        autres = [json.loads(p.read_text(encoding="utf-8").split("---")[1]) for p in ici.parent.glob("*/formulaire.md") if p.parent != ici]
        ok(all(o.get("ordre") != info["ordre"] or o.get("section") != info["section"] for o in autres), "ordre déjà pris dans le thème")
        titres = re.findall(r"^## Exercice \d+ :.*$", corps, re.M)
        ok(len(titres) == nb_ex, f"{nb_ex} exercices")
        ok(all(t.endswith("{Supérieur}") for t in titres), "pastille {Supérieur}")
        niveaux = re.findall(r"^\| (\d) \| [^|]+ \| ([^|]+) \|$", corps, re.M)
        ok([k for k, _ in niveaux] == [str(i) for i in range(1, nb_ex + 1)], "tableau des exercices")
        for k, niv in niveaux:
            ok(re.search(rf"^## Exercice {k} :.*\n\n\*[^*\n]*· {re.escape(niv.strip())} · \d+ minutes\*$", corps, re.M) is not None,
               f"Ex{k} : niveau du tableau ≠ niveau de l'exercice")
        ok([n.strip() for _, n in niveaux].count(EXAMEN) == 1 and niveaux[-1][1].strip() == EXAMEN, f"le dernier exercice, et lui seul, est « {EXAMEN} »")
        figs = info["figures"]
        appels = [int(k) for k in re.findall(r"\[IMAGE_(\d+)\]", corps)]
        ok(appels == list(range(1, len(figs))), f"appels d'images {appels} pour {len(figs)} figures")
        ok(figs[-1].get("carte") and figs[-1]["nom"] == info["vignette"] and figs[-1]["alt"].startswith("Aperçu : "), "la carte doit être la dernière figure")
        ok(re.findall(r'^    "([^"]+)":', self.src.split("FIGURES = {", 1)[1], re.M) == [f["nom"] for f in figs], "ordre des figures : formulaire.md ≠ figures.py")
        for f in figs:
            ok(len(f["alt"]) >= 15, f"alt trop court : {f['nom']}")
            png = ici / "figures" / "images" / (f["nom"] + ".png")
            ok(png.exists(), f"image manquante : {png.name}")
            if png.exists():
                with Image.open(png) as im:
                    ok(im.width <= 900, f"{png.name} : {im.width} px de large")
        pngs = {q.stem for q in (ici / "figures" / "images").glob("*.png")}
        ok(pngs == {f["nom"] for f in figs}, f"images en trop : {pngs - {f['nom'] for f in figs}}")
        exos = re.split(r"^## Exercice (\d+) :", corps, flags=re.M)
        for i in range(1, len(exos), 2):
            k, txt = exos[i], exos[i + 1]
            en, co = txt.split("[CORRECTION]")
            ok("[IMAGE_" in en, f"Ex{k} : il faut un schéma dans l’énoncé")
            posees = len(re.findall(r"^\d+\. ", en, re.M))
            corrigees = len(re.findall(r"^#### Question ", co, re.M))
            ok(posees == corrigees == questions[int(k) - 1], f"Ex{k} : {posees} questions posées, {corrigees} corrigées")
            ok(co.count("[FIN_CORRECTION]") == 1, f"Ex{k} : fin de correction")
            for q in re.split(r"^#### ", co.split("[FIN_CORRECTION]")[0], flags=re.M)[1:]:
                titre = q.splitlines()[0]
                for boite in ("::: methode", "::: resultat", "::: attention Erreur fréquente", "[IMAGE_"):
                    ok(q.count(boite) == 1, f"Ex{k} « {titre} » : il faut un {boite}")
                ok(q.count("::: etape ") >= 2, f"Ex{k} « {titre} » : au moins deux étapes")
                ok(q.index("[IMAGE_") < q.index("::: resultat"), f"Ex{k} « {titre} » : le schéma avant le résultat")
                attention = q.split("::: attention Erreur fréquente", 1)[1].split("\n:::", 1)[0]
                ok(len(attention) >= 120 and re.search(r"[.:;] ", attention), f"Ex{k} « {titre} » : erreur fréquente trop courte")
                ok(re.search(r"\$[^$]*\d[^$]*\$", attention) is not None, f"Ex{k} « {titre} » : l’erreur fréquente sans exemple chiffré")
        ok(corps.count("[ABONNEMENT]") == 1 and corps.count("[OUTIL]") == 0 and "outil" not in info, "marqueurs : abonnement, pas d’outil")
        ok(corps.index("## Exercice 2") < corps.index("[ABONNEMENT]") < corps.index("## Exercice 3"), "abonnement après l’exercice 2")
        page = f"exercices-corriges-{self.matiere}-superieur/{info['slug']}"
        for chemin in info.get("liees", []):
            ok((self.front / "contenu" / chemin / "formulaire.md").exists(), f"page liée introuvable : {chemin}")
        for chemin in retours:
            retour = json.loads((self.front / "contenu" / chemin / "formulaire.md").read_text(encoding="utf-8").split("---")[1])
            ok(page in retour.get("liees", []), f"lien retour absent : {chemin}")
        liens = re.findall(r"\]\((/ressources-gratuites/[^)]*)\)", corps)
        ok(len(liens) == nb_liens, f"{len(liens)} liens dans le texte ({nb_liens} attendus)")
        for lien in liens:
            ok(lien.endswith("/"), f"lien sans « / » final : {lien}")
            ok((self.front / "contenu" / lien.removeprefix("/ressources-gratuites/").strip("/") / "formulaire.md").exists(), f"lien mort : {lien}")
        sans_math = re.sub(r"\$[^$]+\$", "", re.sub(r"\$\$.+?\$\$", "", corps, flags=re.S))
        ok("'" not in sans_math, "apostrophes typographiques")
        ok("'" not in json.dumps(info, ensure_ascii=False), "apostrophes typographiques (en-tête)")
        ok("«" not in corps and "»" not in corps, "pas de guillemets « » dans le texte")
        ok("brevet" not in self.texte.lower() and "sweelco" not in self.texte.lower() and "OPTITAB" not in self.texte, "mots interdits")
        ok(not re.search(r"\b(\d+) (?:chapitres|exercices corrigés en ligne)", self.texte), "aucun chiffre du site écrit en dur")
        for fichier in (ici / "formulaire.md", ici / "figures" / "figures.py", ici / "verifier.py"):
            octets = fichier.read_bytes()
            ok(b"\r\n" not in octets, f"{fichier.name} : fins de ligne LF")
            ok(not any(c in octets for c in (b"\t", b"\x0c", b"\x08", b"\x07", b"\x0b")), f"{fichier.name} : caractère de contrôle (antislash avalé ?)")
        mots = ("frac", "dfrac", "tfrac", "leqslant", "geqslant", "infty", "sqrt", "left", "right", "mathrm", "approx", "times", "ln", "int",
                "Delta", "gamma", "eta", "text", "mathbb") + tuple(commandes)
        motif = re.compile(rf"(?<![\\A-Za-z])({'|'.join(mots)})(?![A-Za-z])")
        for f in self.formules():
            propre = re.sub(r"\\text\{[^}]*\}|\\mathrm\{[^}]*\}", "", f)
            ok(not motif.search(propre), f"commande LaTeX sans antislash : {f[:50]}")
        ok(corps.count("$") % 2 == 0, "nombre impair de $")
        for a, b in (("\\left", "\\right"), ("\\begin{aligned}", "\\end{aligned}"), ("{", "}")):
            ok(corps.count(a) == corps.count(b), f"{a} et {b} : pas autant de chaque")

    # ------------------------------------------------------------ 4. FAQ
    def faq(self, exemples, deja):
        questions = {q for q, _ in self.info["faq"]}
        for p in self.front.joinpath("contenu").glob("*/*/formulaire.md"):
            if p.parent == self.ici:
                continue
            try:
                autre = json.loads(p.read_text(encoding="utf-8").split("---")[1])
            except (ValueError, IndexError):
                continue
            self.ok(not questions & {q for q, _ in autre.get("faq", [])}, f"question de FAQ déjà posée dans {p.parent.name}")
        reponses = " ".join(r for _, r in self.info["faq"])
        for texte, juste in exemples:
            self.ok(texte in reponses, f"FAQ : « {texte} » absent")
            self.ok(juste, f"FAQ : « {texte} » faux")
        for d in deja:
            self.ok(d not in self.corps, f"exemple de la FAQ repris dans les exercices : {d}")

    # ------------------------------------------------------------ fin
    def fin(self):
        print(f"{self.controles} contrôles ({self.nb_formules} formules inventoriées, dont {self.nb_calculees} recalculées), {len(self.erreurs)} erreur(s)")
        for e in self.erreurs[:40]:
            print("  ✗", e)
        sys.exit(1 if self.erreurs else 0)
