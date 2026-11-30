// Identité légale d'OptiTAB, reprise par les pages Mentions légales, CGV, CGU,
// Confidentialité et Cookies.
//
// À COMPLÉTER PAR LE PROPRIÉTAIRE : les champs vides ne sont pas affichés. La loi
// (LCEN, art. 6 III ; Code de la consommation, L.111-1 et L.221-5) impose pourtant
// d'afficher la raison sociale, la forme juridique, l'adresse du siège, le numéro
// SIREN/RCS de l'éditeur, et le médiateur de la consommation choisi (L.616-1).
// Ne pas les inventer : les demander au propriétaire.
//
// DÉCISION DU PROPRIÉTAIRE (30/11/2026) : le nom « SWEELCO » ne doit apparaître
// NULLE PART sur le site, pas même ici ni dans les mentions légales ou les CGV.
// Le site, c'est OptiTAB et seulement OptiTAB.
// L'éditeur est l'auto-entreprise (micro-entreprise) d'Anthony Tabet, qui exploite
// la marque OptiTAB ; le compte Stripe est lui aussi au nom d'une personne (vérifié
// le 30/11). Pour un entrepreneur individuel, la loi impose : nom + « EI »
// (art. R526-26 du Code de commerce), adresse, téléphone, SIREN, régime de TVA.

export const legalInfo = {
  marque: 'OptiTAB',
  site: 'www.optitab.net',

  editeur: {
    raisonSociale: 'Anthony Tabet EI', // nom de l'entrepreneur suivi de « EI »
    formeJuridique: 'Entrepreneur individuel (micro-entreprise), exploitant la marque OptiTAB',
    // Vérifié le 30/11/2026 sur l'annuaire officiel (recherche-entreprises.api.gouv.fr) :
    // EI active, siège déclaré en 85.59B « Autres enseignements ».
    adresse: '68 rue Haute de Reculée, 49100 Angers, France',
    siren: '952 986 966 (SIRET du siège : 952 986 966 00069)',
    // Franchise en base de TVA (confirmé par le propriétaire le 30/11/2026). Si un jour
    // la TVA est facturée : remplacer par le numéro de TVA intracommunautaire.
    tva: 'TVA non applicable, art. 293 B du CGI'
  },

  directeurPublication: 'Anthony Tabet',
  linkedin: 'https://www.linkedin.com/in/anthony-tabet-a34aa6192/',
  email: 'contact@optitab.net',
  // Numéro public du site (appels et WhatsApp), déjà affiché sur la page Cours particuliers.
  whatsapp: '33764040251',
  whatsappAffiche: '07 64 04 02 51',

  // Coordonnées vérifiées le 2026-11-30 sur les pages officielles des hébergeurs
  // (render.com/terms ; aws.amazon.com/legal/marketingentities).
  hebergeurs: [
    {
      role: 'Site, serveur et base de données',
      nom: 'Render Services, Inc.',
      adresse: '525 Brannan Street, Suite 300, San Francisco, CA 94107, États-Unis',
      telephone: '+1 415 319 8186',
      site: 'https://render.com'
    },
    {
      role: 'Images et documents des cours (serveurs à Paris)',
      nom: 'Amazon Web Services EMEA SARL',
      adresse: '38 avenue John F. Kennedy, L-1855 Luxembourg',
      immatriculation: 'RCS Luxembourg B186284',
      site: 'https://aws.amazon.com'
    }
  ],

  // Médiateur de la consommation : nom + site, à renseigner dès l'adhésion.
  mediateur: { nom: '', site: '' },

  juridiction: 'Angers',

  // Date de la dernière révision des documents légaux (affichée en tête de chaque page).
  miseAJour: '30 novembre 2026'
}

// Les cinq documents, dans l'ordre du pied de page.
export const legalDocs = [
  { lien: '/legal', court: 'Mentions légales' },
  { lien: '/confidentialite', court: 'Confidentialité' },
  { lien: '/cookies', court: 'Cookies' },
  { lien: '/cgu', court: 'CGU' },
  { lien: '/cgv', court: 'CGV' }
]
