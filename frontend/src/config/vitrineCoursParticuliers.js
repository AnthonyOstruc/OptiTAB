// Contenu de la page Cours particuliers (/cours-particuliers).
// La page n'affiche que ces listes : ajouter une matière ou un professeur = ajouter
// une entrée ici (puis relancer `node scripts/vitrine/instantanes.mjs`, site local lancé).

// Prix de départ affiché (« à partir de … € de l'heure »). Pas de grille de prix : le
// tarif est fixé selon l'élève et donné lors du premier échange (consigne du 30/11).
export const coursPrixDepart = 25

// Matières proposées en cours particuliers.
// `titre` : titre de la carte (attention à l'élision : « d’informatique ») ;
// `icone` : maths | physique | info | ingenierie ; `ton` : navy | green | orange | slate.
// N'ajouter une matière que lorsqu'elle est vraiment proposée.
export const coursMatieres = [
  {
    cle: 'maths',
    nom: 'Mathématiques',
    nomCourt: 'maths',
    titre: 'Cours particuliers de maths',
    icone: 'maths',
    ton: 'navy',
    texte: 'Comprendre le cours, acquérir les bons réflexes et réussir les contrôles, du collège à la prépa.',
    exemples: ['Remise à niveau', 'Brevet et bac', 'Maths expertes', 'Prépa et concours']
  },
  {
    cle: 'physique-chimie',
    nom: 'Physique-chimie',
    nomCourt: 'physique-chimie',
    titre: 'Cours particuliers de physique-chimie',
    icone: 'physique',
    ton: 'green',
    texte: 'Relier le cours aux exercices, maîtriser les méthodes et rédiger avec rigueur.',
    exemples: ['Méthode et exercices', 'Brevet et bac', 'Épreuve de spécialité', 'Prépa et concours']
  },
  {
    cle: 'informatique',
    nom: 'Informatique',
    nomCourt: 'informatique',
    titre: 'Cours particuliers d’informatique',
    icone: 'info',
    ton: 'orange',
    texte: 'Apprendre à programmer pas à pas et réussir les épreuves d’informatique.',
    exemples: ['Python', 'Java et JavaScript', 'VBA et Excel', 'Algorithmique', 'Programmation au lycée', 'Informatique de prépa']
  },
  {
    cle: 'ingenierie',
    nom: 'Ingénierie',
    nomCourt: 'ingénierie',
    titre: 'Cours particuliers d’ingénierie',
    icone: 'ingenierie',
    ton: 'slate',
    texte: 'Résistance des matériaux, Eurocodes, génie civil et mécanique : comprendre les méthodes de calcul et réussir ses études d’ingénieur.',
    exemples: ['Résistance des matériaux (RDM)', 'Eurocodes', 'Génie civil', 'Mécanique']
  }
]

// Le déroulement, dans l'ordre.
export const coursEtapes = [
  {
    titre: 'Vous nous contactez',
    texte: 'Par téléphone, sur WhatsApp ou avec le formulaire : la classe, la matière et ce qui bloque.'
  },
  {
    titre: 'Nous vous rappelons sous 24 h',
    texte: 'Un premier échange gratuit pour comprendre la situation et vous proposer un rythme et un tarif adaptés.'
  },
  {
    titre: 'Les cours commencent',
    texte: 'En visio, avec un professeur qui suit l’élève dans la durée, et des réponses à ses questions entre les séances.'
  }
]

// Professeurs : une carte par entrée. `liens` (profils vérifiables) est facultatif.
export const coursProfesseurs = [
  {
    id: 'anthony',
    nom: 'Anthony Tabet',
    role: 'Fondateur d’OptiTAB',
    photo: '/images/professeurs/anthony.jpg',
    matieres: ['Mathématiques', 'Physique-chimie', 'Informatique', 'Ingénierie'],
    niveaux: 'Du collège aux études d’ingénieur',
    bio: 'Titulaire d’un double diplôme d’ingénieur, ISAE-SUPAERO (aéronautique) et ESIB (génie civil), Anthony est ingénieur calcul de structures en bureau d’études. Il enseigne depuis plus de 15 ans et a accompagné plus de 300 élèves, de la remise à niveau aux études d’ingénieur.',
    reperes: ['15 ans d’enseignement', '300+ élèves accompagnés', 'Double diplôme d’ingénieur ISAE-SUPAERO et ESIB', 'Ingénieur calcul de structures en bureau d’études'],
    liens: [
      { texte: 'LinkedIn', url: 'https://www.linkedin.com/in/anthony-tabet-a34aa6192/' },
      { texte: 'Groupe Réussite', url: 'https://groupe-reussite.fr/cours-particuliers-cours-particuliers-niveaux-ligne-domicile-3452/' }
    ]
  }
]

// « maths, physique-chimie et informatique » : suit la liste des matières.
const enListe = (mots) => (mots.length < 2 ? mots[0] || '' : `${mots.slice(0, -1).join(', ')} et ${mots[mots.length - 1]}`)
export const coursMatieresEnTexte = enListe(coursMatieres.map((m) => m.nomCourt))
// Niveaux couverts, repris partout où l'on présente les cours particuliers.
export const coursPortee = 'du collège aux études supérieures'

// Titre de la page : court (Google en affiche environ 60 caractères) et indépendant de
// la liste des matières, qui figure dans la description et le grand titre de la page.
export const coursSeoTitre = 'Cours particuliers en ligne, du collège à l’ingénieur | OptiTAB'

// Description de la page pour Google et les partages.
export const coursSeoDescription = `Cours particuliers en ligne en ${coursMatieresEnTexte}, ${coursPortee}. Dès ${coursPrixDepart} €/h, premier échange gratuit.`

export const coursFaq = [
  {
    question: 'Combien coûte un cours particulier ?',
    answer: `À partir de ${coursPrixDepart} € de l’heure. Le tarif est fixé selon l’élève : sa classe, ses besoins et le rythme des séances. Il vous est donné lors du premier échange, gratuit et sans engagement ; un pack d’heures rend l’heure plus avantageuse.`
  },
  {
    question: 'Quelles matières et quels niveaux ?',
    answer: `${enListe(coursMatieres.map((m, i) => (i === 0 ? m.nom : m.nom.toLowerCase())))}, ${coursPortee} : prépa, université et écoles d’ingénieurs.`
  },
  {
    question: 'Comment se passe le premier échange ?',
    answer: 'Appelez-nous, écrivez-nous sur WhatsApp ou laissez votre numéro dans le formulaire : nous vous rappelons sous 24 heures pour faire le point sur la situation, les objectifs et le rythme. Cet échange est gratuit et sans engagement.'
  },
  {
    question: 'Comment se déroulent les cours ?',
    answer: 'En visio, en direct : le professeur reprend le cours là où ça bloque, fait travailler l’élève sur des exercices choisis pour lui et lui laisse un travail précis. Les horaires sont fixés ensemble, selon son emploi du temps.'
  },
  {
    question: 'Y a-t-il un engagement ?',
    answer: 'Non. Vous arrêtez quand vous le souhaitez. Le paiement est sécurisé, une facture vous est fournie, et une remise est possible pour les frères et sœurs.'
  }
]
