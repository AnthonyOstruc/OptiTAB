# -*- coding: utf-8 -*-
r"""Quiz du chapitre « Les actions mécaniques » (physique-chimie 5e, notion 557).

Format : format_v1/QUIZ.md ; en 5e, 2 quiz de 5 questions qui couvrent ensemble tout le cours, puis l'épreuve de
synthèse (exercice.py) — consigne du 2026-12-05.
Figures : figures/figures.py (pétanque, rivière, cinq actions, quatre effets, trampoline, tuyau d'arrosage, aimants,
luge, cerf-volant, aimant de réfrigérateur, pêche aux canards). Diagrammes objet-interactions tracés depuis le relevé
DOI ; nombre d'actions à distance, effets, pôles et métaux attirés relevés puis recalculés.
Vérifications : verif_quiz.py. Niveau 5e : on parle d'action mécanique, jamais de force.
Parties = sections I à VI du cours (cours_559.txt) ; quiz _P[0:3] et _P[3:6].
Les choix sont mélangés à l'affichage : aucun corrigé ne cite un choix par son rang.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("exercice_557", Path(__file__).with_name("exercice.py"))
_ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ex)
EXERCICE = _ex.EXERCICE

_CHAPITRE = {
    "notion": 557,
    "titre": "Les actions mécaniques",
    "parties": _ex.PARTIES,
}
_P = _CHAPITRE["parties"]
_n = len(_P)

_LISTE = [
    # ================================================================ quiz 1 : acteur, contact, effets
    {
        "id": "a1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "La partie de pétanque",
        "partie": _P[0],
        "enonce": r"Gaspard lance sa boule de pétanque ; elle frappe le cochonnet, qui se met à rouler (figure). Dans l’action qui met le cochonnet en mouvement, quel objet est l’acteur ?",
        "figure": "a1_enonce",
        "choix": [r"La boule", r"Le cochonnet", r"Gaspard", r"Le sol"],
        "bonne": 0,
        "explication": r"""1. **Le receveur** : l’objet qui subit l’effet est le cochonnet : immobile, il se met à rouler (figure).
2. **L’acteur** : l’objet responsable de cet effet est la boule, qui touche le cochonnet ; Gaspard ne la touche plus.
3. **Conclure** : « la boule exerce une action sur le cochonnet » ; on obtient : l’acteur est la boule.
::: resultat
L’acteur est la boule ; le receveur est le cochonnet.
:::
::: attention Erreur fréquente
Désigner Gaspard : il a lancé la boule, mais au moment du choc, c’est la boule qui agit sur le cochonnet.
:::""",
        "figure_corrige": "a1_corrige",
    },
    {
        "id": "a2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "La feuille sur la rivière",
        "partie": _P[0],
        "enonce": r"Une feuille tombée dans la rivière est emportée par le courant (figure). Ambre affirme : « Personne ne pousse la feuille : aucune action mécanique ne s’exerce sur elle. »",
        "figure": "a2_enonce",
        "reponse": False,
        "explication": r"""1. **Le receveur** : la feuille est mise en mouvement : elle subit une action (figure).
2. **L’acteur** : c’est l’eau de la rivière, qui touche la feuille et l’entraîne ; un acteur n’est pas forcément une personne.
3. **Conclure** : l’eau exerce une action mécanique sur la feuille ; on obtient une affirmation fausse.
::: resultat
Faux : l’eau de la rivière exerce une action mécanique sur la feuille ; l’acteur n’est pas une personne.
:::
::: attention Erreur fréquente
Croire qu’une action mécanique est toujours faite par une personne : le vent, l’eau, la Terre ou un aimant peuvent être des acteurs.
:::""",
        "figure_corrige": "a2_corrige",
    },
    {
        "id": "a3",
        "type": "saisie",
        "niveau": "Entraînement",
        "theme": "Cinq actions à classer",
        "partie": _P[1],
        "enonce": r"Voici cinq actions mécaniques (figure). Dans combien d’entre elles l’action est-elle à distance ?",
        "figure": "a3_enonce",
        "nature": "nombre",
        "reponses": ["2"],
        "acceptees": ["2"],
        "refusees": ["3", "1", "5", "0"],
        "placeholder": "nombre d’actions",
        "explication": r"""1. **La question à se poser** : l’acteur et le receveur se touchent-ils (figure) ?
2. **Les actions de contact** : l’air soufflé touche le moulinet ; la pointe du compas touche la feuille ; l’eau de la piscine touche le matelas.
3. **Les actions à distance** : la Terre attire la goutte de pluie et l’aimant attire l’agrafe, sans les toucher ; on obtient $2$ actions à distance.
::: resultat
$2$ actions sont à distance : celle de la Terre sur la goutte et celle de l’aimant sur l’agrafe.
:::
::: attention Erreur fréquente
Compter l’air soufflé parmi les actions à distance parce qu’on ne le voit pas : l’air est de la matière, il touche le moulinet.
:::""",
        "figure_corrige": "a3_corrige",
    },
    {
        "id": "a4",
        "type": "associer",
        "niveau": "Entraînement",
        "theme": "Quatre effets",
        "partie": _P[2],
        "enonce": r"Voici quatre actions mécaniques (figure). Associer chaque action à son effet.",
        "figure": "a4_enonce",
        "gauche": [r"La main de Zoé pousse la balançoire immobile.", r"La Terre attire la trottinette dans la descente.",
                   r"Le bord de la piste renvoie la balle de mini-golf.", r"Le dictionnaire est posé sur le coussin."],
        "droite": [r"Elle met la balançoire en mouvement.", r"Elle augmente la vitesse de la trottinette.",
                   r"Il modifie la trajectoire de la balle.", r"Il déforme le coussin."],
        "explication": r"""1. **La méthode** : décrire l’objet avant puis après l’action, et nommer ce qui change (figure).
2. **Mouvement et vitesse** : la balançoire était immobile, elle se met à bouger ; dans la descente, la trottinette va de plus en plus vite.
3. **Direction et forme** : la balle repart dans une autre direction ; le coussin se creuse sous le dictionnaire ; on obtient les quatre associations.
::: resultat
Balançoire : mise en mouvement ; trottinette : vitesse augmentée ; balle de mini-golf : trajectoire modifiée ; coussin : déformé.
:::
::: attention Erreur fréquente
Confondre « mettre en mouvement » et « modifier la vitesse » : on met en mouvement un objet immobile ; on modifie la vitesse d’un objet qui bouge déjà.
:::""",
        "figure_corrige": "a4_corrige",
    },
    {
        "id": "a5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "Le trampoline de Léa",
        "partie": _P[2],
        "enonce": r"Léa saute sur un trampoline : la toile s’enfonce sous ses pieds, puis la renvoie vers le haut (figure). Cocher toutes les affirmations justes.",
        "figure": "a5_enonce",
        "choix": [
            r"Léa déforme la toile du trampoline.",
            r"La toile modifie la vitesse de Léa : elle la freine, puis la renvoie vers le haut.",
            r"L’action de Léa sur la toile est une action à distance.",
            r"La toile reprend sa forme : elle est élastique.",
            r"Seule Léa agit : la toile n’agit pas sur elle.",
        ],
        "bonnes": [0, 1, 3],
        "explication": r"""1. **L’action de Léa** : ses pieds touchent la toile (action de contact) et la creusent : Léa déforme la toile (figure).
2. **L’action de la toile** : la toile freine Léa, puis la renvoie vers le haut : elle modifie sa vitesse ; Léa et la toile agissent l’une sur l’autre, elles sont en interaction.
3. **L’élasticité** : comme un ressort, la toile reprend sa forme ; on obtient trois affirmations justes.
::: resultat
Vraies : Léa déforme la toile ; la toile modifie la vitesse de Léa ; la toile, élastique, reprend sa forme.
:::
::: attention Erreur fréquente
Oublier que les actions vont par deux : quand Léa agit sur la toile, la toile agit aussi sur Léa.
:::""",
        "figure_corrige": "a5_corrige",
    },
    # ================================================================ quiz 2 : distance, diagrammes, erreurs
    {
        "id": "b1",
        "type": "qcm",
        "niveau": "Découverte",
        "theme": "Le jet d’eau de Clément",
        "partie": _P[3],
        "enonce": r"Clément arrose le jardin : l’eau sort du tuyau à l’horizontale, puis son jet se courbe vers le sol (figure). Quel objet courbe la trajectoire du jet ?",
        "figure": "b1_enonce",
        "choix": [r"La Terre, qui attire l’eau à distance", r"Le tuyau, qui pousse l’eau vers le bas",
                  r"L’herbe du jardin, qui attire l’eau", r"Aucun objet : l’eau retombe d’elle-même"],
        "bonne": 0,
        "explication": r"""1. **L’effet** : la trajectoire du jet n’est pas une ligne droite : elle se courbe vers le sol (figure).
2. **L’acteur** : une fois sortie du tuyau, l’eau n’est plus touchée que par l’air ; c’est la Terre qui l’attire vers le sol, à distance.
3. **Conclure** : on obtient : la Terre courbe la trajectoire du jet.
::: resultat
C’est la Terre : elle attire l’eau vers le sol, à distance, et courbe la trajectoire du jet.
:::
::: attention Erreur fréquente
Penser que l’eau retombe « d’elle-même » : sans l’action de la Terre, le jet continuerait tout droit.
:::""",
        "figure_corrige": "b1_corrige",
    },
    {
        "id": "b2",
        "type": "vf",
        "niveau": "Découverte",
        "theme": "Les aimants d’Inès",
        "partie": _P[3],
        "enonce": r"Inès approche deux aimants droits l’un de l’autre (figure). Elle affirme : « Ces deux aimants vont se repousser. »",
        "figure": "b2_enonce",
        "reponse": True,
        "explication": r"""1. **Lire le schéma** : l’aimant de gauche présente son pôle S ; celui de droite présente aussi son pôle S (figure).
2. **La règle** : des pôles identiques face à face se repoussent ; des pôles différents s’attirent.
3. **Conclure** : S face à S : les aimants se repoussent, sans se toucher ; on obtient : Inès a raison.
::: resultat
Vrai : deux pôles S sont face à face ; les aimants se repoussent.
:::
::: attention Erreur fréquente
Croire que deux aimants s’attirent toujours : cela dépend des pôles qui sont face à face.
:::""",
        "figure_corrige": "b2_corrige",
    },
    {
        "id": "b3",
        "type": "ordre",
        "niveau": "Entraînement",
        "theme": "La luge de Tom",
        "partie": _P[4],
        "enonce": r"Tom descend une pente enneigée sur sa luge (figure). Pour construire le diagramme objet-interactions de la luge, ranger les étapes dans l’ordre.",
        "figure": "b3_enonce",
        "etapes": [r"Écrire « luge » au centre, dans une bulle.",
                   r"Chercher les objets qui touchent la luge : la neige, l’air et Tom.",
                   r"Ajouter la Terre, qui agit à distance.",
                   r"Relier : traits pleins pour la neige, l’air et Tom ; pointillés pour la Terre."],
        "explication": r"""1. **L’objet étudié** : on commence par écrire « luge » au centre (figure).
2. **Les actions** : on cherche d’abord tous les objets qui touchent la luge (neige, air, Tom), puis on ajoute la Terre.
3. **Les traits** : on relie chaque objet à la luge, trait plein si contact, pointillés si à distance ; on obtient l’ordre : centre, contacts, Terre, traits.
::: resultat
Ordre : la luge au centre, les objets qui la touchent, la Terre, puis les traits pleins ou pointillés.
:::
::: attention Erreur fréquente
Oublier l’air ou la Terre : l’air touche la luge, et la Terre agit sur tous les objets.
:::""",
        "figure_corrige": "b3_corrige",
    },
    {
        "id": "b4",
        "type": "qcm",
        "niveau": "Entraînement",
        "theme": "Le cerf-volant de Romane",
        "partie": _P[4],
        "enonce": r"Romane fait voler son cerf-volant, poussé par le vent et retenu par un fil (figure). Que manque-t-il à son diagramme objet-interactions ?",
        "figure": "b4_enonce",
        "choix": [r"L’air (le vent), relié par un trait plein", r"L’air (le vent), relié par des pointillés",
                  r"Le Soleil, relié par des pointillés", r"Rien : le diagramme est complet"],
        "bonne": 0,
        "explication": r"""1. **Ce qui touche le cerf-volant** : le fil et l’air ; le vent pousse sa toile (figure).
2. **Ce qui agit à distance** : la Terre, déjà présente dans le diagramme de Romane.
3. **Conclure** : il manque l’air, qui touche le cerf-volant : un trait plein ; on obtient : l’air, relié par un trait plein.
::: resultat
Il manque l’air (le vent), relié au cerf-volant par un trait plein : c’est une action de contact.
:::
::: attention Erreur fréquente
Relier l’air par des pointillés parce qu’on ne le voit pas : l’air est de la matière, il touche le cerf-volant.
:::""",
        "figure_corrige": "b4_corrige",
    },
    {
        "id": "b5",
        "type": "multi",
        "niveau": "Approfondissement",
        "theme": "L’aimant du réfrigérateur",
        "partie": _P[5],
        "enonce": r"Nathan accroche une carte postale sur la porte en acier du réfrigérateur avec un petit aimant (figure). Cocher toutes les affirmations justes.",
        "figure": "b5_enonce",
        "choix": [
            r"La porte et l’aimant agissent l’un sur l’autre.",
            r"La Terre n’agit pas sur l’aimant, puisqu’on ne voit rien entre eux.",
            r"Sur une porte en aluminium, l’aimant ne tiendrait pas.",
            r"L’aimant tiendrait aussi sur une porte en bois.",
            r"Sans la porte, l’aimant et la carte tomberaient : l’action de la porte empêche un mouvement.",
        ],
        "bonnes": [0, 2, 4],
        "explication": r"""1. **L’interaction** : l’aimant attire la porte en acier et la porte agit sur l’aimant : ils agissent l’un sur l’autre (figure).
2. **Les matériaux** : l’acier est attiré par un aimant, mais pas l’aluminium ni le bois : sur ces portes, l’aimant tomberait.
3. **Les actions invisibles** : la Terre attire l’aimant à distance ; la porte l’empêche de tomber ; on obtient trois affirmations justes.
::: resultat
Vraies : la porte et l’aimant agissent l’un sur l’autre ; sur une porte en aluminium, l’aimant ne tiendrait pas ; l’action de la porte empêche l’aimant et la carte de tomber.
:::
::: attention Erreur fréquente
Nier l’action de la Terre parce qu’on ne voit rien entre elle et l’aimant : une action à distance agit sans contact.
:::""",
        "figure_corrige": "b5_corrige",
    },
]

_Q = {q["id"]: q for q in _LISTE}
QUIZ = {**_CHAPITRE, "quiz": [
    {
        "titre": "Acteur, contact et effets",
        "intro": "Trouver l’acteur et le receveur d’une action, la classer (contact ou à distance) et reconnaître son effet.",
        "duree": 6,
        "parties": _P[0:_n // 2],
        "questions": [_Q[i] for i in ("a1", "a2", "a3", "a4", "a5")],
    },
    {
        "titre": "Terre, aimants et diagrammes",
        "intro": "Utiliser l’attraction de la Terre et des aimants, construire un diagramme objet-interactions et éviter les pièges classiques.",
        "duree": 6,
        "parties": _P[_n // 2:],
        "questions": [_Q[i] for i in ("b1", "b2", "b3", "b4", "b5")],
    },
    EXERCICE,
]}
