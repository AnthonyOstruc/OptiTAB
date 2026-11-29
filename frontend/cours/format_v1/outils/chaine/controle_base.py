# -*- coding: utf-8 -*-
"""Contrôle en LECTURE SEULE de ce qui est en base après une publication.

Depuis backend/ :
  ATTENDUS='{"6377":"cible","6378":"pendule"}' COURS=500 \
  PYTHONUTF8=1 venv/Scripts/python.exe manage.py shell -c "exec(open(r'<chemin>/controle_base.py', encoding='utf-8').read())"

Pour chaque exercice : le mot attendu est-il présent, combien d'images, combien d'erreurs fréquentes.
Pour le cours (variable COURS, facultative) : longueur du contenu et nombre d'images.
"""
import json
import os

from cours.models import Cours, CoursImage
from curriculum.models import Exercice, ExerciceImage

attendus = json.loads(os.environ.get("ATTENDUS", "{}"))
champs = ["titre", "contenu", "question", "reponse_correcte", "etapes"]
for i, mot in attendus.items():
    e = Exercice.objects.get(id=int(i))
    t = " ".join(str(getattr(e, c) or "") for c in champs)
    print(i, "OK" if mot in t else "ABSENT", "| images :", ExerciceImage.objects.filter(exercice=e).count(),
          "| erreurs fréquentes :", str(e.etapes or "").count("Erreur fréquente"))
if os.environ.get("COURS"):
    c = Cours.objects.get(id=int(os.environ["COURS"]))
    print("cours", c.id, len(str(c.contenu)), "caractères | images :", CoursImage.objects.filter(cours=c).count())
