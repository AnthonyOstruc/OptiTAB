# -*- coding: utf-8 -*-
"""Contrôles communs de la transition texte → images (30/11), appelés par verif_transition_<id>.py :

    from transition_controles import Controle
    C = Controle(ICI)                       # dossier du chapitre
    C.structure(nb=10, retires=[3630, …])   # structure complète (voir ci-dessous)
    C.ok(condition, "message")              # contrôles de valeurs propres au chapitre
    C.dans("texte", "message")              # texte présent dans exercices.txt
    C.fin()                                 # affiche « n contrôles de la transition »

structure() vérifie : nombre d'exercices, exercices retirés absents et notés dans exercices_retires.txt, types dans
l'ordre (Découverte, Entraînement, Problème, Type …/Synthèse), à CHAQUE question méthode + étape + résultat + erreur
fréquente, aucun titre « ## Partie » compté comme question, un « à retenir » dans chaque corrigé, images [IMAGE_N]
numérotées dans l'ordre et identiques à correspondance.json, fichiers d'images présents, textes alternatifs ≥ 15
caractères, idem pour le cours et la fiche."""
import json
import re
import sys
from pathlib import Path

ORDRE = {"Découverte": 0, "Entraînement": 1, "Problème": 2, "Type": 3, "Synthèse": 3}


class Controle:
    def __init__(self, ici):
        self.ici = Path(ici)
        self.n = 0
        self.ex = (self.ici / "exercices.txt").read_text(encoding="utf-8")
        self.cours = next(self.ici.glob("cours_*.txt"))
        self.fiche = next(self.ici.glob("fiche_*.txt"))
        self.corr = json.loads((self.ici / "figures" / "correspondance.json").read_text(encoding="utf-8"))

    def ok(self, c, m):
        self.n += 1
        if not c:
            print("ÉCHEC : " + m)
            sys.exit(1)

    def dans(self, txt, m):
        self.ok(txt.replace(" ", " ") in self.ex.replace(" ", " "), "absent des exercices : %s (%s)" % (m, txt))

    def structure(self, nb, retires=()):
        blocs = [b for b in self.ex.split("\n===\n") if "Énoncé:" in b]
        ids = [int(re.search(r"^Id: (\d+)", b, re.M).group(1)) for b in blocs]
        self.ok(len(blocs) == nb, "%d exercices (trouvé %d)" % (nb, len(blocs)))
        if retires:
            rt = (self.ici / "exercices_retires.txt").read_text(encoding="utf-8")
            for e in retires:
                self.ok(e not in ids, "%d retiré" % e)
                self.ok(re.search(r"^%d\b" % e, rt, re.M), "%d noté dans exercices_retires.txt" % e)
        types = [re.search(r"^=== (\S+)", b, re.M).group(1) for b in blocs]
        self.ok([ORDRE[t] for t in types] == sorted(ORDRE[t] for t in types), "types dans l'ordre")
        for b, e in zip(blocs, ids):
            et = b.split("Étapes:")[1].split("Solution:")[0]
            for s in re.split(r"^## ", et, flags=re.M)[1:]:
                self.ok(not s.startswith("Partie"), "%d : titre de partie compté comme question" % e)
                if s.startswith("Question"):
                    self.ok(all(k in s for k in ("::: methode", "::: etape", "::: resultat", "::: attention")),
                            "%d %s : méthode, étape, résultat, erreur fréquente" % (e, s.splitlines()[0]))
            self.ok("::: retenir" in et, "%d : « à retenir » dans le corrigé" % e)
            self._images(b, self.corr["exercices"].get(str(e), {}), str(e))
        for cle, f in (("cours", self.cours), ("fiches", self.fiche)):
            num = re.search(r"_(\d+)\.txt$", f.name).group(1)
            self._images(f.read_text(encoding="utf-8"), self.corr[cle].get(num, {}), f.name)

    def _images(self, texte, table, ou):
        vus = list(dict.fromkeys(int(x) for x in re.findall(r"\[IMAGE_(\d+)\]", texte)))
        self.ok(vus == list(range(1, len(vus) + 1)), "%s : images numérotées dans l'ordre" % ou)
        self.ok(set(table) == {str(k) for k in vus}, "%s : correspondance.json = images du texte" % ou)
        for k, v in table.items():
            self.ok((self.ici / "figures" / "images" / v["fichier"]).exists(), "%s : image %s" % (ou, v["fichier"]))
            self.ok(len(v["alt"]) >= 15, "%s : texte alternatif de l'image %s" % (ou, k))

    def fin(self):
        print("%d contrôles de la transition" % self.n)
