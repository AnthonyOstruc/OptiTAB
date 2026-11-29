"""
Qui peut suivre le travail d'un élève ?

- un parent dont la demande de suivi a été acceptée par l'élève ;
- un professeur : administrateur, ou personne à qui un administrateur a ouvert
  l'espace professeur (table `Professeur`).
"""
from users.models import ParentChild, Professeur


def est_admin(user) -> bool:
    return bool(user and (getattr(user, 'is_staff', False) or getattr(user, 'is_superuser', False)))


def est_professeur(user) -> bool:
    if not user or not getattr(user, 'is_authenticated', False):
        return False
    if est_admin(user):
        return True
    return Professeur.objects.filter(user_id=user.id).exists()


def est_parent_de(user, child_id) -> bool:
    if getattr(user, 'role', 'student') != 'parent':
        return False
    return ParentChild.objects.filter(
        parent=user, child_id=child_id, status=ParentChild.STATUS_ACCEPTED
    ).exists()


def peut_suivre(user, child_id) -> bool:
    return est_parent_de(user, child_id) or est_professeur(user)
