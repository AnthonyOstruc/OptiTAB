"""Retrait du niveau CP demandé par le propriétaire le 23 novembre 2026.

Exécuter dans manage.py shell ; simulation par défaut, --appliquer pour écrire.
Seul est_actif du niveau France / CP (23) est modifié. Aucun contenu supprimé.
"""
import sys
from datetime import datetime
from pathlib import Path

from django.conf import settings
from django.core import serializers
from django.db import transaction
from pays.models import Niveau

sortie = Path(settings.BASE_DIR).parent / "frontend/cours/format_v1/sauvegardes"
niveau = Niveau.objects.get(pk=23)
assert niveau.nom == "CP" and niveau.pays_id == 1
print("Avant :", {"id": niveau.pk, "nom": niveau.nom, "est_actif": niveau.est_actif})
print("Après : est_actif=False ; contenus conservés.")
if "--appliquer" not in sys.argv:
    print("SIMULATION : aucune écriture en base.")
else:
    with transaction.atomic():
        niveau = Niveau.objects.select_for_update().get(pk=23)
        assert niveau.nom == "CP" and niveau.pays_id == 1
        assert niveau.est_actif, "CP déjà désactivé : aucune nouvelle modification."
        sortie.mkdir(parents=True, exist_ok=True)
        sauvegarde = sortie / f"desactiver_niveau_cp_{datetime.now():%Y%m%d-%H%M%S}.json"
        sauvegarde.write_text(serializers.serialize("json", [niveau], indent=2), encoding="utf-8")
        assert sauvegarde.stat().st_size > 0
        assert Niveau.objects.filter(pk=23, est_actif=True).update(est_actif=False) == 1
    niveau.refresh_from_db()
    assert niveau.est_actif is False
    print("CP désactivé. Sauvegarde :", sauvegarde)
