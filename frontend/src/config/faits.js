// FICHIER GÉNÉRÉ par scripts/faits/actualiser_faits.py : ne pas le modifier à la main.
// Source unique des chiffres et des prix affichés sur tout le site (relevé de la base).
// Mise à jour : backend\venv\Scripts\python.exe frontend\scripts\faits\actualiser_faits.py
export const FAITS = {
  "releve": "2026-11-30 18:38",
  "classes": {
    "maths": {
      "1ère": {
        "chapitres": 14,
        "exercices": 133
      },
      "2nde": {
        "chapitres": 16,
        "exercices": 209
      },
      "3ème": {
        "chapitres": 19,
        "exercices": 344
      },
      "4ème": {
        "chapitres": 18,
        "exercices": 298
      },
      "5ème": {
        "chapitres": 20,
        "exercices": 200
      },
      "6ème": {
        "chapitres": 26,
        "exercices": 260
      },
      "CE1": {
        "chapitres": 32,
        "exercices": 320
      },
      "CE2": {
        "chapitres": 36,
        "exercices": 324
      },
      "CM1": {
        "chapitres": 21,
        "exercices": 210
      },
      "CM2": {
        "chapitres": 21,
        "exercices": 210
      },
      "CP": {
        "chapitres": 30,
        "exercices": 270
      },
      "MPSI / MP2I": {
        "chapitres": 20,
        "exercices": 240
      },
      "Terminale": {
        "chapitres": 29,
        "exercices": 320
      }
    },
    "physique-chimie": {
      "1ère": {
        "chapitres": 21,
        "exercices": 252
      },
      "2nde": {
        "chapitres": 18,
        "exercices": 216
      },
      "3ème": {
        "chapitres": 17,
        "exercices": 204
      },
      "4ème": {
        "chapitres": 15,
        "exercices": 150
      },
      "5ème": {
        "chapitres": 15,
        "exercices": 150
      },
      "Terminale": {
        "chapitres": 27,
        "exercices": 324
      }
    }
  },
  "niveauxActifs": {
    "1ère": true,
    "2nde": true,
    "3ème": true,
    "4ème": true,
    "5ème": true,
    "6ème": true,
    "CE1": true,
    "CE2": true,
    "CM1": true,
    "CM2": true,
    "CP": false,
    "MPSI / MP2I": true,
    "Terminale": true
  },
  "formules": [
    {
      "nom": "Pass 1 jour",
      "type": "premium",
      "mode": "one_time",
      "periode": "daily",
      "prix": 3.99,
      "joursAcces": 1
    },
    {
      "nom": "Hebdomadaire",
      "type": "basic",
      "mode": "subscription",
      "periode": "weekly",
      "prix": 4.99,
      "joursAcces": null
    },
    {
      "nom": "Mensuel",
      "type": "basic",
      "mode": "subscription",
      "periode": "monthly",
      "prix": 7.99,
      "joursAcces": null
    },
    {
      "nom": "Accompagné",
      "type": "accompagne",
      "mode": "subscription",
      "periode": "monthly",
      "prix": 39.0,
      "joursAcces": null
    },
    {
      "nom": "Pass Annuel",
      "type": "basic",
      "mode": "one_time",
      "periode": "yearly",
      "prix": 79.99,
      "joursAcces": 365
    },
    {
      "nom": "Suivi VIP",
      "type": "particuliers",
      "mode": "subscription",
      "periode": "monthly",
      "prix": 85.0,
      "joursAcces": null
    }
  ]
}

export default FAITS
