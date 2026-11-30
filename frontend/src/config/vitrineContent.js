// Contenu de la vitrine (pages hors connexion).
// Tous les textes sont ici : les composants ne font que les mettre en page.
//
// MATIÈRES — la liste `vitrineMatieres` pilote l'accueil (titre, cartes des
// matières, chiffres), son référencement (titre de la page, description,
// données structurées), la FAQ et le pied de page.
// Ajouter une matière (par exemple l'informatique) = ajouter une entrée avec
// ses classes et ses chiffres, puis relancer `node scripts/vitrine/instantanes.mjs`
// (site local lancé) pour que la version lue par Google suive.
// Chiffres de la base au 2026-11-27 (chapitres et exercices actifs).

import { coursMatieresEnTexte, coursPortee } from './vitrineCoursParticuliers.js'

// `niveau` = niveau_nom en base ; `note` = examen de fin d'année, affiché en petit.
const classe = (niveau, libelle, chapitres, exercices, extra = {}) => ({ niveau, libelle, chapitres, exercices, ...extra })

export const vitrineMatieres = [
  {
    cle: 'maths',
    nom: 'Mathématiques',
    nomCourt: 'maths',
    nomAvecArticle: 'les maths',
    // Portée écrite pour suivre le nom : « maths du CP à la Terminale… ».
    portee: 'du CP à la Terminale et en prépa MPSI',
    // Version courte (bandeau du haut de l'accueil).
    etendue: 'du CP à la prépa',
    icone: 'maths',
    ton: 'navy',
    cycles: [
      {
        cycle: 'Primaire',
        classes: [
          classe('CP', 'CP', 30, 270),
          classe('CE1', 'CE1', 32, 320),
          classe('CE2', 'CE2', 36, 324),
          classe('CM1', 'CM1', 21, 210),
          classe('CM2', 'CM2', 21, 210)
        ]
      },
      {
        cycle: 'Collège',
        classes: [
          classe('6ème', '6e', 26, 260),
          classe('5ème', '5e', 20, 200),
          classe('4ème', '4e', 18, 378),
          classe('3ème', '3e', 19, 389, { note: 'brevet' })
        ]
      },
      {
        cycle: 'Lycée',
        classes: [
          classe('2nde', 'Seconde', 16, 209),
          classe('1ère', 'Première', 14, 133),
          // Spécialité (21 chapitres) + maths expertes (8 chapitres).
          classe('Terminale', 'Terminale', 29, 320, { note: 'bac' })
        ]
      },
      {
        cycle: 'Prépa',
        classes: [classe('MPSI / MP2I', 'MPSI', 20, 240)]
      }
    ],
    programme: 'nombres et calcul, géométrie, grandeurs et mesures, fonctions, probabilités et statistiques, algorithmique.',
  },
  {
    cle: 'physique-chimie',
    nom: 'Physique-chimie',
    nomCourt: 'physique-chimie',
    nomAvecArticle: 'la physique-chimie',
    portee: 'de la 5e à la Terminale',
    etendue: 'de la 5e à la Terminale',
    icone: 'physique',
    ton: 'green',
    cycles: [
      {
        cycle: 'Collège',
        classes: [
          classe('5ème', '5e', 15, 150),
          classe('4ème', '4e', 15, 150),
          classe('3ème', '3e', 17, 204, { note: 'brevet' })
        ]
      },
      {
        cycle: 'Lycée',
        classes: [
          classe('2nde', 'Seconde', 18, 216),
          classe('1ère', 'Première', 21, 252),
          classe('Terminale', 'Terminale', 27, 324, { note: 'bac' })
        ]
      }
    ],
    programme: 'matière et transformations chimiques, mouvements et forces, énergie, électricité, lumière, son et ondes.',
  }
]

// ---------- Valeurs calculées à partir des matières ----------

// « maths », « maths et physique-chimie », « maths, physique-chimie et informatique ».
export const enListe = (mots) =>
  mots.length < 2 ? mots[0] || '' : `${mots.slice(0, -1).join(', ')} et ${mots[mots.length - 1]}`

const NBSP = ' '
const majuscule = (texte) => texte.charAt(0).toUpperCase() + texte.slice(1)
const classesDe = (matiere) => matiere.cycles.flatMap((cycle) => cycle.classes)
const somme = (liste, cle) => liste.reduce((total, item) => total + item[cle], 0)

// Nombres à la française (espace fine insécable) ; « 4 700 » pour 4 759.
export const nombre = (n) => n.toLocaleString('fr-FR')
const centaines = (n) => nombre(Math.floor(n / 100) * 100)

export const matieresEnTexte = enListe(vitrineMatieres.map((m) => m.nomCourt))
const matieresAvecPortee = enListe(vitrineMatieres.map((m) => `${m.nomCourt} (${m.portee})`))

export const chiffresMatiere = (matiere) => {
  const liste = classesDe(matiere)
  return {
    chapitres: nombre(somme(liste, 'chapitres')),
    exercices: `${centaines(somme(liste, 'exercices'))}+`,
    niveaux: majuscule(matiere.portee)
  }
}

const toutesLesClasses = vitrineMatieres.flatMap(classesDe)
const TOTAL_CHAPITRES = somme(toutesLesClasses, 'chapitres')
const TOTAL_EXERCICES = somme(toutesLesClasses, 'exercices')
const NOMBRE_CLASSES = new Set(toutesLesClasses.map((c) => c.libelle)).size

// ---------- Accueil ----------

export const vitrineStats = [
  { valeur: nombre(TOTAL_CHAPITRES), libelle: 'chapitres complets', detail: 'cours + fiche de synthèse' },
  { valeur: `${centaines(TOTAL_EXERCICES)}+`, libelle: 'exercices corrigés', detail: 'expliqués étape par étape' },
  { valeur: String(NOMBRE_CLASSES), libelle: 'classes couvertes', detail: 'du CP à la prépa' },
  { valeur: '5/5', libelle: 'sur Google', detail: 'avis d’élèves et de parents' }
]

export const vitrineHero = {
  // Première ligne du H1 : la recherche visée.
  eyebrow: `Cours de ${matieresEnTexte} en ligne`,
  titre: 'Tout devient',
  titreAccent: 'clair.',
  sousTitre:
    'Pour chaque chapitre du programme, un cours limpide, une fiche de synthèse et des exercices corrigés pas à pas. Tu avances à ton rythme, et tu sais toujours quoi faire ensuite.',
  ctaPrincipal: 'Créer mon compte gratuit',
  ctaSecondaire: 'Voir les tarifs',
  rassurance: ['Sans carte bancaire', 'Sans engagement', 'Ordinateur, tablette et mobile']
}

// Section des matières : un seul abonnement pour toutes, et un seul appel à l'action.
export const vitrineSectionMatieres = {
  kicker: 'Les matières',
  titre: vitrineMatieres.length > 1 ? 'Toutes les matières, un seul abonnement' : 'Tout le programme, un seul abonnement',
  texte: `Ton abonnement ouvre tous les chapitres de ta classe, ${enListe(vitrineMatieres.map((m) => `en ${m.nomCourt}`))}${NBSP}: cours, fiches de synthèse et exercices corrigés pas à pas.`,
  cta: 'Créer mon compte gratuit',
  ctaSecondaire: 'Voir les tarifs',
  rassurance: 'Aperçu gratuit de chaque chapitre, dans toutes les matières. Sans carte bancaire.'
}

// Titre et description de l'accueil (onglet du navigateur, résultats Google, partages).
// Description : 160 caractères au plus (contrôlé par scripts/vitrine/controle-accueil.mjs).
export const vitrineSeoAccueil = {
  titre: `Cours de ${matieresEnTexte} en ligne | OptiTAB`,
  description: `Cours, fiches et plus de ${centaines(TOTAL_EXERCICES)} exercices corrigés pas à pas en ${matieresEnTexte}, du CP à la Terminale. Essai gratuit, sans carte bancaire.`,
  organisation: `Cours en ligne de ${matieresAvecPortee} : cours, fiches de synthèse et exercices corrigés pas à pas, et cours particuliers.`
}

// Titre et description de la page Tarifs. « 3,99 € » = la formule la moins chère du
// catalogue (pass 1 jour au 2026-11-30) : à corriger ici si ce prix change.
export const vitrineSeoTarifs = {
  titre: `Tarifs : cours de ${matieresEnTexte} dès 3,99 € | OptiTAB`,
  description: `Un seul abonnement pour toute ta classe, ${enListe(vitrineMatieres.map((m) => `en ${m.nomCourt}`))} : cours, fiches et exercices corrigés pas à pas. Dès 3,99 €, sans engagement.`
}

// Titre et description de la page À propos.
export const vitrineSeoAbout = {
  titre: 'À propos d’OptiTAB : notre mission et notre méthode',
  description: `OptiTAB, plateforme française de cours de ${matieresEnTexte} en ligne : cours clairs, fiches et exercices corrigés pas à pas, écrits par des enseignants.`
}

// « Un chapitre OptiTAB, c'est… » : la méthode en quatre temps.
export const vitrineMethode = [
  {
    numero: '1',
    titre: 'Le cours',
    texte: 'L’essentiel du chapitre, expliqué simplement, avec des exemples, des figures et des schémas soignés.',
    icone: 'cours'
  },
  {
    numero: '2',
    titre: 'La fiche de synthèse',
    texte: 'Les définitions, propriétés, lois et méthodes à retenir, réunies sur une seule page.',
    icone: 'fiche'
  },
  {
    numero: '3',
    titre: 'Les exercices corrigés',
    texte: 'Du premier exercice d’application au sujet type contrôle, chaque correction est détaillée étape par étape.',
    icone: 'exercices'
  },
  {
    numero: '4',
    titre: 'La progression',
    texte: 'Tu vois ce qui est acquis, ce qui reste à revoir, et tu gagnes de l’XP à chaque exercice réussi.',
    icone: 'progression'
  }
]

// Échelle des formules (accueil et page Tarifs).
export const vitrineFormules = [
  {
    titre: 'Sans inscription',
    prix: 'Gratuit',
    texte: 'Cours et fiches de maths, exercices corrigés et formulaires en libre accès.'
  },
  {
    titre: 'Compte gratuit',
    prix: 'Gratuit',
    texte: 'Un aperçu de chaque chapitre (début du cours, un exercice corrigé) et le suivi de ta progression.'
  },
  {
    titre: 'Abonnement',
    prix: 'Dès 3,99 €',
    texte: 'Toute ta classe, dans toutes les matières : cours, fiches et tous les exercices corrigés.',
    miseEnAvant: true
  }
]

// ---------- Formules payantes (page Tarifs et accueil) ----------
// Les prix, les noms et le paiement viennent du serveur (/api/subscriptions/plans/,
// réglés dans l'administration) : un prix changé là-bas change partout.
// Ici, seulement le texte de chaque carte, retrouvé par la clé « mode:période:type »
// de la formule. Une formule absente de cette liste s'affiche quand même, avec les
// avantages saisis dans l'administration.
// Textes repris des avantages du catalogue le 2026-11-30 (hebdomadaire 4,99 €,
// mensuel 7,99 €, Accompagné 39 €, Suivi VIP 85 €, pass 1 jour 3,99 €, pass annuel 79,99 €).
const POINTS_CLASSE = [
  'Toute ta classe, dans toutes les matières',
  'Cours, fiches et exercices corrigés pas à pas',
  'Suivi de ta progression'
]

export const vitrineOffres = {
  // Formule mise en avant (« Recommandé »). Une seule ligne à changer pour en choisir une autre.
  // Pas de « Le plus populaire » : au 2026-11-30, c'était faux pour l'Accompagné (aucun abonné).
  recommandee: 'subscription:monthly:basic',
  textes: {
    'subscription:weekly:basic': {
      pourQui: 'Pour réviser un contrôle',
      points: POINTS_CLASSE
    },
    'subscription:monthly:basic': {
      pourQui: 'Pour progresser toute l’année',
      points: POINTS_CLASSE,
      // « soit environ 0,26 € par jour » (prix × 12 / 365)
      parJour: true
    },
    'subscription:monthly:accompagne': {
      pourQui: 'Avec un professeur qui répond à tes questions',
      inclut: 'Tout le contenu de ta classe, plus :',
      points: ['Questions illimitées à un professeur, par WhatsApp ou e‑mail', 'Aide à la correction de tes exercices']
    },
    'subscription:monthly:particuliers': {
      pourQui: 'Avec des cours particuliers chaque mois',
      inclut: 'Toute la formule Accompagné, plus :',
      points: ['2 séances de cours particulier par mois', 'Horaires choisis avec toi']
    },
    'one_time:daily:premium': {
      pourQui: 'Toute ta classe pendant 24 h, pour un contrôle demain'
    },
    'one_time:yearly:basic': {
      pourQui: 'Toute ta classe pendant 12 mois',
      // « soit 6,67 € par mois » (prix / 12)
      parMois: true
    }
  }
}

// « Inclus dans chaque formule » (page Tarifs).
export const vitrineInclus = [
  {
    icone: 'classe',
    titre: 'Toute ta classe, toutes les matières',
    texte: `Tous les chapitres du programme officiel, en ${matieresEnTexte} selon ta classe.`
  },
  {
    icone: 'cours',
    titre: 'Des cours complets',
    texte: 'L’essentiel de chaque chapitre, expliqué simplement, avec des exemples et des schémas.'
  },
  {
    icone: 'fiche',
    titre: 'Une fiche par chapitre',
    texte: 'Les définitions, propriétés et méthodes à retenir, pour réviser vite avant un contrôle.'
  },
  {
    icone: 'exercices',
    titre: `${centaines(TOTAL_EXERCICES)}+ exercices corrigés`,
    texte: 'Chaque correction est détaillée étape par étape, de l’application au sujet type contrôle.'
  },
  {
    icone: 'progression',
    titre: 'Ta progression',
    texte: 'Ce qui est acquis, ce qui reste à revoir, et de l’XP à chaque exercice réussi.'
  },
  {
    icone: 'ecrans',
    titre: 'Sur tous tes écrans',
    texte: 'Ordinateur, tablette et téléphone, directement dans le navigateur. Rien à installer.'
  }
]

// Les questions « Quelle formule choisir ? », « Est-ce que je peux essayer
// gratuitement ? », « Puis-je annuler à tout moment ? » et « Le paiement est-il
// sécurisé ? » sont reprises par la page Tarifs : garder leur intitulé.
export const vitrineFaq = [
  {
    question: 'Qu’est-ce que je trouve sur OptiTAB ?',
    answer: `Des cours en ligne de ${matieresAvecPortee}. Pour chaque chapitre du programme officiel : un cours, une fiche de synthèse et des exercices corrigés pas à pas. Un tableau de bord suit ta progression, et des outils de calcul sont intégrés.`
  },
  {
    question: 'L’abonnement comprend-il toutes les matières ?',
    answer: `Oui. Un abonnement ouvre tous les chapitres de ta classe, dans toutes les matières proposées pour cette classe : ${matieresAvecPortee}.`
  },
  {
    question: 'Est-ce que je peux essayer gratuitement ?',
    answer:
      'Oui. Crée ton compte gratuit : tu ouvres un aperçu de chaque chapitre, dans toutes les matières (le début du cours et un exercice corrigé), sans carte bancaire. Les cours et fiches de maths et les formulaires restent aussi en libre accès dans les ressources gratuites.'
  },
  {
    question: 'Quelle formule choisir ?',
    answer:
      'Le mensuel convient à la plupart des élèves : toute la classe, sans engagement. L’hebdomadaire et le pass 24 h dépannent avant un contrôle. Le pass annuel revient le moins cher sur toute l’année. La formule Accompagné ajoute des questions illimitées à un professeur, par WhatsApp ou e‑mail ; le Suivi VIP y ajoute deux séances de cours particulier par mois.'
  },
  {
    question: 'Puis-je annuler à tout moment ?',
    answer:
      'Oui, directement depuis Mon compte, rubrique Abonnement. Tu gardes l’accès jusqu’à la fin de la période déjà payée. Les pass sont des paiements uniques, sans renouvellement.'
  },
  {
    question: 'Le paiement est-il sécurisé ?',
    answer:
      'Oui. Le paiement passe par Stripe, leader du paiement en ligne. Aucune donnée de carte n’est stockée chez nous, et une facture t’est envoyée par e‑mail après chaque règlement.'
  },
  {
    question: 'OptiTAB fonctionne-t-il sur téléphone ?',
    answer:
      'Oui, sur ordinateur, tablette et smartphone, directement dans le navigateur. Il n’y a aucune application à installer.'
  },
  {
    question: 'Qui écrit les contenus ?',
    answer:
      'Des enseignants expérimentés, en suivant le programme officiel de l’Éducation nationale. Les contenus sont relus et enrichis chaque semaine.'
  },
  {
    question: 'Proposez-vous des cours particuliers ?',
    answer:
      `Oui : des cours particuliers en ligne en ${coursMatieresEnTexte}, ${coursPortee}, avec un professeur expérimenté.`,
    lien: { texte: 'Voir les cours particuliers et leurs tarifs', href: '/cours-particuliers' }
  },
  {
    question: 'Comment vous contacter ?',
    answer:
      'Par WhatsApp au 07 64 04 02 51 ou par e‑mail à contact@optitab.net, 7 jours sur 7. Nous répondons sous 24 heures.'
  }
]

// Questions de la page Tarifs (affichées et reprises dans ses données structurées) :
// quatre questions de l'accueil, au mot près, et trois propres aux tarifs.
const questionAccueil = (debut) => vitrineFaq.find((item) => item.question.startsWith(debut))

export const vitrineFaqTarifs = [
  questionAccueil('Quelle formule choisir'),
  {
    question: 'Quelle différence entre un abonnement et un pass ?',
    answer:
      'L’abonnement se renouvelle chaque semaine ou chaque mois, jusqu’à ce que tu l’arrêtes depuis ton compte. Le pass est un paiement unique, pour 24 heures ou pour 12 mois, sans renouvellement. Les deux ouvrent toute ta classe, dans toutes les matières.'
  },
  questionAccueil('Est-ce que je peux essayer'),
  {
    question: 'Un abonnement donne accès à quelle classe ?',
    answer: `À une classe, que tu choisis au moment du paiement : tous ses chapitres sont débloqués, dans toutes les matières (${matieresEnTexte} selon la classe), avec leurs cours, fiches et exercices corrigés. Pour une autre classe, il faut une autre souscription.`
  },
  questionAccueil('Puis-je annuler'),
  questionAccueil('Le paiement est-il sécurisé'),
  {
    question: 'Faut-il créer un compte avant de payer ?',
    answer:
      'Non. Si tu n’as pas encore de compte, il est créé automatiquement avec l’adresse e‑mail saisie sur la page de paiement.'
  }
].filter(Boolean)

export const vitrineContact = {
  email: 'contact@optitab.net',
  whatsapp: '33764040251',
  whatsappAffiche: '07 64 04 02 51',
  messageWhatsapp: 'Bonjour, j’ai une question sur OptiTAB !'
}

// Liens de l'en-tête (ordinateur) : uniquement de vraies pages, jamais des ancres
// de l'accueil. VIDE depuis le 30/11 (choix du propriétaire) : l'en-tête ne garde que
// « Se connecter » et « S'abonner », pour que l'action mise en avant soit l'abonnement.
// Les cours particuliers restent reliés par le pied de page, les tarifs et la FAQ.
export const vitrineAncres = []

export const vitrineFooter = {
  accroche: `La plateforme de cours en ligne en ${matieresEnTexte}, du CP à la Terminale : cours, fiches de synthèse et exercices corrigés pas à pas.`,
  colonnes: [
    {
      titre: 'Apprendre',
      liens: [
        { texte: 'Ressources gratuites', lien: '/ressources-gratuites/' },
        { texte: 'Maths 6e', lien: '/ressources-gratuites/maths/6e/' },
        { texte: 'Maths 3e (brevet)', lien: '/ressources-gratuites/maths/3e/' },
        { texte: 'Maths Terminale (bac)', lien: '/ressources-gratuites/maths/terminale/' },
        { texte: 'Formulaires de physique-chimie', lien: '/ressources-gratuites/physique-chimie/' }
      ]
    },
    {
      titre: 'OptiTAB',
      liens: [
        { texte: 'Tarifs', lien: '/tarifs' },
        { texte: 'Cours particuliers', lien: '/cours-particuliers' },
        { texte: 'Blog', lien: '/blog' },
        { texte: 'À propos', lien: '/about' },
        { texte: 'Contact', lien: '/contact' }
      ]
    }
  ],
  legal: [
    { texte: 'Mentions légales', lien: '/legal' },
    { texte: 'Confidentialité', lien: '/confidentialite' },
    { texte: 'Cookies', lien: '/cookies' },
    { texte: 'CGU', lien: '/cgu' },
    { texte: 'CGV', lien: '/cgv' }
  ]
}

export const GOOGLE_REVIEWS_URL =
  'https://www.google.com/search?sa=X&sca_esv=87839103094c6a77&rlz=1C1ONGR_frFR997FR997&tbm=lcl&sxsrf=AE3TifM8SPH5m33A0ZODqZcHY3n5nxpSQA:1762342450222&q=OptiTAB+Avis&rflfq=1&num=20&stick=H4sIAAAAAAAAAONgkxI2MzU1tzA3MTY3tDQxMDS3MDEw2MDI-IqRx7-gJDPE0UnBsSyzeBErChcASF6_gzgAAAA&rldimm=6557874371940178400&hl=fr-FR&ved=2ahUKEwiviN-d9dqQAxWDNPsDHWjSMyYQ9fQKegQIRxAF&biw=733&bih=696&dpr=1.56#lkt=LocalPoiReviews'
