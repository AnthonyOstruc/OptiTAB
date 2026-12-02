// Classes publiées dans les ressources gratuites : adresse, intitulés et textes
// propres à chaque classe (chaque page de classe a un texte unique).

export const CYCLES = [
  { cle: 'primaire', titre: 'École primaire', court: 'Primaire', resume: 'Compter, calculer, mesurer et se repérer : les bases solides, du CE1 au CM2.' },
  { cle: 'college', titre: 'Collège', court: 'Collège', resume: 'De la 6e au brevet : calcul, géométrie, fonctions et raisonnement.' },
  { cle: 'lycee', titre: 'Lycée', court: 'Lycée', resume: 'De la Seconde au bac : analyse, probabilités, géométrie et algorithmique.' }
]

export const CLASSES = [
  {
    nom: 'CE1', slug: 'ce1', court: 'CE1', long: 'CE1', cycle: 'primaire',
    accroche: 'Nombres jusqu’à 1 000, calcul posé, tables et premiers problèmes.',
    intro: 'Au CE1, on découvre les nombres jusqu’à 1 000, le calcul posé, les premières tables de multiplication et la résolution de petits problèmes. Les leçons sont courtes et illustrées, avec des exercices corrigés pas à pas.'
  },
  {
    nom: 'CE2', slug: 'ce2', court: 'CE2', long: 'CE2', cycle: 'primaire',
    accroche: 'Nombres jusqu’à 10 000, multiplication, monnaie, durées et géométrie.',
    intro: 'Au CE2, les nombres vont jusqu’à 10 000 : multiplication posée, premières divisions, monnaie, durées, longueurs et figures. Chaque leçon s’accompagne d’une fiche de révision et d’exercices corrigés.'
  },
  {
    nom: 'CM1', slug: 'cm1', court: 'CM1', long: 'CM1', cycle: 'primaire',
    accroche: 'Grands nombres, fractions, nombres décimaux et périmètres.',
    intro: 'Au CM1, on travaille les grands nombres, les premières fractions et les nombres décimaux, la division et les périmètres. Des leçons claires et des exercices corrigés pour progresser à son rythme.'
  },
  {
    nom: 'CM2', slug: 'cm2', court: 'CM2', long: 'CM2', cycle: 'primaire',
    accroche: 'Décimaux, fractions, proportionnalité, aires et préparation à la 6e.',
    intro: 'Au CM2, on consolide les décimaux et les fractions, on découvre la proportionnalité et les aires, et on prépare l’entrée en 6e. Cours illustrés, fiches et exercices corrigés pour chaque notion.'
  },
  {
    nom: '6ème', slug: '6e', court: '6e', long: 'sixième', cycle: 'college',
    accroche: 'Nombres décimaux, fractions, angles, symétrie et proportionnalité.',
    intro: 'En 6e, on consolide les nombres décimaux et les fractions, on découvre les angles, la symétrie axiale et la proportionnalité. Chaque chapitre suit le programme officiel avec un cours complet, une fiche de révision et des exercices corrigés.'
  },
  {
    nom: '5ème', slug: '5e', court: '5e', long: 'cinquième', cycle: 'college',
    accroche: 'Nombres relatifs, priorités de calcul, triangles et premiers calculs littéraux.',
    intro: 'En 5e, on découvre les nombres relatifs, les priorités de calcul et le calcul littéral, les triangles et les parallélogrammes. Cours, fiches et exercices corrigés pour chaque chapitre du programme.'
  },
  {
    nom: '4ème', slug: '4e', court: '4e', long: 'quatrième', cycle: 'college',
    accroche: 'Relatifs, puissances, théorème de Pythagore, équations et proportionnalité.',
    intro: 'En 4e, on calcule avec les relatifs, les fractions et les puissances, on démontre avec le théorème de Pythagore et on résout ses premières équations. Tout le programme, chapitre par chapitre, avec des exercices corrigés.'
  },
  {
    nom: '3ème', slug: '3e', court: '3e', long: 'troisième', cycle: 'college',
    accroche: 'Thalès, trigonométrie, fonctions, statistiques : tout pour réussir le brevet.',
    intro: 'En 3e, on prépare le brevet : calcul littéral, équations, théorème de Thalès, trigonométrie, fonctions et statistiques. Chaque chapitre propose un cours complet, une fiche pour réviser et des exercices corrigés pas à pas.'
  },
  {
    nom: '2nde', slug: 'seconde', court: 'Seconde', long: 'Seconde', cycle: 'lycee',
    accroche: 'Fonctions de référence, vecteurs, équations de droites, probabilités.',
    intro: 'En Seconde, on étudie les fonctions de référence, les vecteurs et les équations de droites, les statistiques et les probabilités, avec une première approche de l’algorithmique. Cours complets, fiches et exercices corrigés.'
  },
  {
    nom: '1ère', slug: 'premiere', court: 'Première', long: 'Première', cycle: 'lycee',
    accroche: 'Second degré, dérivation, suites, produit scalaire et probabilités (spécialité).',
    intro: 'En Première (spécialité mathématiques), on aborde le second degré, la dérivation, les suites, l’exponentielle, le produit scalaire et les probabilités conditionnelles. Chaque chapitre : un cours rigoureux, une fiche et des exercices corrigés.'
  },
  {
    nom: 'Terminale', slug: 'terminale', court: 'Terminale', long: 'Terminale', cycle: 'lycee',
    accroche: 'Limites, logarithme, intégrales, géométrie dans l’espace : tout le bac.',
    intro: 'En Terminale (spécialité mathématiques), on prépare le bac : suites et limites, continuité, logarithme, intégrales, géométrie dans l’espace, probabilités et algorithmique. Un cours complet, une fiche et des exercices corrigés par chapitre.'
  }
]

// Matière de chaque page : adresse (/ressources-gratuites/<slug>/<classe>/),
// mots du texte (« Cours de maths 3e », « Cours de physique-chimie 3e »).
export const MATIERES = {
  maths: { slug: 'maths', titre: 'Maths', texte: 'maths', programme: 'mathématiques', prof: 'Un prof de maths' },
  'physique-chimie': { slug: 'physique-chimie', titre: 'Physique-chimie', texte: 'physique-chimie', programme: 'physique-chimie', prof: 'Un prof de physique-chimie' }
}
for (const c of CLASSES) c.matiere = MATIERES.maths

export const CLASSE_PAR_NOM = new Map(CLASSES.map((c) => [c.nom, c]))

// Classes retirées du site (le CP, désactivé le 01/12/2026 : le site commence au
// CE1). Leurs chapitres ne sont plus publiés ; chaque ancienne adresse renvoie vers
// la page de la classe `redirection`, pour ne casser aucun lien déjà indexé.
export const CLASSES_RETIREES = [
  {
    nom: 'CP', slug: 'cp', court: 'CP', long: 'CP', cycle: 'primaire',
    accroche: 'Nombres jusqu’à 100, premières additions et soustractions, formes et mesures.',
    // Page de classe qui remplace ses anciennes adresses.
    redirection: 'ce1',
    intro: 'Au CP, votre enfant apprend à lire, écrire et comparer les nombres jusqu’à 100, à additionner et soustraire, à reconnaître les formes et à mesurer. Chaque chapitre propose une leçon illustrée, une fiche à relire et des exercices corrigés à faire ensemble.'
  }
]
for (const c of CLASSES_RETIREES) c.matiere = MATIERES.maths
export const CLASSE_RETIREE_PAR_NOM = new Map(CLASSES_RETIREES.map((c) => [c.nom, c]))

// Physique-chimie, de la 5e à la Terminale (programme de l'Éducation nationale).
// Mêmes adresses de classe que les maths, sous /ressources-gratuites/physique-chimie/.
export const CLASSES_PC = [
  {
    nom: '5ème', slug: '5e', court: '5e', long: 'cinquième', cycle: 'college',
    accroche: 'États de la matière, mélanges, circuits électriques, lumière et système solaire.',
    intro: 'En 5e, la physique-chimie commence par la matière : masse et volume, états et changements d’état, mélanges et dissolution. On découvre aussi les circuits électriques, la propagation de la lumière, les ombres et les phases de la Lune. Chaque chapitre propose un cours illustré, une fiche de révision et des exercices corrigés.'
  },
  {
    nom: '4ème', slug: '4e', court: '4e', long: 'quatrième', cycle: 'college',
    accroche: 'Molécules, combustions, vitesse, loi d’Ohm, son et lumière.',
    intro: 'En 4e, on passe aux atomes et aux molécules : composition de l’air, masse volumique, combustions et équations de réaction. On calcule une vitesse, on mesure intensité et tension, on découvre la loi d’Ohm, puis la propagation du son et de la lumière. Cours, fiches et exercices corrigés pour chaque chapitre.'
  },
  {
    nom: '3ème', slug: '3e', court: '3e', long: 'troisième', cycle: 'college',
    accroche: 'Atome, ions et pH, gravitation, énergie électrique : tout le programme du brevet.',
    intro: 'En 3e, on prépare l’épreuve de sciences du brevet : constituants de l’atome, ions et pH, acides et métaux, gravitation et poids, énergie cinétique et sécurité routière, puissance et énergie électriques, signaux sonores et lumineux. Un cours complet, une fiche et des exercices corrigés par chapitre.'
  },
  {
    nom: '2nde', slug: 'seconde', court: 'Seconde', long: 'Seconde', cycle: 'lycee',
    accroche: 'La mole, les solutions, le principe d’inertie, les sons, la lumière et les lentilles.',
    intro: 'En Seconde, la physique-chimie devient plus quantitative : modèle de l’atome, solutions aqueuses, quantité de matière (la mole), transformations physiques, chimiques et nucléaires. Côté physique : forces et principe d’inertie, sons, spectres lumineux, réfraction et lentilles minces, avec une première approche des incertitudes de mesure.'
  },
  {
    nom: '1ère', slug: 'premiere', court: 'Première', long: 'Première', cycle: 'lycee',
    accroche: 'Oxydoréduction, titrages, chimie organique, énergie mécanique, ondes et photons (spécialité).',
    intro: 'En Première (spécialité physique-chimie), on étudie l’avancement d’une réaction, les dosages et titrages, l’oxydoréduction, les schémas de Lewis et la chimie organique. En physique : champs et interactions, fluides au repos, travail et énergie mécanique, ondes mécaniques, lentilles, couleurs et photons. Chaque chapitre : un cours rigoureux, une fiche et des exercices corrigés.'
  },
  {
    nom: 'Terminale', slug: 'terminale', court: 'Terminale', long: 'Terminale', cycle: 'lycee',
    accroche: 'Acide-base, cinétique, lois de Newton, thermodynamique, ondes : tout le bac.',
    intro: 'En Terminale (spécialité physique-chimie), on prépare le bac : acides et bases, titrages, cinétique chimique, équilibres et piles, synthèse organique. En physique : deuxième loi de Newton et mouvements dans un champ, gaz parfait et thermodynamique, diffraction, interférences, effet Doppler, lunette astronomique et circuit RC. Un cours complet, une fiche et des exercices corrigés par chapitre.'
  }
]
for (const c of CLASSES_PC) c.matiere = MATIERES['physique-chimie']

export const CLASSE_PC_PAR_NOM = new Map(CLASSES_PC.map((c) => [c.nom, c]))
