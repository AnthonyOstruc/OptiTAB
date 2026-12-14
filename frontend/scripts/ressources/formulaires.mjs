// Formulaires et tables de maths (ressources gratuites).
//
// Deux rubriques, même moteur :
//   - formulaires (contenu/formulaires/) : les formules à connaître par thème
//     (trigonométrie, dérivées, développements limités, aires…) ;
//   - tables (contenu/tables/) : les tableaux de référence à consulter ou
//     imprimer (multiplication, conversions, chiffres romains, loi normale…) ;
//   - maternelle (contenu/maternelle/) : une page par thème et par section,
//     activités illustrées du cahier OptiTAB avec leur réponse, conseils aux
//     parents et jeux (champs propres : section, activites) ;
//   - physique-chimie (contenu/physique-chimie/) : formules et fiches de
//     physique-chimie, avec leur propre section sur l'accueil des ressources.
//
// Chaque page est un dossier <rubrique>/<slug>/ :
//   formulaire.md        bloc d'informations en JSON entre « --- », puis le
//                        texte au format OptiTAB v1 (mêmes encadrés et tableaux
//                        que les fiches du site) ; « {Collège} », « {Lycée} » ou
//                        « {Supérieur} » à la fin d'un titre de partie = niveau ;
//   figures/figures.py   figures (style des livres), compilées par
//                        cours/format_v1/outils/figures_livre.py ;
//   figures/images/*.png figures produites, appelées par [IMAGE_n] dans
//                        l'ordre de la liste « figures » du bloc d'informations.
//
// Chaque page est complète (texte, formules en SVG + MathML, figures,
// sommaire, questions fréquentes, données structurées) et lisible par Google
// et les assistants d'IA sans JavaScript ; elle a aussi une version Markdown.
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { slugifier } from './catalogue.mjs'
import { RACINE, SITE, absolu, appelsAction, e, encartProf, filAriane, ligneAide } from './pages.mjs'
// Texte sur l'aperçu gratuit et matières du site : source unique (vitrineContent.js).
import { enListe, vitrineMatieres, vitrineSectionMatieres } from '../../src/config/vitrineContent.js'
import { contenuEnHtml, contenuEnMarkdown, latexEnTexte, texteBrut } from './rendu.mjs'
import { ORGANISATION, ariane } from './seo.mjs'
import { OUTILS, outilHtml, outilScript } from './outils.mjs'
import { MAX_TITRE } from './titres.mjs'
import { CLASSES, CLASSES_RETIREES, CYCLES } from './classes.mjs'
import { rendreAvecLiens } from './liens-formulaires.mjs'

// ---------- Rubriques ----------

export const RUBRIQUES = {
  // Poser les opérations : une page par opération, chaque méthode expliquée
  // étape par étape (figures calculées par contenu/operations/poser.py).
  operation: {
    dossier: 'operations',
    racine: `${RACINE}operations/`,
    court: 'Opérations posées',
    titre: 'Poser les opérations',
    kicker: 'Opération posée',
    lead: 'Addition, soustraction, multiplication et division posées : chaque méthode expliquée étape par étape, avec des schémas clairs, les erreurs à éviter et la vérification. À consulter ou imprimer.',
    accroche: 'Chaque opération posée expliquée étape par étape, avec les différentes méthodes.',
    titreSeo: 'Poser une addition, soustraction, multiplication, division',
    description: 'Comment poser une addition, une soustraction, une multiplication et une division : les méthodes expliquées étape par étape avec des schémas, gratuites.',
    typeRessource: ['Méthode', 'Fiche de révision'],
    autres: 'Les autres opérations posées',
    imprimer: 'Imprimer la méthode',
    lies: 'Revoir le cours et s’entraîner',
    article: 'La méthode',
    lieu: 'operation',
    libelleTexte: 'Méthode d’opération posée gratuite'
  },
  // Méthodes de calcul : une méthode pas à pas par page, avec en tête un
  // calculateur (champ « outil », voir outils.mjs).
  methode: {
    dossier: 'methodes',
    racine: `${RACINE}methodes/`,
    court: 'Méthodes de calcul',
    titre: 'Méthodes de calcul',
    kicker: 'Méthode de calcul',
    lead: 'Pourcentages, moyennes, durées, fractions, arrondis : chaque méthode expliquée pas à pas avec des exemples, et un calculateur gratuit pour vérifier vos résultats.',
    accroche: 'Chaque méthode expliquée pas à pas, avec un calculateur pour vérifier.',
    titreSeo: 'Méthodes de calcul et calculateurs gratuits : %, moyenne, durée',
    description: 'Méthodes de calcul expliquées pas à pas avec un calculateur gratuit : pourcentages, moyennes, durées, fractions, arrondis. Exemples et erreurs à éviter.',
    typeRessource: ['Méthode', 'Calculateur'],
    autres: 'Les autres méthodes de calcul',
    imprimer: 'Imprimer la méthode',
    lies: 'Revoir le cours et s’entraîner',
    article: 'La méthode',
    lieu: 'methode',
    libelleTexte: 'Méthode de calcul gratuite'
  },
  // Fiches à imprimer : une page par opération et par classe, avec des PDF
  // (fiches et corrigés) générés par contenu/fiches/generer_fiches.py.
  fiche: {
    dossier: 'fiches',
    racine: `${RACINE}fiches-a-imprimer/`,
    court: 'Fiches à imprimer',
    titre: 'Fiches de maths à imprimer',
    kicker: 'Fiche à imprimer',
    lead: 'Des fiches de calcul gratuites à imprimer en PDF, du CE1 à la 6e, avec un corrigé où chaque calcul est posé en entier : additions, soustractions, multiplications et divisions.',
    accroche: 'Des fiches de calcul en PDF, avec leur corrigé posé, du CE1 à la 6e.',
    titreSeo: 'Fiches de maths à imprimer (PDF) avec corrigé, du CE1 à la 6e',
    description: 'Fiches de maths gratuites à imprimer en PDF avec corrigé, du CE1 à la 6e : additions, soustractions, multiplications et divisions posées.',
    typeRessource: ['Fiche d’exercices', 'Exercices corrigés'],
    autres: 'Les autres fiches à imprimer',
    imprimer: 'Imprimer la page',
    lies: 'Revoir le cours',
    article: 'La fiche',
    lieu: 'fiche',
    libelleTexte: 'Fiche de maths gratuite à imprimer',
    sections: [
      ['ce1', 'CE1', '7 à 8 ans'],
      ['ce2', 'CE2', '8 à 9 ans'],
      ['cm1', 'CM1', '9 à 10 ans'],
      ['cm2', 'CM2', '10 à 11 ans'],
      ['6e', 'Sixième', '11 à 12 ans']
    ],
    bientot: ''
  },
  formulaire: {
    dossier: 'formulaires',
    racine: `${RACINE}formulaires/`,
    court: 'Formulaires',
    titre: 'Formulaires de maths',
    kicker: 'Formulaire de maths',
    lead: 'Toutes les formules à connaître, du collège au supérieur, à consulter ou imprimer.',
    accroche: 'Toutes les formules à connaître, à consulter ou imprimer.',
    titreSeo: 'Formulaires de maths gratuits : toutes les formules à connaître',
    description: 'Formulaires de maths gratuits : les formules à connaître réunies dans des tableaux clairs, avec schémas, du collège au supérieur. À consulter ou imprimer.',
    typeRessource: ['Formulaire', 'Fiche de révision'],
    autres: 'Les autres formulaires de maths',
    imprimer: 'Imprimer le formulaire',
    lies: 'Revoir le cours de ces formules',
    article: 'Le formulaire',
    lieu: 'formulaire',
  },
  table: {
    dossier: 'tables',
    racine: `${RACINE}tables/`,
    court: 'Tables',
    titre: 'Tables de maths',
    kicker: 'Table de maths',
    lead: 'Les tables et tableaux les plus utilisés : multiplication, conversions, chiffres romains, loi normale, nombres premiers… à consulter ou imprimer.',
    accroche: 'Les tableaux de référence les plus utilisés, à consulter ou imprimer.',
    titreSeo: 'Tables de maths : multiplication, conversions, loi normale',
    description: 'Tables de maths gratuites à consulter ou imprimer : table de multiplication, tableau de conversion, chiffres romains, loi normale, nombres premiers et plus.',
    typeRessource: ['Table de référence'],
    autres: 'Les autres tables de maths',
    imprimer: 'Imprimer la table',
    lies: 'Revoir le cours',
    article: 'La table',
    lieu: 'table',
  },
  // Maths en maternelle : une page par thème et par section (activités du
  // cahier OptiTAB, figures avec leur réponse, conseils aux parents, jeux).
  maternelle: {
    dossier: 'maternelle',
    racine: `${RACINE}maternelle/`,
    court: 'Maternelle',
    titre: 'Maths en maternelle',
    kicker: 'Maths en maternelle',
    lead: 'Des fiches de maths de maternelle gratuites, à faire à la maison ou à imprimer : activités illustrées de la petite à la grande section avec la bonne réponse, conseils pour les parents et jeux simples, conformes au programme de l’école maternelle.',
    accroche: 'Activités illustrées à faire avec votre enfant, avec la bonne réponse et des conseils.',
    titreSeo: 'Maths en maternelle : fiches et activités gratuites à imprimer',
    description: 'Fiches de maths de maternelle gratuites à imprimer : activités illustrées avec la bonne réponse, conseils aux parents et jeux, conformes au programme.',
    typeRessource: ['Activité', 'Fiche à imprimer'],
    autres: 'Les autres activités de maternelle',
    imprimer: 'Imprimer les activités',
    lies: 'Et ensuite, à l’école primaire',
    article: 'En maternelle',
    lieu: 'maternelle',
    // Particularités de la rubrique : pas de légende des niveaux (toute la page
    // est d'une seule section), « illustrations » plutôt que « schémas », pages
    // de la liste groupées par section, appel vers les maths du primaire (pas d'offre
    // d'abonnement ni de cours particuliers en maternelle).
    legende: false,
    libelleTexte: 'Fiche de maths de maternelle gratuite',
    motFigure: ['illustration', 'illustrations'],
    sections: [
      ['petite-section', 'Petite section', 'avant 4 ans'],
      ['moyenne-section', 'Moyenne section', 'à partir de 4 ans'],
      ['grande-section', 'Grande section', 'à partir de 5 ans']
    ],
    bientot: '',
    appel: 'primaire'
  }
}
// Physique-chimie : les formules à connaître, expliquées une à une, le tableau
// périodique et les unités du SI, en trois parties (champ « section » de chaque
// page). Les exercices corrigés de physique-chimie ont leur propre rubrique
// (RUBRIQUES.exercicesPC, demande du propriétaire du 11/12/2026 : ne pas les
// mêler aux formulaires, comme en maths).
RUBRIQUES.physique = {
  dossier: 'physique-chimie',
  racine: `${RACINE}physique-chimie/`,
  court: 'Physique-chimie',
  titre: 'Formules de physique-chimie',
  titreH1: 'Physique-chimie : formules et fiches gratuites',
  kicker: 'Physique-chimie',
  // Cours gratuits de physique-chimie retirés le 07/12/2026 : la rubrique garde les fiches de formules.
  lead: 'Les formules de physique-chimie à connaître, du collège à la prépa, expliquées une à une : le sens de chaque lettre et son unité, un exemple corrigé et le piège à éviter. Avec le tableau périodique interactif et les unités du SI.',
  accroche: 'Les formules à connaître, expliquées une à une avec leurs unités, un exemple corrigé et le piège à éviter.',
  titreSeo: 'Formules de physique-chimie expliquées : collège, lycée, prépa',
  description: 'Formules de physique-chimie expliquées du collège à la prépa : brevet, mécanique, électricité, chimie, tableau périodique interactif et unités SI. Gratuit.',
  typeRessource: ['Formulaire', 'Fiche de révision'],
  autres: 'Les autres fiches de physique-chimie',
  imprimer: 'Imprimer le formulaire',
  lies: 'Revoir le cours',
  article: 'Le formulaire',
  lieu: 'physique',
  libelleTexte: 'Formulaire de physique-chimie gratuit',
  appel: 'physique',
  accueil: 'section',
  sections: [
    ['physique-chimie', 'Formules de physique et de chimie', 'brevet et unités'],
    ['physique', 'Formules de physique', 'électricité et mécanique'],
    ['chimie', 'Formules de chimie', 'matière et réactions']
  ]
}
// Bac de maths : sujets complets au format de l'épreuve (session 2027), avec
// corrigé détaillé et barème. Texte produit par contenu/bac/<slug>/generer.py à
// partir du sujet de la notion 369 (chantier/terminale/369_sujets-type-bac).
RUBRIQUES.bac = {
  dossier: 'bac',
  racine: `${RACINE}bac/`,
  court: 'Bac de maths',
  titre: 'Sujets de bac de maths corrigés',
  kicker: 'Bac de maths',
  lead: 'Des sujets complets de bac de mathématiques (spécialité, Terminale), au format de l’épreuve : quatre exercices, barème sur 20, corrigé détaillé question par question avec la méthode, le calcul, le résultat et l’erreur fréquente à éviter.',
  accroche: 'Un sujet complet au format de l’épreuve, avec le corrigé détaillé et le barème.',
  titreSeo: 'Sujets de bac maths corrigés : spécialité Terminale',
  description: 'Sujets de bac de maths corrigés gratuits, spécialité Terminale : sujet complet au format de l’épreuve, barème sur 20 et corrigé détaillé question par question.',
  typeRessource: ['Sujet d’examen', 'Exercices corrigés'],
  autres: 'Les autres sujets de bac',
  imprimer: 'Imprimer le sujet',
  lies: 'Revoir le cours de Terminale',
  article: 'Le sujet',
  lieu: 'bac',
  libelleTexte: 'Sujet de bac de maths corrigé gratuit',
  voir: 'Voir le sujet corrigé',
  accueil: 'section'
}
// Exercices corrigés par thème (consigne du propriétaire du 07/12/2026) : des
// exercices écrits pour les ressources gratuites, indépendants de la plateforme,
// classés par classe (champ « section »). Dans le texte, chaque correction est
// entre [CORRECTION] et [FIN_CORRECTION] (repliée sous « Voir la correction
// détaillée », ouverte à l'impression) ; [ABONNEMENT] place l'encadré
// « s'entraîner plus » au milieu de la page.
RUBRIQUES.exercices = {
  dossier: 'exercices-corriges',
  racine: `${RACINE}exercices-corriges/`,
  court: 'Exercices corrigés',
  titre: 'Exercices corrigés de maths',
  kicker: 'Exercices corrigés',
  lead: 'Des exercices de maths corrigés pas à pas, classés par classe et par thème : méthode, étapes du calcul, erreur fréquente à éviter et schémas. Gratuits et sans inscription.',
  accroche: 'Des exercices par thème, avec une correction détaillée et des schémas.',
  titreSeo: 'Exercices corrigés de maths gratuits, par classe et par thème',
  description: 'Exercices de maths corrigés gratuits, classés par classe et par thème : méthode, étapes du calcul et erreur fréquente à éviter, avec schémas. Sans inscription.',
  typeRessource: ['Exercices corrigés', 'Exercice'],
  autres: 'Les autres exercices corrigés',
  // Pas de bouton « Imprimer » sur ces pages (demande du propriétaire du 07/12/2026).
  imprimer: '',
  lies: 'Revoir le cours',
  article: 'Les exercices',
  lieu: 'exercices',
  libelleTexte: 'Exercices de maths corrigés gratuits',
  voir: 'Voir les exercices',
  // Page d'exercices : ligne « abonnement » sous chaque correction, recherche d'une
  // méthode et choix de la classe sur la page de la rubrique.
  exercices: true,
  recherche: { exemple: 'Une méthode : factoriser, PGCD, angles…', prof: 'Un prof de maths' },
  // La classe est dans le titre et le fil d'Ariane : pas de légende « Niveau de chaque partie ».
  legende: false,
  sections: [
    ['terminale', 'Terminale', 'spécialité maths'],
    ['premiere', 'Première', 'spécialité maths'],
    ['seconde', 'Seconde', 'lycée'],
    ['3e', 'Troisième', 'brevet'],
    ['4e', 'Quatrième', 'collège'],
    ['5e', 'Cinquième', 'collège'],
    ['6e', 'Sixième', 'collège'],
    ['cm2', 'CM2', 'école primaire'],
    ['cm1', 'CM1', 'école primaire'],
    ['ce2', 'CE2', 'école primaire'],
    ['ce1', 'CE1', 'école primaire']
  ],
  bientot: ''
}
// Exercices corrigés de physique-chimie (demande du propriétaire du 11/12/2026) :
// même principe que les exercices de maths, dans leur propre rubrique, classés par
// classe ; les formulaires de physique-chimie restent dans RUBRIQUES.physique.
// Une page déplacée garde ses anciennes adresses (champ « anciennesAdresses »),
// qui renvoient vers la nouvelle (generer.mjs).
RUBRIQUES.exercicesPC = {
  dossier: 'exercices-corriges-physique-chimie',
  racine: `${RACINE}exercices-corriges-physique-chimie/`,
  court: 'Exercices de physique-chimie',
  titre: 'Exercices corrigés de physique-chimie',
  kicker: 'Exercices corrigés',
  lead: 'Des exercices de physique et de chimie corrigés pas à pas, classés par classe : la méthode, le calcul avec les unités, l’erreur fréquente à éviter et des schémas. Gratuits et sans inscription.',
  accroche: 'Des exercices de physique et de chimie, avec une correction détaillée et des schémas.',
  titreSeo: 'Exercices corrigés de physique-chimie gratuits, par classe',
  description: 'Exercices de physique-chimie corrigés gratuits, classés par classe, du collège à la prépa : méthode, calcul avec les unités, erreur fréquente et schémas.',
  typeRessource: ['Exercices corrigés', 'Exercice'],
  autres: 'Les autres exercices de physique-chimie',
  imprimer: '',
  lies: 'Revoir le cours',
  article: 'Les exercices',
  lieu: 'exercices_pc',
  libelleTexte: 'Exercices de physique-chimie corrigés gratuits',
  voir: 'Voir les exercices',
  appel: 'physique',
  exercices: true,
  recherche: { exemple: 'Une notion : loi d’Ohm, titrage…', prof: 'Un prof de physique-chimie' },
  legende: false,
  // Les classes de l'école seulement : le supérieur a ses rubriques (rubriqueSuperieur).
  sections: [
    ['terminale', 'Terminale', 'spécialité physique-chimie'],
    ['premiere', 'Première', 'spécialité physique-chimie'],
    ['seconde', 'Seconde', 'lycée'],
    ['3e', 'Troisième', 'brevet'],
    ['4e', 'Quatrième', 'collège'],
    ['5e', 'Cinquième', 'collège']
  ],
  bientot: ''
}
// Exercices corrigés du supérieur (demandes du propriétaire du 14/12/2026 : « les études
// supérieures dans des pages à part », « juste pour les exercices corrigés », « exercices
// corrigés de maths supérieur, un autre pour physique et un pour chimie ») : une rubrique par
// matière, à part des classes de l'école, pour la prépa, le BUT, le BTS et la licence. Le
// champ « section » d'une page est son thème (liste « sections » de la matière, à compléter
// avec la première page d'un nouveau thème). Une rubrique sans page n'a ni page ni carte sur
// l'accueil : elle apparaît d'elle-même avec sa première page. Les formulaires du supérieur
// restent dans leurs rubriques.
// coursSeulement : la plateforme n'a pas cette matière au niveau du supérieur (consigne du
// propriétaire du 14/12/2026 pour la physique et la chimie : « pour cours particuliers
// seulement ») ; ses pages ne proposent donc que les cours particuliers, jamais l'abonnement
// (ligne sous chaque correction, encadré du milieu, appel de fin de page).
function rubriqueSuperieur({ matiere, nom, appel, recherche, sections, coursSeulement = false }) {
  return {
    dossier: `exercices-corriges-${matiere}-superieur`,
    racine: `${RACINE}exercices-corriges-${matiere}-superieur/`,
    court: `${nom} du supérieur`,
    titre: `Exercices corrigés de ${matiere} du supérieur`,
    kicker: `${nom} du supérieur`,
    lead: `Des exercices de ${matiere} corrigés pas à pas pour la prépa, le BUT, le BTS et la licence, classés par thème : la méthode, les calculs détaillés, l’erreur fréquente à éviter et des schémas. Gratuits et sans inscription.`,
    accroche: `Des exercices de ${matiere} par thème, avec une correction détaillée et des schémas.`,
    titreSeo: `Exercices corrigés de ${matiere} du supérieur : prépa, BUT, BTS`,
    description: `Exercices de ${matiere} corrigés gratuits pour la prépa, le BUT, le BTS et la licence, classés par thème : méthode, étapes du calcul, erreur fréquente et schémas.`,
    typeRessource: ['Exercices corrigés', 'Exercice'],
    autres: `Les autres exercices de ${matiere} du supérieur`,
    imprimer: '',
    lies: 'Revoir le cours',
    article: 'Les exercices',
    lieu: `superieur_${matiere}`,
    libelleTexte: `Exercices de ${matiere} du supérieur corrigés gratuits`,
    voir: 'Voir les exercices',
    ...(appel ? { appel } : {}),
    exercices: true,
    recherche,
    // Puces de niveau (champ « cursus » des pages : MPSI, PCSI, L1…), les thèmes faisant les
    // sections de la page ; public affiché sur la carte de l'accueil ; examens cités par
    // l'appel au prof ; mots ajoutés à l'index de recherche ; pas de classe dans les
    // données structurées (les niveaux précis y sont).
    filtre: { tout: 'Tous les niveaux', groupe: 'Choisir le niveau' },
    public: 'prépa, BUT, BTS, licence',
    examens: 'les partiels ou les concours',
    motsIndex: `${matiere} supérieur prépa BUT BTS licence`,
    sectionsThemes: true,
    legende: false,
    sections,
    coursSeulement,
    bientot: ''
  }
}
RUBRIQUES.superieurMaths = rubriqueSuperieur({
  matiere: 'maths',
  nom: 'Maths',
  recherche: { exemple: 'Une notion : développements limités, matrices…', prof: 'Un prof de maths' },
  sections: [
    ['analyse', 'Analyse', 'prépa, licence'],
    ['algebre', 'Algèbre', 'prépa, licence'],
    ['probabilites', 'Probabilités et statistiques', 'prépa, BUT, licence']
  ]
})
RUBRIQUES.superieurPhysique = rubriqueSuperieur({
  matiere: 'physique',
  nom: 'Physique',
  appel: 'physique',
  coursSeulement: true,
  recherche: { exemple: 'Une notion : circuit RLC, thermodynamique…', prof: 'Un prof de physique-chimie' },
  sections: [
    ['mecanique', 'Mécanique', 'prépa, BUT, licence'],
    ['electricite', 'Électricité', 'prépa, BUT, BTS'],
    ['thermodynamique', 'Thermodynamique', 'prépa, BUT, licence'],
    ['optique-ondes', 'Optique et ondes', 'prépa, licence']
  ]
})
RUBRIQUES.superieurChimie = rubriqueSuperieur({
  matiere: 'chimie',
  nom: 'Chimie',
  appel: 'physique',
  coursSeulement: true,
  recherche: { exemple: 'Une notion : Nernst, pile, corrosion…', prof: 'Un prof de physique-chimie' },
  sections: [
    ['electrochimie', 'Électrochimie', 'BUT, BTS, prépa'],
    ['solutions', 'Chimie des solutions', 'prépa, BUT, BTS'],
    ['thermochimie', 'Thermochimie et cinétique', 'prépa, BUT, licence'],
    ['organique', 'Chimie organique', 'prépa, BUT, licence']
  ]
})

const rubrique = (f) => RUBRIQUES[f.categorie || 'formulaire']
// Page d'exercices corrigés, de maths ou de physique-chimie.
export const estExercice = (f) => rubrique(f).exercices === true

export const RACINE_FORMULAIRES = RUBRIQUES.formulaire.racine
export const urlFormulaire = (f) => `${rubrique(f).racine}${f.slug}/`
const urlFigure = (f, nom) => `${urlFormulaire(f)}${nom}.png`

// Niveaux (pastille à la fin d'un titre de partie, ordre d'affichage).
export const NIVEAUX = ['Maternelle', 'Primaire', 'Collège', 'Lycée', 'Supérieur']
// Niveaux précis des exercices du supérieur (champ « cursus » d'une page, obligatoire dans
// ces rubriques) : pastilles en tête de la page et sur sa carte, puces du filtre de la
// rubrique (comme les classes de l'école : demande du propriétaire du 14/12/2026, « le tag
// du niveau »), données structurées et index de recherche. Ordre d'affichage : prépa
// 1re année, prépa 2e année, licence, BUT, BTS.
export const CURSUS_SUPERIEUR = ['MPSI', 'PCSI', 'PTSI', 'MP2I', 'BCPST', 'MP', 'MPI', 'PC', 'PSI', 'PT', 'L1', 'L2', 'L3', 'BUT', 'BTS']
const pastillesCursus = (liste) => liste.map((c) => `<span class="fm-niveau fm-niveau--superieur">${e(c)}</span>`).join('')
const cleNiveau = (n) => slugifier(n, 20)

const ICONES = {
  fleche: '<path d="M5 12h14M13 6l6 6-6 6"/>',
  imprimer: '<path d="M6 9V3h12v6M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><path d="M6 14h12v7H6z"/>',
  cours: '<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5z"/><path d="M4 20.5A2.5 2.5 0 0 0 6.5 23H20v-5"/>',
  check: '<path d="m5 12 5 5L20 7"/>',
  tableau: '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 10h18M9 10v10"/>',
  crayon: '<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>',
  prof: '<path d="M22 10 12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 2 9 2 12 0v-5"/>'
}
const icone = (nom, cls = 'rg-ico') => `<svg class="${cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">${ICONES[nom]}</svg>`

const dateLongue = (iso) => new Date(`${iso}T12:00:00`).toLocaleDateString('fr-FR', { day: 'numeric', month: 'long', year: 'numeric' })
const pluriel = (n, un, plusieurs) => `${n} ${n > 1 ? plusieurs : un}`
// Typographie française : espace insécable avant ? ! : ; (jamais de signe seul en
// début de ligne), guillemets « » jamais seuls en bout de ligne, et espace fine insécable dans les milliers (« 1 000 » jamais coupé).
const typo = (texte) => String(texte).replace(/ ([?!:;])/g, ' $1').replace(/« /g, '«\u00A0').replace(/ »/g, '\u00A0»').replace(/(\d) (?=\d{3}\b)/g, '$1 ')

// Taille d'une image PNG (en-tête IHDR).
function taillePng(fichier) {
  const tete = Buffer.alloc(24)
  const fd = fs.openSync(fichier, 'r')
  fs.readSync(fd, tete, 0, 24, 0)
  fs.closeSync(fd)
  return { largeur: tete.readUInt32BE(16), hauteur: tete.readUInt32BE(20) }
}

// ---------- Lecture ----------

function lireFormulaire(dossier, catalogue, categorie) {
  const fichier = path.join(dossier, 'formulaire.md')
  const nom = path.basename(dossier)
  const source = fs.readFileSync(fichier, 'utf8').replace(/\r\n/g, '\n')
  const m = source.match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/)
  if (!m) throw new Error(`${categorie} ${nom} : bloc d'informations (--- … ---) introuvable`)
  const info = JSON.parse(m[1])
  // Exercices du supérieur : niveaux précis obligatoires, pris dans CURSUS_SUPERIEUR, dans son ordre.
  if (RUBRIQUES[categorie]?.sectionsThemes || info.cursus) {
    const c = info.cursus
    if (!RUBRIQUES[categorie]?.sectionsThemes) throw new Error(`${categorie} ${nom} : champ « cursus » réservé aux exercices du supérieur`)
    if (!Array.isArray(c) || !c.length || c.some((x) => !CURSUS_SUPERIEUR.includes(x)) || new Set(c).size !== c.length
      || c.some((x, i) => i && CURSUS_SUPERIEUR.indexOf(x) < CURSUS_SUPERIEUR.indexOf(c[i - 1]))) {
      throw new Error(`${categorie} ${nom} : « cursus » doit lister, dans cet ordre, des niveaux parmi ${CURSUS_SUPERIEUR.join(', ')}`)
    }
  }
  for (const champ of ['slug', 'titre', 'description', 'publie']) {
    if (!info[champ]) throw new Error(`${categorie} ${nom} : champ « ${champ} » manquant`)
  }
  if (info.slug !== nom) throw new Error(`${categorie} ${nom} : le slug (${info.slug}) doit être le nom du dossier`)
  const titreGoogle = info.titreSeo || info.titre
  if (titreGoogle.length > MAX_TITRE) throw new Error(`${categorie} ${nom} : titre pour Google trop long (${titreGoogle.length} > ${MAX_TITRE}) : « ${titreGoogle} »`)
  if (info.description.length > 160) throw new Error(`${categorie} ${nom} : description trop longue (${info.description.length} > 160)`)
  const contenu = m[2].trim()
  if (!contenu.startsWith('<!-- optitab:1 -->')) throw new Error(`${categorie} ${nom} : le texte doit commencer par <!-- optitab:1 -->`)

  // Figures : [IMAGE_n] = n-ième figure de la liste ; chacune doit exister et être appelée.
  const figures = (info.figures || []).map((fig, i) => {
    const png = path.join(dossier, 'figures', 'images', `${fig.nom}.png`)
    if (!fs.existsSync(png)) throw new Error(`${categorie} ${nom} : figure introuvable (${fig.nom}.png) — compiler figures/figures.py`)
    if (!fig.alt || fig.alt.length < 15) throw new Error(`${categorie} ${nom} : texte alternatif manquant pour ${fig.nom}`)
    const { largeur, hauteur } = taillePng(png)
    return { ...fig, position: i + 1, png, largeur: Math.round(largeur / 2), hauteur: Math.round(hauteur / 2) }
  })
  const appels = [...contenu.matchAll(/\[IMAGE_(\d+)\]/g)].map((x) => Number(x[1]))
  for (const n of appels) if (!figures[n - 1]) throw new Error(`${categorie} ${nom} : [IMAGE_${n}] sans figure`)
  // Seule exception : une figure « carte » (aperçu des cartes de la liste, au
  // même cadre pour toute la rubrique) n'est pas dans le texte.
  for (const fig of figures) if (!fig.carte && !appels.includes(fig.position)) throw new Error(`${categorie} ${nom} : figure ${fig.nom} jamais appelée`)
  if (info.vignette && !figures.some((fig) => fig.nom === info.vignette)) throw new Error(`${categorie} ${nom} : vignette ${info.vignette} introuvable dans les figures`)
  if (info.outil && !OUTILS[info.outil]) throw new Error(`${categorie} ${nom} : outil inconnu (${info.outil})`)
  for (const t of info.telechargements || []) {
    for (const url of [t.pdf, t.corrige].filter(Boolean)) {
      if (!fs.existsSync(path.join(PUBLIC, url))) throw new Error(`${categorie} ${nom} : PDF introuvable (${url}) — lancer contenu/fiches/generer_fiches.py`)
    }
  }
  if (!info.outil && /\[OUTIL\]/.test(contenu)) throw new Error(`${categorie} ${nom} : [OUTIL] sans champ « outil »`)

  // Chapitres liés « classe/chapitre » : ils doivent exister dans les ressources.
  const chapitres = (info.chapitresLies || [])
    // Lien vers une classe retirée du site (le CP depuis le 01/12/2026) : ignoré.
    .filter((cle) => !CLASSES_RETIREES.some((c) => c.slug === cle.split('/')[0]))
    .map((cle) => {
    const [classe, slug] = cle.split('/')
    const ch = catalogue.chapitres.find((c) => c.classe.slug === classe && c.slug === slug)
    if (!ch) throw new Error(`${categorie} ${nom} : chapitre lié inconnu (${cle})`)
    return ch
  })

  return {
    ...info,
    categorie,
    titreCourt: info.titreCourt || info.titre,
    modifie: info.modifie || info.publie,
    niveaux: info.niveaux || [],
    cursus: info.cursus || [],
    motsCles: info.motsCles || [],
    chapo: info.chapo ? typo(info.chapo) : '',
    resume: info.resume ? typo(info.resume) : '',
    faq: (info.faq || []).map(([q, r]) => [typo(q), typo(r)]),
    contenu,
    figures,
    chapitres
  }
}

// Lit une rubrique (contenu/formulaires ou contenu/tables).
export function lireFormulaires(dossier, catalogue, categorie = 'formulaire') {
  if (!fs.existsSync(dossier)) return []
  const liste = fs.readdirSync(dossier, { withFileTypes: true })
    .filter((d) => d.isDirectory() && fs.existsSync(path.join(dossier, d.name, 'formulaire.md')))
    // Aperçu d'une seule page de maternelle (RESSOURCES_MATERNELLE_SEULE=<slug>) : les autres
    // pages en cours de rédaction ne bloquent pas la génération. Sans la variable (production), rien ne change.
    .filter((d) => categorie !== 'maternelle' || !process.env.RESSOURCES_MATERNELLE_SEULE || d.name === process.env.RESSOURCES_MATERNELLE_SEULE)
    .map((d) => lireFormulaire(path.join(dossier, d.name), catalogue, categorie))
    .filter((f) => !f.brouillon)
  return liste.sort((a, b) => (a.ordre ?? 99) - (b.ordre ?? 99) || a.titre.localeCompare(b.titre, 'fr'))
}

// Figures à recopier à côté de la page : [chemin source, adresse publiée].
export const figuresAPublier = (f) => f.figures.map((fig) => [fig.png, urlFigure(f, fig.nom)])

// ---------- Rendu ----------

// Contenu → HTML (formules encore en LaTeX), titres de parties avec ancre et
// pastille de niveau, sommaire.
export function rendreFormulaire(f) {
  const images = f.figures.map((fig) => ({
    position: fig.position,
    image: absolu(urlFigure(f, fig.nom)),
    alt_text: fig.alt,
    width: fig.largeur,
    height: fig.hauteur
  }))
  let html = rendreAvecLiens(f.contenu, (source) => contenuEnHtml(source, images, 'cours'))
    // Figures servies par le site lui-même (adresse relative).
    .split(`src="${SITE}${RACINE}`).join(`src="${RACINE}`)
    // Tableaux dont la première colonne est un libellé en mots (« Carré de
    // côté c », « Produit »…) : libellé à gauche ; à deux colonnes (fm-t2),
    // le libellé passe au-dessus de sa formule sur téléphone. Les grands
    // tableaux de nombres (6 colonnes ou plus) passent en grille compacte
    // (fm-grille-n). Les autres restent tels quels.
    .replace(/<table class="otm-table">([\s\S]*?)<\/table>/g, (tout, interieur) => {
      const colonnes = (((interieur.match(/<thead><tr>([\s\S]*?)<\/tr><\/thead>/) || [])[1] || '').match(/<th\b/g) || []).length
      const premieres = [...interieur.matchAll(/<tr><td\b[^>]*>((?:(?!<\/td>)[\s\S])*)<\/td>/g)].map((m) => m[1].replace(/\$[^$]*\$/g, ''))
      const libelles = premieres.length && premieres.every((t) => /[a-zé]{3,}/i.test(t))
      if (colonnes >= 6) return `<table class="otm-table fm-grille-n${libelles ? ' fm-libelles' : ''}">${interieur}</table>`
      if (!libelles) {
        // Deux colonnes « symbole | explication en phrases » (alphabet grec…) :
        // la colonne de texte se lit mieux alignée à gauche.
        const dernieres = [...interieur.matchAll(/<td\b[^>]*>((?:(?!<\/td>)[\s\S])*)<\/td><\/tr>/g)]
          .map((m) => m[1].replace(/\$[^$]*\$/g, '').replace(/<[^>]+>/g, '').trim())
        const long = dernieres.length && dernieres.reduce((n, t) => n + t.length, 0) / dernieres.length > 40
        return colonnes === 2 && long ? `<table class="otm-table fm-texte">${interieur}</table>` : tout
      }
      return `<table class="otm-table ${colonnes === 2 ? 'fm-t2' : 'fm-libelles'}">${interieur}</table>`
    })

  const titres = []
  const vus = new Set()
  html = html.replace(/<h2\b([^>]*)>([\s\S]*?)<\/h2>/g, (tout, attributs, interieur) => {
    const num = texteBrut((interieur.match(/class="otm-h2-num"[^>]*>([\s\S]*?)<\/span>/) || [])[1] || '')
    let texteHtml = (interieur.match(/class="otm-h2-text"[^>]*>([\s\S]*?)<\/span>/) || [])[1] || interieur
    const niveau = (texteHtml.match(/\s*\{([^{}]+)\}\s*$/) || [])[1] || ''
    if (niveau && !NIVEAUX.includes(niveau)) throw new Error(`${f.categorie} ${f.slug} : niveau inconnu « ${niveau} » (${NIVEAUX.join(', ')})`)
    texteHtml = texteHtml.replace(/\s*\{[^{}]+\}\s*$/, '').trim()
    const texte = latexEnTexte(texteBrut(texteHtml))
    let id = slugifier(texte, 48)
    while (vus.has(id)) id += '-2'
    vus.add(id)
    titres.push({ id, num, texte, html: texteHtml, niveau })
    const pastille = niveau ? ` <span class="fm-niveau fm-niveau--${cleNiveau(niveau)}">${e(niveau)}</span>` : ''
    const nouveau = interieur.replace(/(class="otm-h2-text"[^>]*>)[\s\S]*?(<\/span>)/, `$1${texteHtml}${pastille}$2`)
    return `<h2${attributs} id="${id}">${nouveau}</h2>`
  })
  // Téléchargements (fiches PDF) : à la place de [TELECHARGEMENTS], ou en tête.
  if (f.telechargements?.length) {
    const bloc = blocTelechargements(f)
    const marque = /<p\b[^>]*>\s*\[TELECHARGEMENTS\]\s*<\/p>/
    html = marque.test(html) ? html.replace(marque, bloc) : `${bloc}\n${html}`
  }
  // Calculateur : à la place de [OUTIL], ou en tête du texte, suivi de la barre
  // « cours particulier, abonnement, contact » (le visiteur d'un outil lit rarement le bas de page).
  if (f.outil) {
    const bloc = outilHtml(f.outil) + apresOutil(f)
    const marque = /<p\b[^>]*>\s*\[OUTIL\]\s*<\/p>/
    html = marque.test(html) ? html.replace(marque, bloc) : `${bloc}\n${html}`
  }
  // Exercices corrigés : chaque correction, entre [CORRECTION] et [FIN_CORRECTION],
  // est repliée sous « Voir la correction détaillée » (le texte reste dans la page,
  // lisible par Google et les IA ; tout s'ouvre à l'impression).
  const debut = /<p\b[^>]*>\s*\[CORRECTION\]\s*<\/p>/g
  const fin = /<p\b[^>]*>\s*\[FIN_CORRECTION\]\s*<\/p>/g
  const nDebut = (html.match(debut) || []).length
  if (nDebut !== (html.match(fin) || []).length) throw new Error(`${f.categorie} ${f.slug} : [CORRECTION] et [FIN_CORRECTION] ne vont pas par paires`)
  if (/\[(?:FIN_)?CORRECTION\]/.test(html.replace(debut, '').replace(fin, ''))) throw new Error(`${f.categorie} ${f.slug} : [CORRECTION] doit être seul sur sa ligne, entre deux lignes vides`)
  // Sous chaque correction (exercices corrigés), une ligne courte vers l'abonnement.
  let rang = 0
  html = html
    .replace(debut, '<details class="rg-correction fm-correction"><summary><span>Voir la correction détaillée</span></summary><div class="rg-correction__body">')
    .replace(fin, () => `</div></details>${estExercice(f) ? ligneAbonnement(f, rang++) : ''}`)
  if (/\[ABONNEMENT\]/.test(html)) html = html.replace(/<p\b[^>]*>\s*\[ABONNEMENT\]\s*<\/p>/g, rubrique(f).coursSeulement ? encartCours(f) : encartAbonnement(f))
  return { html, titres }
}

// Ligne sous chaque correction : la phrase change d'un exercice à l'autre, et
// chaque bouton a son repère (ressources_exercices_exercice_3…) pour savoir
// quel exercice amène des abonnés. Aucun chiffre ni prix écrit en dur.
const MARQUE = '<span class="marque">OptiTAB</span>'
const PHRASES_ABONNEMENT = [
  `<strong>Tu as réussi ?</strong> Continue sur ${MARQUE} : d’autres exercices du même type, corrigés pas à pas, et des quiz notés.`,
  `<strong>Pas tout compris ?</strong> Sur ${MARQUE}, le cours complet du chapitre explique chaque méthode, avec des exercices pour t’entraîner.`,
  `<strong>Prépare ton prochain contrôle</strong> avec tous les exercices du chapitre corrigés pas à pas et le suivi de tes progrès sur ${MARQUE}.`,
  `<strong>Envie d’aller plus loin ?</strong> Sur ${MARQUE}, chaque chapitre a son cours complet, ses exercices corrigés et ses quiz notés.`
]
// Rubrique sans abonnement (coursSeulement) : la même ligne, vers les cours particuliers.
const PHRASES_COURS = [
  (prof) => `<strong>Tu as réussi ?</strong> Pour t’entraîner sur tes propres exercices de TD, ${prof} t’accompagne en cours particulier, en ligne.`,
  () => '<strong>Pas tout compris ?</strong> En cours particulier en ligne, un prof reprend la méthode avec toi, pas à pas, à ton rythme.',
  (prof) => `<strong>Un partiel ou un concours approche ?</strong> ${prof[0].toUpperCase()}${prof.slice(1)} t’aide à le préparer, en cours particulier en ligne.`,
  () => '<strong>Une étape te bloque ?</strong> Un prof te la réexplique avec d’autres exemples, en cours particulier en ligne.'
]
const profDe = (f) => rubrique(f).recherche.prof.replace(/^Un /, 'un ')
function ligneAbonnement(f, k) {
  const lieu = `ressources_${rubrique(f).lieu}_exercice_${k + 1}`
  if (rubrique(f).coursSeulement) {
    return `<aside class="fm-abo" aria-label="Cours particuliers"><p>${PHRASES_COURS[k % PHRASES_COURS.length](profDe(f))}</p><a class="rg-btn rg-btn--green rg-btn--sm" href="/cours-particuliers" data-cta-name="tutoring" data-cta-location="${lieu}">Réserver un cours ${icone('fleche')}</a></aside>`
  }
  return `<aside class="fm-abo" aria-label="S’entraîner plus"><p>${PHRASES_ABONNEMENT[k % PHRASES_ABONNEMENT.length]}</p><a class="rg-btn rg-btn--primary rg-btn--sm" href="/tarifs" data-cta-name="pricing" data-cta-location="${lieu}">Voir l’abonnement ${icone('fleche')}</a></aside>`
}

// Encadré « s'entraîner plus » au milieu d'une page d'exercices ([ABONNEMENT]) :
// ce que la plateforme ajoute, sans chiffre ni prix écrit en dur (source unique).
function encartAbonnement(f) {
  const lieu = `ressources_${rubrique(f).lieu}_milieu`
  return `<aside class="rg-encart rg-encart--abo" aria-label="S’entraîner plus">
  <span class="rg-encart__ico">${icone('cours')}</span>
  <div class="rg-encart__texte"><p class="rg-encart__titre">Tu veux t’entraîner plus ?</p><p>Sur la plateforme <span class="marque">OptiTAB</span> : le cours complet de chaque chapitre, tous les exercices corrigés pas à pas, des quiz notés et le suivi de tes progrès.</p></div>
  <a class="rg-btn rg-btn--primary rg-btn--sm" href="/tarifs" data-cta-name="pricing" data-cta-location="${lieu}">Découvrir l’abonnement ${icone('fleche')}</a>
</aside>`
}

// Encadré du milieu d'une page d'une rubrique sans abonnement (coursSeulement).
function encartCours(f) {
  return encartProf({
    titre: 'Un exercice te bloque\u00a0?',
    texte: `${rubrique(f).recherche.prof} le reprend avec toi, pas à pas, en cours particulier en ligne, et t’aide sur tes exercices de TD et pour préparer ${rubrique(f).examens}.`,
    lieu: `ressources_${rubrique(f).lieu}_milieu`
  })
}

// ---------- Morceaux de page ----------

function pastilles(niveaux) {
  return niveaux.map((n) => `<span class="fm-niveau fm-niveau--${cleNiveau(n)}">${e(n)}</span>`).join('')
}

function sommaire(f, titres) {
  return `<aside class="rg-toc fm-toc" aria-label="Sommaire">
    <details class="rg-toc__box" open><summary>Sommaire</summary><ol>${titres.map((t) => `<li><a href="#${t.id}"><span class="rg-toc__num">${e(t.num)}</span><span>${t.html}</span></a></li>`).join('')}${f.faq.length ? '<li><a href="#questions-frequentes"><span class="rg-toc__num">?</span><span>Questions fréquentes</span></a></li>' : ''}</ol></details>
  </aside>`
}

const PUBLIC = fileURLToPath(new URL('../../public/', import.meta.url))
const taille = (url) => {
  const o = fs.statSync(path.join(PUBLIC, url)).size
  return o < 1024 * 1024 ? `${Math.max(1, Math.round(o / 1024))} Ko` : `${(o / 1024 / 1024).toFixed(1).replace('.', ',')} Mo`
}

// Boutons de téléchargement des fiches PDF et de leurs corrigés.
function blocTelechargements(f) {
  return `<section class="fm-pdf" aria-label="Télécharger les fiches">
  ${f.telechargements.map((t) => `<div class="fm-pdf__ligne">
    <p class="fm-pdf__titre">${e(t.titre)}</p>
    <div class="fm-pdf__boutons">
      <a class="rg-btn rg-btn--primary fm-pdf__btn" href="${t.pdf}" download data-cta-name="fiche_pdf" data-cta-location="ressources_${rubrique(f).lieu}">${icone('imprimer')} ${e(t.libelle || 'Fiche')} (PDF, ${taille(t.pdf)})</a>
      ${t.corrige ? `<a class="rg-btn rg-btn--ghost fm-pdf__btn" href="${t.corrige}" download data-cta-name="corrige_pdf" data-cta-location="ressources_${rubrique(f).lieu}">${icone('check')} Corrigé (PDF, ${taille(t.corrige)})</a>` : ''}
    </div>
  </div>`).join('\n  ')}
</section>`
}

// « À voir aussi » : pages proches des autres rubriques (champ « liees »,
// clés « dossier/slug », par exemple « tables/pourcentages-evolution »).
// Évite que deux pages se fassent concurrence : chacune renvoie vers l'autre.
function pagesLiees(f, formulaires) {
  const liees = (f.liees || []).map((cle) => {
    const x = formulaires.find((p) => `${RUBRIQUES[p.categorie].dossier}/${p.slug}` === cle)
    if (!x) throw new Error(`${f.categorie} ${f.slug} : page liée inconnue (${cle})`)
    return x
  })
  if (!liees.length) return ''
  return `<section class="rg-next fm-lies" aria-labelledby="fm-voir-titre">
      <h2 class="rg-next__title" id="fm-voir-titre">${icone('tableau')} À voir aussi</h2>
      <div class="rg-next__grid">
        ${liees.map((x) => `<a class="rg-next__card" href="${urlFormulaire(x)}">${icone('tableau')}<span><strong>${e(typo(x.titre))}</strong><small>${e(RUBRIQUES[x.categorie].titre)}${x.resume ? ` · ${e(x.resume)}` : ''}</small></span></a>`).join('\n        ')}
      </div>
    </section>`
}

// Pages qui travaillent les mêmes chapitres (champ chapitresLies) : sur un formulaire,
// une table, une méthode… les exercices corrigés à faire ; sur une page d'exercices,
// les formulaires et méthodes à revoir. Les plus proches d'abord (le plus de chapitres
// en commun), quatre au plus, sans répéter « À voir aussi ». Les cours de maths gratuits
// vers lesquels ce bloc renvoyait sont retirés depuis le 07/12/2026.
export function pagesParChapitre(f, pages, max = 4) {
  if (!f.chapitres.length) return []
  const exercices = estExercice(f)
  const cles = new Set(f.chapitres.map((ch) => `${ch.classe.slug}/${ch.slug}`))
  const dejaLiees = new Set(f.liees || [])
  return pages
    .filter((x) => x !== f && estExercice(x) !== exercices && !dejaLiees.has(`${RUBRIQUES[x.categorie].dossier}/${x.slug}`))
    .map((x) => ({ x, n: x.chapitres.filter((ch) => cles.has(`${ch.classe.slug}/${ch.slug}`)).length }))
    .filter(({ n }) => n > 0)
    .sort((a, b) => b.n - a.n || (a.x.ordre ?? 99) - (b.x.ordre ?? 99) || a.x.titre.localeCompare(b.x.titre, 'fr'))
    .slice(0, max)
    .map(({ x }) => x)
}

function chapitresLies(f, pages) {
  const liste = pagesParChapitre(f, pages)
  if (!liste.length) return ''
  const titre = estExercice(f) ? 'Revoir les formules et les méthodes' : 'S’entraîner : exercices corrigés'
  return `<section class="rg-next fm-lies" aria-labelledby="fm-lies-titre">
      <h2 class="rg-next__title" id="fm-lies-titre">${icone('check')} ${titre}</h2>
      <div class="rg-next__grid">
        ${liste.map((x) => `<a class="rg-next__card" href="${urlFormulaire(x)}">${icone(estExercice(x) ? 'crayon' : 'tableau')}<span><strong>${e(typo(x.titre))}</strong><small>${e(RUBRIQUES[x.categorie].titre)}${x.resume ? ` · ${e(x.resume)}` : ''}</small></span></a>`).join('\n        ')}
      </div>
    </section>`
}

function blocFaq(f) {
  if (!f.faq.length) return ''
  return `<section class="rg-faq fm-faq" aria-labelledby="questions-frequentes">
    <h2 id="questions-frequentes">Questions fréquentes</h2>
    ${f.faq.map(([q, r]) => `<details class="rg-faq__item"><summary>${e(q)}</summary><p>${e(r)}</p></details>`).join('\n    ')}
  </section>`
}

// Carte épurée : un aperçu (la figure « vignette »), le titre tel qu'on le
// cherche sur Google, une ligne de mots-clés.
// filtre : carte de la liste des exercices corrigés, repérée par le filtre
// (data-ex) ; la ligne .ex-trouve annonce l'exercice qui correspond à la recherche.
function carte(f, niveauTitre = 3, filtre = false) {
  const fig = f.figures.find((x) => x.nom === f.vignette) || f.figures[0]
  return `<a class="fm-card" href="${urlFormulaire(f)}"${filtre ? ` data-ex="${e(f.slug)}"` : ''}>
      ${fig ? `<span class="fm-card__visuel"><img src="${urlFigure(f, fig.nom)}" alt="${e(`${f.titre} : ${fig.alt}`)}" width="${fig.largeur}" height="${fig.hauteur}" loading="lazy" decoding="async"></span>` : ''}
      <span class="fm-card__corps">
        <h${niveauTitre} class="fm-card__titre">${e(typo(f.titre))}</h${niveauTitre}>
        ${f.resume ? `<span class="fm-card__resume">${e(f.resume)}</span>` : ''}${f.cursus?.length ? `\n        <span class="fm-card__niveaux">${pastillesCursus(f.cursus)}</span>` : ''}${filtre ? '\n        <span class="ex-trouve" hidden></span>' : ''}
      </span>
    </a>`
}

// ---------- Exercices corrigés : filtre par classe et recherche d'une méthode ----------
// Le script (filtre-exercices.js) cherche dans un index écrit dans la page : pour
// chaque page, sa classe, ses mots et ses exercices (ancre, titre, mots). Rien
// trouvé : un prof peut l'expliquer en cours particulier (consigne du 07/12/2026).
const SCRIPT_FILTRE = fs.readFileSync(new URL('./filtre-exercices.js', import.meta.url), 'utf8')
// Mots de la classe ajoutés à l'index (le script ramène « 3ème », « troisième »… à « 3e »).
const MOTS_CLASSE = { superieur: 'supérieur prépa BUT BTS licence', terminale: 'terminale', premiere: '1re', seconde: '2de', '3e': '3e brevet', '4e': '4e', '5e': '5e', '6e': '6e' }
// Abréviations courantes, ajoutées quand la page contient la notion en toutes lettres.
const SYNONYMES = [['plus grand diviseur commun', 'pgcd'], ['plus petit multiple commun', 'ppcm']]
const sansAccents = (t) => t.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase()

function avecSynonymes(t) {
  const n = sansAccents(t)
  return [t, ...SYNONYMES.filter(([long, court]) => n.includes(long) && !n.includes(court)).map(([, court]) => court)].join(' ')
}

export function indexExercices(liste, titresParPage) {
  return liste.map((f) => {
    const ids = (titresParPage.get(`${f.categorie}/${f.slug}`) || []).filter((t) => /^Exercice\b/.test(t.texte))
    // Un bloc par exercice (titre « Exercice n : », précédé ou non d'un numéro de partie
    // en chiffres romains), arrêté à la partie suivante (« À retenir »…).
    const blocs = f.contenu.split(/^## (?:[IVXLC]+\. )?(?=Exercice \d+ :)/m).slice(1).map((b) => b.split(/^## /m)[0])
    if (!blocs.length || ids.length !== blocs.length) throw new Error(`exercices ${f.slug} : ${blocs.length} exercice(s) dans le texte, ${ids.length} titre(s) avec ancre`)
    // Mots de la classe (ou du thème et des niveaux précis), et ceux de la rubrique (exercices du supérieur).
    const classe = [MOTS_CLASSE[f.section] || f.section, ...(f.cursus || []), rubrique(f).motsIndex].filter(Boolean).join(' ')
    const exos = blocs.map((b, i) => {
      const etiquette = (b.match(/^\*([^*\n]+)\*$/m) || [])[1] || ''
      const questions = [...b.matchAll(/^#### (.+)$/gm)].map((m) => latexEnTexte(m[1].replace(/^Question \d+\s*:\s*/, '')))
      // [ancre, titre, autres mots] : le script cherche dans le titre et les autres mots.
      return [ids[i].id, ids[i].texte, avecSynonymes([etiquette, ...questions].join(' '))]
    })
    // Mots de la page seule : le script y ajoute ceux de ses exercices (rien d'écrit deux fois).
    const k = avecSynonymes([f.titre, f.titreCourt, f.resume, f.theme, f.chapo, ...f.motsCles, ...f.faq.map(([q]) => q), classe].join(' '))
    // Classe de la page ; exercices du supérieur : la liste de ses niveaux (une page sert à plusieurs).
    return { slug: f.slug, s: rubrique(f).sectionsThemes ? f.cursus : f.section, c: classe, k, x: exos }
  })
}

function blocFiltreExercices(liste, r, titresParPage) {
  // Puces de classe ; exercices du supérieur : puces de niveau (ceux qui ont des pages).
  const classes = r.sectionsThemes
    ? CURSUS_SUPERIEUR.filter((c) => liste.some((f) => f.cursus.includes(c))).map((c) => [c, c])
    : r.sections.filter(([cle]) => liste.some((f) => f.section === cle))
  const court = (cle, titre) => (/^\d/.test(cle) ? cle : titre)
  const index = JSON.stringify(indexExercices(liste, titresParPage)).replace(/</g, '\\u003c')
  const filtre = r.filtre || { tout: 'Toutes les classes', groupe: 'Choisir la classe' }
  return `<div class="ex-filtre" data-ex-filtre data-prof="${e(r.recherche.prof)}" hidden>
    <label class="rg-search__box ex-filtre__champ">
      <span class="rg-visually-hidden">Chercher une méthode ou une notion dans les exercices corrigés</span>
      <svg class="rg-ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="11" cy="11" r="7"></circle><path d="m20 20-3.5-3.5"></path></svg>
      <input type="search" placeholder="${e(r.recherche.exemple)}" autocomplete="off" enterkeyhint="search" maxlength="80">
    </label>
    <div class="ex-filtre__classes" role="group" aria-label="${e(filtre.groupe)}">
      <button type="button" class="ex-puce" data-classe="" data-nom="${e(filtre.tout.toLowerCase())}" aria-pressed="true">${e(filtre.tout)}</button>
      ${classes.map(([cle, titre]) => `<button type="button" class="ex-puce" data-classe="${e(cle)}" data-nom="${e(court(cle, titre))}" aria-pressed="false">${e(court(cle, titre))}</button>`).join('\n      ')}
    </div>
    <p class="ex-filtre__etat" data-ex-etat role="status"></p>
  </div>
  <div class="ex-vide" data-ex-vide hidden>
    <span class="ex-vide__ico">${icone('prof')}</span>
    <div class="ex-vide__corps">
      <p class="ex-vide__titre">Pas encore d’exercice corrigé sur <span data-ex-terme></span></p>
      <p class="ex-vide__texte">${e(r.recherche.prof)} peut te l’expliquer en cours particulier, en ligne : la méthode pas à pas, avec des exemples de ta classe.</p>
      <div class="ex-vide__actions">
        <a class="rg-btn rg-btn--green rg-btn--sm" href="/cours-particuliers" data-cta-name="tutoring" data-cta-location="ressources_${r.lieu}_recherche">Réserver un cours particulier ${icone('fleche')}</a>
        <button type="button" class="rg-btn rg-btn--ghost rg-btn--sm" data-ex-tout="tout">Voir tous les exercices</button>
      </div>
    </div>
  </div>
  <script type="application/json" id="ex-index">${index}</script>
  <script>${SCRIPT_FILTRE}</script>`
}

// Grande carte d'une rubrique qui n'a encore qu'une page (accueil des ressources).
function vedette(f) {
  const fig = f.figures.find((x) => x.nom === f.vignette) || f.figures[0]
  return `<a class="fm-vedette" href="${urlFormulaire(f)}">
      ${fig ? `<span class="fm-vedette__visuel"><img src="${urlFigure(f, fig.nom)}" alt="" width="${fig.largeur}" height="${fig.hauteur}" loading="lazy" decoding="async"></span>` : ''}
      <span class="fm-vedette__corps">
        <span class="fm-vedette__kicker">${e([...f.niveaux, f.theme].filter(Boolean).join(' · '))}</span>
        <h3 class="fm-vedette__titre">${e(typo(f.titre))}</h3>
        ${f.chapo ? `<span class="fm-vedette__texte">${e(f.chapo)}</span>` : ''}
        ${f.resume ? `<span class="fm-vedette__resume">${e(f.resume)}</span>` : ''}
        <span class="fm-vedette__lien">${e(rubrique(f).voir || 'Voir le formulaire')} ${icone('fleche')}</span>
      </span>
    </a>`
}

function autresFormulaires(f, formulaires) {
  // Les trois pages les plus proches de la même rubrique (ordre) : une rangée.
  const rang = (x) => Math.abs((x.ordre ?? 99) - (f.ordre ?? 99))
  const autres = formulaires.filter((x) => x.slug !== f.slug && x.categorie === f.categorie)
    .sort((a, b) => rang(a) - rang(b) || (a.ordre ?? 99) - (b.ordre ?? 99)).slice(0, 3)
  if (!autres.length) return ''
  return `<section class="fm-autres" aria-labelledby="fm-autres-titre">
    <h2 id="fm-autres-titre">${rubrique(f).autres}</h2>
    <div class="fm-grille">${autres.map((x) => carte(x)).join('')}</div>
  </section>`
}

const etapesRubrique = (r) => [['Accueil', '/'], ['Ressources gratuites', RACINE], [r.court, r.racine]]
const etapes = (f) => [...etapesRubrique(rubrique(f)), [f.titreCourt, urlFormulaire(f)]]

// ---------- Pages ----------

// Barre sous un outil interactif : cours particulier (pas pour une page de
// primaire seulement : pas de cours particuliers au primaire), abonnement (maths et
// physique-chimie), contact.
function apresOutil(f) {
  const r = rubrique(f)
  const physique = r.appel === 'physique'
  const primaire = f.niveaux.length > 0 && f.niveaux.every((n) => n === 'Primaire')
  const lieu = `ressources_${r.lieu}_outil`
  const texte = primaire
    ? '<strong>Pour aller plus loin</strong> : les cours, les fiches et les exercices corrigés de toute la classe, avec l’abonnement.'
    : `<strong>Un exercice te bloque ?</strong> Un prof de ${physique ? 'physique-chimie' : 'maths'} te l’explique en cours particulier, en ligne.`
  const boutons = [
    primaire ? '' : `<a class="rg-btn rg-btn--green rg-btn--sm" href="/cours-particuliers" data-cta-name="tutoring" data-cta-location="${lieu}">Réserver un cours ${icone('fleche')}</a>`,
    r.coursSeulement ? '' : `<a class="rg-btn rg-btn--ghost rg-btn--sm" href="/tarifs" data-cta-name="pricing" data-cta-location="${lieu}">Découvrir l’abonnement</a>`,
    `<a class="rg-suite__contact" href="/contact" data-cta-name="contact" data-cta-location="${lieu}">Nous contacter</a>`
  ].filter(Boolean).join('\n    ')
  return `\n<aside class="rg-suite" aria-label="Aller plus loin">
  <p class="rg-suite__texte">${texte.replace(' ?', ' ?').replace(' :', ' :')}</p>
  <div class="rg-suite__actions">
    ${boutons}
  </div>
</aside>`
}

// Ligne « contact » sous les appels de fin de page.
function ligneContact(lieu, vous = false) {
  return `\n<p class="rg-ctas__contact">Une question${vous ? '' : ' sur les cours'} ? <a href="/contact" data-cta-name="contact" data-cta-location="${lieu}">${vous ? 'Écrivez-nous' : 'Écris-nous'}</a>.</p>`
}

// Appel de fin de page : l'offre du site (abonnement et cours particuliers), ou
// (maternelle) les maths de l'école primaire sur la plateforme. La physique-chimie est incluse dans l'abonnement.
function appelFinal(r, lieu) {
  if (r.coursSeulement) {
    return `<section class="rg-ctas rg-ctas--seul" aria-label="Aller plus loin">
  <div class="rg-cta rg-cta--prof">
    <p class="rg-cta__kicker">${icone('prof')} Cours particuliers</p>
    <h2 class="rg-cta__title">${e(r.recherche.prof)}, en ligne</h2>
    <p>Des séances individuelles à distance pour comprendre le cours, refaire tes exercices de TD et préparer ${r.examens}, avec un professeur expérimenté.</p>
    <a class="rg-btn rg-btn--green" href="/cours-particuliers" data-cta-name="tutoring" data-cta-location="${lieu}">Réserver un cours particulier ${icone('fleche')}</a>
  </div>
</section>${ligneContact(lieu)}`
  }
  if (r.appel === 'physique') {
    return `<section class="rg-ctas" aria-label="Aller plus loin">
  <div class="rg-cta rg-cta--plateforme">
    <p class="rg-cta__kicker">Plateforme <span class="marque">OptiTAB</span></p>
    <h2 class="rg-cta__title">S’entraîner jusqu’à maîtriser</h2>
    <p>Les cours de physique-chimie et de maths, des exercices corrigés pas à pas, le suivi de tes progrès et des révisions guidées.</p>
    <a class="rg-btn rg-btn--primary" href="/tarifs" data-cta-name="pricing" data-cta-location="${lieu}">Découvrir l’abonnement ${icone('fleche')}</a>
  </div>
  <div class="rg-cta rg-cta--prof">
    <p class="rg-cta__kicker">Cours particuliers</p>
    <h2 class="rg-cta__title">Un prof de physique-chimie, en ligne</h2>
    <p>Des séances individuelles à distance pour comprendre le cours, refaire les exercices et préparer ${r.examens || 'le brevet ou le bac'}, avec un professeur expérimenté.</p>
    <a class="rg-btn rg-btn--green" href="/cours-particuliers" data-cta-name="tutoring" data-cta-location="${lieu}">Réserver un cours particulier ${icone('fleche')}</a>
  </div>
</section>${ligneContact(lieu)}`
  }
  if (r.appel !== 'primaire') return appelsAction(lieu) + ligneContact(lieu)
  return `<section class="rg-ctas rg-ctas--seul" aria-label="Aller plus loin">
  <div class="rg-cta rg-cta--plateforme">
    <p class="rg-cta__kicker">Après la maternelle</p>
    <h2 class="rg-cta__title">Les maths de l’école primaire, en ligne</h2>
    <p>Sur la plateforme <span class="marque">OptiTAB</span>, des cours illustrés, des fiches et des exercices corrigés pour accompagner votre enfant du ${CLASSES[0].court} au CM2, conformes au programme. ${e(vitrineSectionMatieres.rassurance)} En accès libre : <a href="${RACINE}operations/">poser les opérations</a> et la <a href="${RACINE}tables/table-de-multiplication/">table de multiplication</a>.</p>
    <a class="rg-btn rg-btn--primary" href="/?compte=inscription" data-cta-name="signup" data-cta-location="${lieu}">Créer un compte gratuit ${icone('fleche')}</a>
  </div>
</section>${ligneContact(lieu, true)}`
}

// Physique-chimie : une ligne d'aide en haut (à côté d'Imprimer), puis des
// encadrés dans la page, car le bas d'une longue page est peu lu : un au milieu,
// ou deux (au tiers et aux deux tiers de la longueur) à partir de 10 parties.
// Moins de 4 parties : aucun.
const AIDE_PHYSIQUE = 'Besoin d’aide en physique-chimie\u00a0?'
const ENCARTS_PHYSIQUE = [
  {
    titre: 'Une notion reste floue\u00a0?',
    texte: 'Un prof t’explique les formules et refait les exercices avec toi, en cours particulier en ligne, du collège à la prépa.',
    lieu: 'ressources_physique_milieu'
  },
  {
    titre: 'Un exercice te bloque\u00a0?',
    texte: 'Un prof de physique-chimie le reprend avec toi, pas à pas, en cours particulier en ligne.',
    lieu: 'ressources_physique_milieu_2'
  }
]

function avecEncartProf(f, html) {
  if (rubrique(f).appel !== 'physique' || rubrique(f).coursSeulement) return html
  const parties = [...html.matchAll(/<h2\b/g)].map((m) => m.index)
  if (parties.length < 4) return html
  // Début de partie le plus proche du tiers, des deux tiers ou du milieu de la page
  // (jamais la première partie, ni deux fois la même).
  const cibles = parties.length >= 10 ? [1 / 3, 2 / 3] : [1 / 2]
  const places = []
  for (const t of cibles) {
    const libres = parties.map((_, k) => k).filter((k) => k > 0 && !places.includes(k))
    places.push(libres.reduce((a, b) => (Math.abs(parties[b] - t * html.length) < Math.abs(parties[a] - t * html.length) ? b : a)))
  }
  // De la fin vers le début : les positions des parties restent justes.
  return places.map((k, rang) => [parties[k], encartProf(ENCARTS_PHYSIQUE[rang])]).reverse()
    .reduce((h, [i, encart]) => `${h.slice(0, i)}${encart}\n${h.slice(i)}`, html)
}

export function pageFormulaire(f, rendu, formulaires) {
  const r = rubrique(f)
  const [figure, figures] = r.motFigure || ['schéma', 'schémas']
  const nbFigures = f.figures.filter((fig) => !fig.carte).length
  const infos = [
    f.activites ? pluriel(f.activites, 'activité', 'activités')
      : estExercice(f) ? pluriel(rendu.titres.filter((t) => /^Exercice\b/.test(t.texte)).length, 'exercice corrigé', 'exercices corrigés')
        : pluriel(rendu.titres.length, 'partie', 'parties'),
    nbFigures ? pluriel(nbFigures, figure, figures) : '',
    `Mis à jour le ${dateLongue(f.modifie)}`
  ].filter(Boolean)
  return `<header class="rg-chap fm-head">
  <div class="rg-wrap">
    ${filAriane(etapes(f))}
    <p class="rg-kicker">${r.kicker}${f.theme ? ` · ${e(f.theme)}` : ''}</p>
    <h1 class="rg-h1">${e(typo(f.titre))}</h1>
    ${f.chapo ? `<p class="rg-lead">${e(f.chapo)}</p>` : ''}
    <ul class="rg-infos">${infos.map((i) => `<li>${e(i)}</li>`).join('')}</ul>
    ${f.niveaux.length && r.legende !== false ? `<p class="fm-legende"><span class="fm-legende__titre">Niveau de chaque partie :</span>${pastilles(f.niveaux)}</p>` : ''}
    ${f.cursus?.length ? `<p class="fm-legende fm-cursus"><span class="fm-legende__titre">Niveau :</span>${pastillesCursus(f.cursus)}</p>` : ''}
  </div>
</header>
<div class="rg-wrap rg-reading rg-reading--toc">
  ${sommaire(f, rendu.titres)}
  <article class="rg-doc rg-doc--fiche fm-doc fm-doc--${f.categorie}">
    <div class="rg-doc__tools">${r.appel === 'physique' ? ligneAide(AIDE_PHYSIQUE, 'ressources_physique_haut') : estExercice(f) ? ligneAide('Bloqué sur un exercice\u00a0?', 'ressources_exercices_haut') : ''}${r.imprimer ? `<button type="button" class="rg-btn rg-btn--ghost rg-btn--sm" data-imprimer>${icone('imprimer')} ${r.imprimer}</button>` : ''}</div>
    <div class="sci-doc rg-sci fm-sci">${avecEncartProf(f, rendu.html)}</div>${f.outil ? `\n    ${outilScript(f.outil)}` : ''}
    ${pagesLiees(f, formulaires)}
    ${chapitresLies(f, formulaires)}
    ${blocFaq(f)}
  </article>
</div>
<div class="rg-wrap">
  ${autresFormulaires(f, formulaires)}
  ${appelFinal(r, `ressources_${r.lieu}`)}
</div>`
}

// Page d'une rubrique (liste de ses pages).
// avant : HTML placé en tête de la page (cours par classe de la rubrique Physique-chimie).
// titresParPage : titres avec ancre de chaque page (« rubrique/slug »), pour le
// filtre des exercices corrigés.
export function pageFormulaires(liste, categorie = 'formulaire', avant = '', titresParPage = new Map()) {
  const r = RUBRIQUES[categorie]
  const filtre = r.exercices === true && liste.length > 1
  // Rubrique découpée en sections (maternelle : grande, moyenne, petite
  // section) : un titre par section qui a des pages, puis une ligne « bientôt ».
  const perdues = r.sections ? liste.filter((f) => !r.sections.some(([cle]) => cle === f.section)) : []
  if (perdues.length) throw new Error(`${categorie} ${perdues[0].slug} : champ « section » absent ou inconnu (${r.sections.map(([cle]) => cle).join(', ')})`)
  const grille = r.sections
    ? r.sections.map(([cle, titre, age]) => {
        const pages = liste.filter((f) => f.section === cle)
        if (!pages.length) return ''
        return `<section class="fm-section" aria-labelledby="section-${cle}">
    <h2 class="fm-section__titre" id="section-${cle}">${e(titre)} <span>${e(age)}</span></h2>
    <div class="fm-grille">${pages.map((f) => carte(f, 3, filtre)).join('')}</div>
  </section>`
      }).join('\n  ')
    : liste.length === 1 && r.accueil === 'section'
      ? vedette(liste[0])
      : `<div class="fm-grille">${liste.map((f) => carte(f, 2)).join('')}</div>`
  return `<header class="rg-chap fm-head">
  <div class="rg-wrap">
    ${filAriane(etapesRubrique(r))}
    <p class="rg-kicker">Ressources gratuites · Sans inscription</p>
    <h1 class="rg-h1">${e(typo(r.titreH1 || r.titre))}</h1>
    <p class="rg-lead">${r.lead}</p>
  </div>
</header>
<div class="rg-wrap fm-hub fm-hub--${categorie}${r.exercices && categorie !== 'exercices' ? ' fm-hub--exercices' : ''}">
  ${avant}
  ${filtre ? blocFiltreExercices(liste, r, titresParPage) : ''}
  ${grille}
  ${r.bientot ? `<p class="fm-bientot">${e(r.bientot)}</p>` : ''}
  ${appelFinal(r, `ressources_${r.dossier}`)}
</div>`
}

// ---------- Accueil des ressources gratuites ----------
// Données de l'accueil, mises en page par pageAccueil (pages.mjs) et reprises telles
// quelles par ses données structurées, sa version texte et llms.txt (seo.mjs). Titre,
// description, matières, classes, étendues, chiffres et date sont CALCULÉS à partir
// des pages : une nouvelle page (ou une nouvelle classe) apparaît toute seule.

// Pages les plus consultées : celles qui répondent aux recherches les plus fréquentes
// (pourcentage, moyenne, tables, conversions, formules du collège et du lycée).
const ACCES_RAPIDE = [
  ['table', 'table-de-multiplication'],
  ['methode', 'calculer-un-pourcentage'],
  ['physique', 'tableau-periodique'],
  ['table', 'tableau-de-conversion'],
  ['methode', 'convertisseur-d-unites'],
  ['formulaire', 'pythagore-thales-trigonometrie'],
  ['methode', 'calculer-une-moyenne'],
  ['methode', 'lire-l-heure'],
  ['formulaire', 'aires-perimetres-volumes'],
  ['methode', 'calculer-avec-des-fractions'],
  ['operation', 'division-posee'],
  ['formulaire', 'second-degre'],
  ['physique', 'formules-physique-chimie-brevet']
]

// Nombre d'exercices d'une page d'exercices corrigés : un [CORRECTION] par exercice ;
// à défaut (page d'électrochimie), un titre « Exercice n » par exercice.
export const nombreExercices = (f) => (f.contenu.match(/^\[CORRECTION\]\s*$/gm) || []).length
  || (f.contenu.match(/^## (?:[IVXLC]+\. )?Exercice \d+\b/gm) || []).length
const compteExercices = (n, liste) => pluriel(liste.reduce((k, f) => k + nombreExercices(f), 0), 'exercice corrigé', 'exercices corrigés')
// Rubriques de l'accueil, dans l'ordre : [catégorie, icône (pages.mjs), compte, grande entrée].
// Les grandes entrées (exercices corrigés, formulaires, tables, méthodes, puis exercices du
// supérieur) sont en grandes cartes en tête de page ; les autres rubriques suivent en petites
// cartes. Une rubrique sans page n'a pas de carte.
const RUBRIQUES_ACCUEIL = [
  ['exercices', 'exercices', compteExercices, true],
  ['exercicesPC', 'exercices', compteExercices, true],
  ['formulaire', 'formule', (n) => pluriel(n, 'formulaire', 'formulaires'), true],
  ['table', 'table', (n) => pluriel(n, 'table', 'tables'), true],
  ['methode', 'calcul', (n) => `${pluriel(n, 'méthode', 'méthodes')} et calculateurs`, true],
  ['physique', 'physique', (n) => pluriel(n, 'fiche', 'fiches'), true],
  ['superieurMaths', 'prof', compteExercices, true],
  ['superieurPhysique', 'prof', compteExercices, true],
  ['superieurChimie', 'prof', compteExercices, true],
  ['operation', 'operation', (n) => pluriel(n, 'opération expliquée', 'opérations expliquées'), false],
  ['fiche', 'imprimer', (n, liste) => pluriel(liste.reduce((k, f) => k + (f.telechargements || []).length, 0), 'fiche PDF', 'fiches PDF'), false],
  ['bac', 'prof', (n) => pluriel(n, 'sujet corrigé', 'sujets corrigés'), false],
  ['maternelle', 'cours', (n, liste) => pluriel(liste.reduce((k, f) => k + (f.activites || 0), 0), 'activité illustrée', 'activités illustrées'), false]
]

// Étendue en toutes lettres : « du CE1 à la Terminale », « du collège au supérieur » ;
// une liste quand il manque une classe au milieu (« en 4e, en Seconde et dans le supérieur »).
// Chaque niveau : { nom, masculin, en }, pris dans la liste ordonnée « tous ».
const du = (x) => (x.masculin ? `du ${x.nom}` : `de la ${x.nom}`)
const au = (x) => (x.masculin ? `au ${x.nom}` : `à la ${x.nom}`)
function etendue(presents, tous) {
  if (!presents.length) return ''
  if (presents.length === 1) return presents[0].en
  const premier = presents[0]
  const dernier = presents[presents.length - 1]
  return tous.indexOf(dernier) - tous.indexOf(premier) + 1 === presents.length
    ? `${du(premier)} ${au(dernier)}`
    : enListe(presents.map((x) => x.en))
}
// Les niveaux (NIVEAUX) : « de la maternelle », « du collège », « dans le supérieur ».
const NIVEAUX_TEXTE = NIVEAUX.map((n) => {
  const nom = n.toLowerCase()
  if (n === 'Maternelle') return { cle: n, nom, masculin: false, en: 'en maternelle' }
  return { cle: n, nom, masculin: true, en: n === 'Supérieur' ? 'dans le supérieur' : `au ${nom}` }
})
const niveauTexte = (n) => NIVEAUX_TEXTE.find((x) => x.cle === n)
// Classe d'une rubrique d'exercices (champ « section ») : une classe de l'école (CLASSES,
// dans leur ordre, avec son cycle : Primaire, Collège, Lycée), sinon les études
// supérieures, après la Terminale (nom court « Supérieur », comme la pastille de niveau).
function classeTexte(cle) {
  const c = CLASSES.find((x) => x.slug === cle)
  if (c) {
    const cycle = CYCLES.find((x) => x.cle === c.cycle)
    return { cle, libelle: c.court, cycle: cycle?.court || '', nom: c.court, masculin: c.cycle === 'primaire', en: `en ${c.court}`, rang: CLASSES.indexOf(c) }
  }
  const sup = niveauTexte('Supérieur')
  return { ...sup, cle, libelle: sup.cle, cycle: sup.cle, rang: CLASSES.length }
}
// Matière d'une rubrique : la physique-chimie (appel « physique ») ou les maths.
const matiereDe = (r) => (r.appel === 'physique' ? 'physique-chimie' : 'maths')
// Date en toutes lettres, « 1er » pour le premier du mois.
const dateEnLettres = (iso) => dateLongue(iso).replace(/^1 /, '1er ')

// Limites de Google pour la description (contrôlées à chaque construction).
const DESCRIPTION_MIN = 140
const DESCRIPTION_MAX = 160

export function donneesAccueil(pages) {
  const page = (categorie, slug) => {
    const f = pages.find((x) => x.categorie === categorie && x.slug === slug)
    if (!f) throw new Error(`accueil des ressources : page inconnue (${categorie}/${slug})`)
    return f
  }
  const acces = ACCES_RAPIDE.map(([categorie, slug]) => {
    const f = page(categorie, slug)
    return { titre: typo(f.titreCourt || f.titre), url: urlFormulaire(f) }
  })
  const m = RUBRIQUES.maternelle
  const maternelle = {
    titre: typo(m.titre),
    url: m.racine,
    sections: m.sections.map(([cle, titre]) => {
      const n = pages.filter((f) => f.categorie === 'maternelle' && f.section === cle).length
      return n ? { titre, meta: pluriel(n, 'thème', 'thèmes'), url: `${m.racine}#section-${cle}` } : null
    }).filter(Boolean)
  }
  // Exercices corrigés par classe (dans l'ordre des rubriques : maths de la Terminale au
  // CE1, physique-chimie de la Terminale à la 5e) : une entrée par classe qui a des pages,
  // chaque page avec son thème et son nombre d'exercices. « rang » range les classes dans
  // l'ordre de l'école, « libelle » est leur nom court. (Les exercices du supérieur ont leurs
  // rubriques, par matière : rubriqueSuperieur.)
  const parClasse = (categorie) => {
    const ex = RUBRIQUES[categorie]
    const toutes = ex.sections.map(([cle]) => classeTexte(cle)).sort((a, b) => a.rang - b.rang)
    const classes = ex.sections.map(([cle, titre]) => {
      const liste = pages.filter((f) => f.categorie === categorie && f.section === cle)
      if (!liste.length) return null
      const c = toutes.find((x) => x.cle === cle)
      const themes = liste.map((f) => ({ titre: typo((f.theme || '').split(' · ').pop() || f.titreCourt), meta: pluriel(nombreExercices(f), 'exercice', 'exercices'), n: nombreExercices(f), url: urlFormulaire(f) }))
      return {
        cle, titre, libelle: c.libelle, cycle: c.cycle, en: c.en, rang: c.rang,
        url: `${ex.racine}?classe=${encodeURIComponent(cle)}`,
        n: themes.reduce((k, p) => k + p.n, 0),
        pages: themes
      }
    }).filter(Boolean)
    const presentes = toutes.filter((x) => classes.some((c) => c.cle === x.cle))
    return {
      titre: typo(ex.titre),
      texte: typo(ex.accroche),
      url: ex.racine,
      n: classes.reduce((k, c) => k + c.n, 0),
      etendue: etendue(presentes, toutes),
      classes
    }
  }
  const exercices = parClasse('exercices')
  const exercicesPC = parClasse('exercicesPC')
  const parCategorie = { exercices, exercicesPC }
  // Niveaux couverts par une liste de pages (pastilles de niveau ; maternelle à part).
  const niveauxDe = (liste) => NIVEAUX_TEXTE.filter((x) => (x.cle === 'Maternelle'
    ? liste.some((f) => f.categorie === 'maternelle')
    : liste.some((f) => f.niveaux.includes(x.cle))))
  const rubriques = RUBRIQUES_ACCUEIL.map(([categorie, ico, compte, principale]) => {
    const r = RUBRIQUES[categorie]
    const liste = pages.filter((f) => f.categorie === categorie)
    if (!liste.length) return null
    return {
      cle: categorie, titre: typo(r.titre), texte: typo(r.accroche), compte: compte(liste.length, liste), n: liste.length,
      url: r.racine, icone: ico, principale, matiere: matiereDe(r), public: r.public || '',
      etendue: parCategorie[categorie]?.etendue ?? etendue(niveauxDe(liste), NIVEAUX_TEXTE)
    }
  }).filter(Boolean)
  // Matières qui ont des pages (source unique : vitrineMatieres), dans l'ordre de la vitrine.
  const matieres = vitrineMatieres.filter((x) => rubriques.some((r) => r.matiere === x.cle))
  const etendueTout = etendue(niveauxDe(pages), NIVEAUX_TEXTE)
  const titreSuite = enListe(matieres.map((x) => `de ${x.nomCourt}`))
  const description = `Exercices corrigés pas à pas, formulaires, tables et calculateurs en ${enListe(matieres.map((x) => x.nomCourt))}, ${etendueTout}. Gratuit, sans inscription.`
  if (description.length < DESCRIPTION_MIN || description.length > DESCRIPTION_MAX) {
    throw new Error(`accueil des ressources : description de ${description.length} caractères (${DESCRIPTION_MIN} à ${DESCRIPTION_MAX} attendus) : « ${description} »`)
  }
  // Date de l'accueil : celle de la page la plus récente qu'il présente.
  const modifie = pages.map((f) => f.modifie).filter(Boolean).map(String).sort().pop()
  return {
    titre: `Ressources gratuites ${titreSuite}`,
    titreDebut: 'Ressources gratuites',
    titreSuite,
    description,
    // Phrase d'introduction (page, version texte, llms.txt) : courte, factuelle, citable.
    chapo: `OptiTAB met en accès libre des exercices corrigés pas à pas, des formulaires, des tables, des méthodes avec calculateurs et des fiches à imprimer, ${enListe(matieres.map((x) => `en ${x.nomCourt}`))}, ${etendueTout}.`,
    matieres: matieres.map((x) => ({ cle: x.cle, nom: x.nom, nomCourt: x.nomCourt })),
    etendue: etendueTout,
    modifie,
    modifieTexte: modifie ? dateEnLettres(modifie) : '',
    acces, rubriques, maternelle, exercices, exercicesPC
  }
}

// ---------- Référencement ----------

const ORGA = { '@type': 'EducationalOrganization', '@id': ORGANISATION['@id'], name: ORGANISATION.name, url: ORGANISATION.url, logo: ORGANISATION.logo }

export function jsonldFormulaire(f, titres) {
  const url = absolu(urlFormulaire(f))
  // Exercices corrigés : la classe dans le niveau, chaque exercice comme partie
  // de la page (avec son ancre), et des images décrites (légende, auteur) pour
  // la recherche d'images.
  // Même traitement pour les pages d'exercices corrigés des autres rubriques
  // (physique-chimie : typeRessource « Exercices corrigés »).
  const exos = estExercice(f) || (f.typeRessource || []).includes('Exercices corrigés')
  // (Exercices du supérieur : la section est un thème, le niveau reste « Supérieur ».)
  const classe = estExercice(f) && !rubrique(f).sectionsThemes ? ((rubrique(f).sections || []).find(([cle]) => cle === f.section) || [])[1] : null
  const parties = titres.filter((t) => /^Exercice\b/.test(t.texte))
  const extra = exos ? {
    educationalLevel: [classe, ...(f.cursus || []), ...f.niveaux].filter(Boolean),
    audience: { '@type': 'EducationalAudience', educationalRole: 'student' },
    ...(parties.length ? {
      hasPart: parties.map((t) => ({
        '@type': 'LearningResource',
        name: t.texte,
        url: `${url}#${t.id}`,
        learningResourceType: 'Exercice corrigé',
        isAccessibleForFree: true
      }))
    } : {}),
    image: f.figures.filter((fig) => !fig.carte).map((fig) => ({
      '@type': 'ImageObject',
      contentUrl: absolu(urlFigure(f, fig.nom)),
      caption: fig.alt,
      width: fig.largeur,
      height: fig.hauteur,
      creditText: 'OptiTAB',
      copyrightNotice: '© OptiTAB',
      creator: ORGA
    }))
  } : {}
  return [
    {
      '@context': 'https://schema.org',
      '@type': 'LearningResource',
      '@id': `${url}#ressource`,
      name: f.titre,
      headline: f.titreSeo || f.titre,
      description: f.description,
      url,
      inLanguage: 'fr-FR',
      isAccessibleForFree: true,
      // Une page peut préciser son type (ex. : exercices corrigés dans une rubrique de formulaires).
      learningResourceType: f.typeRessource || rubrique(f).typeRessource,
      educationalLevel: f.niveaux,
      about: { '@type': 'Thing', name: f.titreCourt },
      teaches: titres.map((t) => t.texte),
      keywords: f.motsCles.join(', '),
      image: f.figures.map((fig) => absolu(urlFigure(f, fig.nom))),
      datePublished: f.publie,
      dateModified: f.modifie,
      author: ORGA,
      publisher: ORGA,
      ...extra
    },
    f.faq.length ? {
      '@context': 'https://schema.org',
      '@type': 'FAQPage',
      mainEntity: f.faq.map(([q, r]) => ({ '@type': 'Question', name: q, acceptedAnswer: { '@type': 'Answer', text: r } }))
    } : null,
    // Fiches PDF : documents associés à la ressource.
    f.telechargements?.length ? {
      '@context': 'https://schema.org',
      '@type': 'ItemList',
      name: `${f.titre} : fichiers PDF`,
      itemListElement: f.telechargements.flatMap((t) => [[t.titre, t.pdf], [`${t.titre} : corrigé`, t.corrige]]).filter(([, u]) => u)
        .map(([nom, u], i) => ({ '@type': 'ListItem', position: i + 1, item: { '@type': 'DigitalDocument', name: nom, url: absolu(u), encodingFormat: 'application/pdf', isAccessibleForFree: true } }))
    } : null,
    // Calculateur de la page : application web gratuite.
    f.outil ? {
      '@context': 'https://schema.org',
      '@type': 'WebApplication',
      name: OUTILS[f.outil].titre,
      url: `${url}#otc-${f.outil}-titre`,
      applicationCategory: 'EducationalApplication',
      operatingSystem: 'Tous (navigateur web)',
      inLanguage: 'fr-FR',
      isAccessibleForFree: true,
      offers: { '@type': 'Offer', price: '0', priceCurrency: 'EUR' },
      publisher: ORGA
    } : null,
    ariane(etapes(f))
  ].filter(Boolean)
}

export function jsonldFormulaires(liste, categorie = 'formulaire') {
  const r = RUBRIQUES[categorie]
  return [
    {
      '@context': 'https://schema.org',
      '@type': 'CollectionPage',
      name: r.titre,
      url: absolu(r.racine),
      inLanguage: 'fr-FR',
      isAccessibleForFree: true,
      publisher: ORGA,
      mainEntity: {
        '@type': 'ItemList',
        itemListElement: liste.map((f, i) => ({ '@type': 'ListItem', position: i + 1, name: f.titre, url: absolu(urlFormulaire(f)) }))
      }
    },
    ariane(etapesRubrique(r))
  ]
}

// Version texte (Markdown) pour les assistants d'IA.
export function markdownFormulaire(f, pages = []) {
  const proches = pagesParChapitre(f, pages)
  const images = f.figures.map((fig) => ({ position: fig.position, image: absolu(urlFigure(f, fig.nom)), alt_text: fig.alt }))
  const pdfs = (f.telechargements || []).map((t) => `- ${t.titre} : [fiche (PDF)](${absolu(t.pdf)})${t.corrige ? ` · [corrigé (PDF)](${absolu(t.corrige)})` : ''}`).join('\n')
  const outil = f.outil ? `> ${OUTILS[f.outil].titre} gratuit en ligne : ${absolu(urlFormulaire(f))}` : ''
  const corps = contenuEnMarkdown(f.contenu.replace(/^\[OUTIL\]\s*$/m, 'OUTIL_EN_LIGNE').replace(/^\[TELECHARGEMENTS\]\s*$/m, 'PDF_EN_LIGNE')
    // Exercices corrigés : la correction suit l'énoncé, sous un titre en gras.
    .replace(/^\[CORRECTION\]\s*$/gm, '**Correction détaillée**').replace(/^\[(?:FIN_CORRECTION|ABONNEMENT)\]\s*$/gm, ''), images)
    .replace(/^.*PDF_EN_LIGNE.*$/m, pdfs)
    .replace(/^.*OUTIL_EN_LIGNE.*$/m, outil)
    .replace(/^(##\s.*?)\s*\{([^{}]+)\}\s*$/gm, '$1 ($2)')
  return `# ${f.titre}

> ${f.description}

${rubrique(f).libelleTexte || `${rubrique(f).kicker} gratuit`} OptiTAB${f.niveaux.length ? ` (niveaux : ${[...f.niveaux, ...(f.cursus || [])].join(', ')})` : ''}. Mis à jour le ${dateLongue(f.modifie)}. Source : ${absolu(urlFormulaire(f))}

${corps}
${proches.length ? `\n## ${estExercice(f) ? 'Formules et méthodes à revoir' : 'Exercices corrigés pour s’entraîner'}\n\n${proches.map((x) => `- [${x.titre}](${absolu(urlFormulaire(x))})`).join('\n')}\n` : ''}${f.faq.length ? `\n## Questions fréquentes\n\n${f.faq.map(([q, r]) => `### ${q}\n\n${r}`).join('\n\n')}\n` : ''}`
}

export function llmsFormulaires(pages) {
  return Object.entries(RUBRIQUES).map(([categorie, r]) => {
    const liste = pages.filter((f) => f.categorie === categorie)
    if (!liste.length) return ''
    return `\n## ${r.titre}\n\n- [${r.titre} : la liste](${absolu(r.racine)})\n${liste.map((f) => `- [${f.titre}](${absolu(urlFormulaire(f))}) : ${f.description} Version texte : ${absolu(urlFormulaire(f))}index.md`).join('\n')}\n`
  }).join('')
}
