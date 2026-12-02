from django.db import migrations, models


class Migration(migrations.Migration):
    """Quiz de chapitre : 3 quiz de 5 questions par chapitre (consigne du 2026-12-02).

    Ajoute le numéro du quiz (1, 2 ou 3). La valeur par défaut est gardée DANS la base
    (db_default) : le serveur encore en ligne, qui ne connaît pas ce champ, continue
    d'enregistrer ses résultats (comptés comme quiz 1) jusqu'au déploiement.
    """

    dependencies = [
        ('suivis', '0006_resultatquizchapitre'),
    ]

    operations = [
        migrations.AddField(
            model_name='resultatquizchapitre',
            name='numero',
            field=models.PositiveSmallIntegerField(db_default=1, default=1, help_text='Quiz 1, 2 ou 3 du chapitre'),
        ),
    ]
