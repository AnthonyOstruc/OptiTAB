// Exemples de corrections qui défilent en haut de l'accueil (un toutes les 5 s),
// en alternant les matières (champ `matiere`, couleur `ton` : navy, green ou orange).
// La carte n'affiche que l'énoncé, la méthode, l'étape clé (celle qui a un
// schéma, sinon la dernière) et le résultat ; les autres étapes restent ici
// pour le texte lu par les lecteurs d'écran (champ « alt »).
//
// Chaque exemple suit la présentation de la plateforme : énoncé, méthode, étapes,
// résultat. Les formules sont écrites en LaTeX et PRÉ-RENDUES par KaTeX :
// après toute modification, relancer `node scripts/vitrine-math.mjs` (depuis frontend/).
//
// Écriture d'une ligne : une liste de morceaux.
//   'texte'      texte simple
//   m`…`         formule
//   a`…`, b`…`   formule surlignée en bleu (a) ou en vert (b) : la même couleur
//                relie la formule de la méthode aux termes du calcul
//   nowrap(…)    morceaux qui ne doivent pas être coupés en fin de ligne
// Virgule décimale : écrire 0{,}5 (sinon KaTeX ajoute une espace après la virgule).

const m = (s, ...v) => ({ tex: String.raw(s, ...v) })
const a = (s, ...v) => ({ tex: String.raw(s, ...v), pill: 'a' })
const b = (s, ...v) => ({ tex: String.raw(s, ...v), pill: 'b' })
const nowrap = (...groupe) => ({ groupe })

export const vitrineExemples = [
  {
    id: 'exponentielle',
    matiere: 'Maths',
    ton: 'navy',
    niveau: 'Terminale · Exponentielle',
    type: 'Type bac',
    fiche: 'Exponentielle : l’essentiel',
    progression: 72,
    xp: 20,
    alt: 'Exercice de Terminale : étudier les variations de f(x) = (x − 1)eˣ. Méthode : dérivée d’un produit, (uv)′ = u′v + uv′. On trouve f′(x) = x eˣ, du signe de x. La fonction est décroissante puis croissante, de minimum f(0) = −1.',
    enonce: ['Étudier les variations de ', nowrap(m`f(x) = (x - 1)\,e^{x}`, ' sur ', m`\mathbb{R}`, '.')],
    methode: { titre: 'Dérivée d’un produit', formule: [nowrap(m`(uv)' =`, ' ', a`u'v`, ' + ', b`uv'`)] },
    etapes: [
      {
        titre: 'Dériver',
        lignes: [
          [nowrap(m`u = x - 1`, ', ', m`u' = 1`), ' ', nowrap(m`v = e^{x}`, ', ', m`v' = e^{x}`)],
          [nowrap(m`f'(x) =`, ' ', a`1 \times e^{x}`, ' + ', b`(x - 1)\,e^{x}`, ' ', m`= x\,e^{x}`)]
        ]
      },
      {
        titre: 'Signe de la dérivée',
        lignes: [[m`e^{x} > 0`, ', donc ', m`f'(x)`, ' a le signe de ', m`x`, '.']]
      },
      {
        titre: 'Tableau de variations',
        visuel: {
          type: 'variations',
          libelles: [m`x`, m`f'(x)`, m`f(x)`],
          x: [m`-\infty`, m`0`, m`+\infty`],
          signes: [m`-`, m`0`, m`+`],
          haut: [m`0`, m`+\infty`],
          bas: m`-1`
        }
      }
    ],
    resultat: ['Minimum ', nowrap(m`f(0) = -1`, ','), ' atteint en ', nowrap(m`x = 0`, '.')]
  },

  {
    id: 'poids',
    matiere: 'Physique-chimie',
    ton: 'green',
    niveau: '3e · Poids',
    type: 'Type brevet',
    fiche: 'Gravitation et poids : l’essentiel',
    progression: 80,
    xp: 30,
    alt: 'Exercice de physique-chimie de 3e : une pomme de masse m = 0,20 kg tombe d’un arbre ; calculer son poids avec g = 9,8 N/kg puis le représenter. Méthode : P = m × g = 0,20 × 9,8 ≈ 2,0 N. Le poids est représenté par une flèche verticale, vers le bas, partant du centre de gravité G, longue de 2 cm à l’échelle 1 cm pour 1 N.',
    enonce: [
      'Une pomme de masse ', nowrap(m`m = 0{,}20`, ' kg'), ' tombe d’un arbre. Calculer son poids ', m`P`,
      ' puis le représenter ', nowrap('(', m`g = 9{,}8`, ' N/kg).')
    ],
    methode: { titre: 'Poids et masse', formule: [b`P = m \times g`] },
    etapes: [
      {
        titre: 'Calculer le poids',
        lignes: [[nowrap(b`P = 0{,}20 \times 9{,}8`, ' ', m`\approx 2{,}0`, ' N')]]
      },
      {
        titre: 'Représenter le poids',
        lignes: [['Vertical, vers le bas, depuis le centre de gravité ', nowrap(m`G`, ' :'), ' ', nowrap('2', ' cm'), ' pour ', nowrap('2', ' N'), '.']],
        visuel: {
          type: 'figure',
          vue: [240, 120],
          largeur: 240,
          // Échelle : 40 unités = 1 cm = 1 N ; la flèche part de G et mesure 2 × 40 = 80 unités.
          traces: [
            { d: 'M48 32 a22 22 0 1 0 44 0 a22 22 0 1 0 -44 0', style: 'objet' },
            { d: 'M70 10 q1 -6 6 -9', style: 'trait' },
            { d: 'M70 32 V103', style: 'force' },
            { d: 'M65 102 L70 112 L75 102 Z', style: 'pointe' },
            { d: 'M150 66 H190 M150 61 V71 M190 61 V71', style: 'angle' }
          ],
          points: [{ c: [70, 32], ton: 'navy' }],
          etiquettes: [
            { x: 64, y: 33, ancre: 'd', ton: 'navy', ...m`G` },
            { x: 80, y: 80, ancre: 'g', ton: 'vert', ...m`\vec{P}` },
            { x: 170, y: 52, ...m`1\ \text{N}` },
            { x: 170, y: 82, texte: 'échelle' }
          ]
        }
      }
    ],
    resultat: [nowrap(m`P \approx 2{,}0`, ' N'), ', vertical, vers le bas, appliqué en ', nowrap(m`G`, '.')]
  },

  {
    id: 'pythagore',
    matiere: 'Maths',
    ton: 'navy',
    niveau: '4e · Théorème de Pythagore',
    type: 'Type brevet',
    fiche: 'Pythagore : l’essentiel',
    progression: 85,
    xp: 35,
    alt: 'Exercice de 4e : ABC est rectangle en A, avec AB = 6 cm et AC = 8 cm ; calculer BC. Méthode : théorème de Pythagore, BC² = AB² + AC². BC² = 36 + 64 = 100, donc BC = 10 cm.',
    enonce: [m`ABC`, ' est rectangle en ', m`A`, ', avec ', nowrap(m`AB = 6`, ' cm'), ' et ', nowrap(m`AC = 8`, ' cm'), '. Calculer ', m`BC`, '.'],
    methode: { titre: 'Théorème de Pythagore', formule: [b`BC^2 = AB^2 + AC^2`] },
    etapes: [
      {
        titre: 'Repérer l’hypoténuse',
        lignes: [['C’est le côté opposé à l’angle droit : ', m`[BC]`, '.']],
        visuel: {
          type: 'figure',
          vue: [220, 120],
          largeur: 215,
          traces: [
            { d: 'M70 22 V100 H174', style: 'trait' },
            { d: 'M70 89 H81 V100', style: 'angle' },
            { d: 'M70 22 L174 100', style: 'vert' }
          ],
          etiquettes: [
            { x: 61, y: 108, ...m`A` },
            { x: 61, y: 16, ...m`B` },
            { x: 184, y: 108, ...m`C` },
            { x: 58, y: 61, ancre: 'd', ...m`6\,\text{cm}` },
            { x: 122, y: 112, ...m`8\,\text{cm}` },
            { x: 131, y: 50, ancre: 'g', ton: 'vert', texte: 'hypoténuse' }
          ]
        }
      },
      {
        titre: 'Appliquer le théorème',
        lignes: [[nowrap(b`BC^2 = 6^2 + 8^2`, ' ', m`= 36 + 64 = 100`)]]
      },
      {
        titre: 'Conclure',
        lignes: [[nowrap(m`BC = \sqrt{100} = 10`), ' car ', nowrap(m`BC > 0`, '.')]]
      }
    ],
    resultat: [m`BC = 10`, ' cm.']
  },

  {
    id: 'radioactivite',
    matiere: 'Physique-chimie',
    ton: 'green',
    niveau: 'Terminale · Radioactivité',
    type: 'Type bac',
    fiche: 'Décroissance radioactive : l’essentiel',
    progression: 68,
    xp: 25,
    alt: 'Exercice de physique-chimie de Terminale : la courbe donne le nombre N(t) de noyaux d’iode 131 d’un échantillon ; déterminer le temps de demi-vie. Méthode : à t = t½, il reste la moitié des noyaux, N₀/2. On part de N₀/2 sur l’axe vertical, on rejoint la courbe puis l’axe du temps : t½ ≈ 8 jours. Après 16 jours, il reste N₀/4.',
    enonce: [
      'La courbe donne le nombre ', m`N(t)`, ' de noyaux d’iode 131 d’un échantillon. Déterminer le temps de demi-vie ',
      nowrap(m`t_{1/2}`, '.')
    ],
    methode: { titre: 'Demi-vie', formule: [nowrap(b`N(t_{1/2}) = \dfrac{N_0}{2}`)] },
    etapes: [
      {
        titre: 'Repérer la moitié',
        lignes: [['À ', nowrap(m`t = 0`, ','), ' ', nowrap(m`N = N_0`, ' :'), ' on cherche quand ', nowrap(m`N = \dfrac{N_0}{2}`, '.')]]
      },
      {
        titre: 'Lire la demi-vie sur la courbe',
        visuel: {
          type: 'figure',
          vue: [300, 114],
          largeur: 330,
          // N(t) = N₀ × 2^(−t/8) : x = 36 + 7,5 t (t en jours), y = 96 − 80 × 2^(−t/8).
          traces: [
            { d: 'M36 96 H292', style: 'axe', fleche: true },
            { d: 'M36 96 V6', style: 'axe', fleche: true },
            { d: 'M96 96 v4 M156 96 v4 M216 96 v4', style: 'axe' },
            { d: 'M36 56 H96 V96', style: 'repere' },
            {
              d: 'M36 16.0 L43.5 22.6 L51 28.7 L58.5 34.3 L66 39.4 L73.5 44.1 L81 48.4 L88.5 52.4 L96 56.0 L103.5 59.3 L111 62.4 L118.5 65.2 L126 67.7 L133.5 70.1 L141 72.2 L148.5 74.2 L156 76.0 L163.5 77.7 L171 79.2 L178.5 80.6 L186 81.9 L193.5 83.0 L201 84.1 L208.5 85.1 L216 86.0 L223.5 86.8 L231 87.6 L238.5 88.3 L246 88.9 L253.5 89.5 L261 90.1 L268.5 90.5 L276 91.0',
              style: 'courbe'
            }
          ],
          points: [{ c: [96, 56], ton: 'vert' }],
          etiquettes: [
            { x: 44, y: 7, ancre: 'g', ...m`N(t)` },
            { x: 292, y: 106, ancre: 'd', ...m`t\ (\text{jours})` },
            { x: 30, y: 16, ancre: 'd', ...m`N_0` },
            { x: 30, y: 56, ancre: 'd', ton: 'vert', ...m`\dfrac{N_0}{2}` },
            { x: 102, y: 82, ancre: 'g', ton: 'vert', ...m`t_{1/2}` },
            { x: 96, y: 106, ton: 'vert', ...m`8` },
            { x: 156, y: 106, ton: 'muted', ...m`16` },
            { x: 216, y: 106, ton: 'muted', ...m`24` }
          ]
        }
      },
      {
        titre: 'Conclure',
        lignes: [[nowrap(m`t_{1/2} \approx 8`, ' jours'), ' ; après ', nowrap('16', ' jours'), ', il reste ', nowrap(m`\dfrac{N_0}{4}`, '.')]]
      }
    ],
    resultat: [nowrap(m`t_{1/2} \approx 8`, ' jours'), ' pour l’iode 131.']
  },

  {
    id: 'second-degre',
    matiere: 'Maths',
    ton: 'navy',
    niveau: 'Première · Second degré',
    type: 'Entraînement',
    fiche: 'Second degré : l’essentiel',
    progression: 64,
    xp: 15,
    alt: 'Exercice de Première : résoudre 2x² − 3x − 2 = 0. Méthode : discriminant Δ = b² − 4ac, puis x = (−b ± √Δ) / 2a. Δ = 25, d’où deux solutions : −1/2 et 2, lues aussi sur la parabole.',
    enonce: ['Résoudre ', nowrap(m`2x^2 - 3x - 2 = 0`, '.')],
    methode: {
      titre: 'Discriminant',
      formule: [nowrap(a`\Delta = b^2 - 4ac`), ' puis ', nowrap(b`x = \dfrac{-b \pm \sqrt{\Delta}}{2a}`)]
    },
    etapes: [
      {
        titre: 'Calculer Δ',
        lignes: [
          [nowrap(m`a = 2`, ', ', m`b = -3`, ', ', m`c = -2`)],
          [nowrap(a`\Delta = (-3)^2 - 4 \times 2 \times (-2)`, ' ', m`= 25`)]
        ]
      },
      {
        titre: 'Δ > 0 : deux solutions',
        lignes: [[nowrap(b`x_1 = \dfrac{3 - 5}{4} = -\dfrac{1}{2}`), ' ', nowrap(b`x_2 = \dfrac{3 + 5}{4} = 2`)]]
      },
      {
        titre: 'Lire les solutions sur la courbe',
        visuel: {
          type: 'figure',
          vue: [300, 95],
          largeur: 360,
          // Parabole y = 2x² − 3x − 2 : un arc de Bézier quadratique la représente exactement.
          traces: [
            { d: 'M12 54.6 H290', style: 'axe', fleche: true },
            { d: 'M102.7 93 V4', style: 'axe', fleche: true },
            { d: 'M31.8 5.3 Q147 172.6 262.3 5.3', style: 'courbe' }
          ],
          points: [
            { c: [73.2, 54.6], ton: 'vert' },
            { c: [220.9, 54.6], ton: 'vert' }
          ],
          etiquettes: [
            { x: 286, y: 47, ...m`x` },
            { x: 111, y: 8, ...m`y` },
            { x: 66, y: 68, ancre: 'd', ton: 'vert', ...m`-\dfrac{1}{2}` },
            { x: 228, y: 67, ancre: 'g', ton: 'vert', ...m`2` }
          ]
        }
      }
    ],
    resultat: ['Deux solutions : ', m`S = \left\{ -\tfrac{1}{2}\ ;\ 2 \right\}`, '.']
  },

  {
    id: 'fractions',
    matiere: 'Maths',
    ton: 'navy',
    niveau: '5e · Fractions',
    type: 'Découverte',
    fiche: 'Fractions : l’essentiel',
    progression: 90,
    xp: 40,
    alt: 'Exercice de 5e : calculer 2/3 + 5/6. Méthode : mettre au même dénominateur puis additionner les numérateurs. 2/3 = 4/6, 4/6 + 5/6 = 9/6 = 3/2.',
    enonce: ['Calculer ', nowrap(m`\dfrac{2}{3} + \dfrac{5}{6}`), ' et simplifier le résultat.'],
    methode: { titre: 'Même dénominateur', formule: [nowrap(m`\dfrac{a}{c} + \dfrac{b}{c} = \dfrac{a + b}{c}`)] },
    etapes: [
      {
        titre: 'Écrire avec le même dénominateur',
        lignes: [[nowrap(m`\dfrac{2}{3} = \dfrac{2 \times 2}{3 \times 2} =`, ' ', a`\dfrac{4}{6}`)]]
      },
      {
        titre: 'Additionner les numérateurs',
        lignes: [[nowrap(a`\dfrac{4}{6}`, ' + ', b`\dfrac{5}{6}`, ' ', m`= \dfrac{9}{6}`)]],
        visuel: {
          type: 'figure',
          vue: [300, 80],
          largeur: 390,
          traces: [
            // 12 sixièmes : 4 bleus, 5 verts, 3 vides ; trait épais à chaque unité.
            { d: 'M15 30 h90 v18 h-90 Z', style: 'case-a' },
            { d: 'M105 30 h112.5 v18 h-112.5 Z', style: 'case-b' },
            { d: 'M217.5 30 h67.5 v18 h-67.5 Z', style: 'case' },
            { d: 'M37.5 30 v18 M60 30 v18 M82.5 30 v18 M105 30 v18 M127.5 30 v18 M172.5 30 v18 M195 30 v18 M217.5 30 v18 M240 30 v18 M262.5 30 v18', style: 'fin' },
            { d: 'M15 26 v26 M150 26 v26 M285 26 v26', style: 'unite' }
          ],
          etiquettes: [
            { x: 60, y: 14, ton: 'navy', ...m`\dfrac{4}{6}` },
            { x: 161.25, y: 14, ton: 'vert', ...m`\dfrac{5}{6}` },
            { x: 15, y: 63, ...m`0` },
            { x: 150, y: 63, ...m`1` },
            { x: 217.5, y: 66, ton: 'vert', ...m`\dfrac{9}{6}` },
            { x: 285, y: 63, ...m`2` }
          ]
        }
      },
      {
        titre: 'Simplifier',
        lignes: [[nowrap(m`\dfrac{9}{6} = \dfrac{3 \times 3}{2 \times 3} = \dfrac{3}{2}`)]]
      }
    ],
    resultat: [nowrap(m`\dfrac{2}{3} + \dfrac{5}{6} = \dfrac{3}{2}`), '.']
  },

  {
    id: 'probabilites',
    matiere: 'Maths',
    ton: 'navy',
    niveau: 'Terminale · Probabilités',
    type: 'Problème',
    fiche: 'Probabilités : l’essentiel',
    progression: 78,
    xp: 25,
    alt: 'Exercice de Terminale : 2 % de la population est malade ; le test est positif pour 95 % des malades et 10 % des personnes saines ; calculer P(T). Méthode : probabilités totales sur l’arbre pondéré. P(T) = 0,02 × 0,95 + 0,98 × 0,1 = 0,117.',
    enonce: [
      nowrap('2', ' %'), ' de la population est malade. Le test est positif pour ',
      nowrap('95', ' %'), ' des malades et ', nowrap('10', ' %'), ' des personnes saines. Calculer ', m`P(T)`, '.'
    ],
    methode: {
      titre: 'Probabilités totales',
      formule: [nowrap(m`P(T) =`, ' ', a`P(M \cap T)`, ' + ', b`P(\overline{M} \cap T)`)]
    },
    etapes: [
      {
        titre: 'Construire l’arbre pondéré',
        visuel: {
          type: 'figure',
          vue: [250, 112],
          largeur: 270,
          traces: [
            { d: 'M16 56 L100 26 M124 26 L204 12', style: 'chemin-a' },
            { d: 'M16 56 L100 86 M124 86 L204 72', style: 'chemin-b' },
            { d: 'M124 26 L204 40 M124 86 L204 100', style: 'branche' }
          ],
          points: [{ c: [16, 56], ton: 'navy' }],
          etiquettes: [
            { x: 112, y: 26, ton: 'navy', ...m`M` },
            { x: 112, y: 86, ton: 'vert', ...m`\overline{M}` },
            { x: 212, y: 12, ancre: 'g', ton: 'navy', ...m`T` },
            { x: 212, y: 40, ancre: 'g', ton: 'muted', ...m`\overline{T}` },
            { x: 212, y: 72, ancre: 'g', ton: 'vert', ...m`T` },
            { x: 212, y: 100, ancre: 'g', ton: 'muted', ...m`\overline{T}` },
            { x: 50, y: 32, ...m`0{,}02` },
            { x: 50, y: 82, ...m`0{,}98` },
            { x: 160, y: 10, ...m`0{,}95` },
            { x: 160, y: 43, ton: 'muted', ...m`0{,}05` },
            { x: 160, y: 70, ...m`0{,}1` },
            { x: 160, y: 103, ton: 'muted', ...m`0{,}9` }
          ]
        }
      },
      {
        titre: 'Additionner les deux chemins',
        lignes: [
          [nowrap(m`P(T) =`, ' ', a`0{,}02 \times 0{,}95`, ' + ', b`0{,}98 \times 0{,}1`)],
          [nowrap(m`P(T) = 0{,}019 + 0{,}098`)]
        ]
      }
    ],
    resultat: [m`P(T) = 0{,}117`, ' : ', nowrap('11,7', ' %'), ' des tests sont positifs.']
  }
]
