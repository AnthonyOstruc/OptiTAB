# Physique-Chimie de Quatrième — analyse avant écriture (24/11/2026)

À relire avant chaque chapitre de 4e. Les exercices sont écrits de zéro (jamais copiés) ;
les sources ci-dessous servent seulement à caler le niveau, le vocabulaire et les types de questions.

## 1. Programme en vigueur

- Programme du cycle 4, BO n° 31 du 30 juillet 2020 : toujours en vigueur en 4e en 2025-2026 et en
  2026-2027 (Éduscol). Le projet du Conseil supérieur des programmes (juillet 2025) n'est PAS publié au BO.
- Repères de progressivité du programme et outil de planification de l'académie de Bordeaux (2020) :
  ce qui revient à la 4e, ce qui est réservé à la 3e.

| Revient à la 4e | Réservé à la 3e (ne pas exiger en 4e) |
|---|---|
| Masse volumique, ρ = m / V (introduite en 4e) | Structure de l'atome (noyau, protons, neutrons, électrons) |
| Composition de l'air, solubilité d'un gaz | Ions, pH lié à H⁺ et OH⁻ |
| Tests de O₂, CO₂, H₂O | Énergie cinétique (expression littérale) |
| Atome insécable, formules (O₂, H₂, N₂, H₂O, CO₂, CH₄, N₂O) | Conservation de l'énergie (pleine maîtrise) |
| Tableau périodique = outil de classement (symboles) | Gravitation universelle (formule) |
| Équation de réaction fournie, cas simples (combustions) | Puissance P = U × I, calcul de consommation |
| Transformation chimique = redistribution des atomes | Fréquence (sons audibles, infrasons, ultrasons) |
| Conservation de la masse | Relativité du mouvement (peut être vue avant) |
| Galaxies, système solaire, distances, année-lumière | Aucun équilibrage d'équation exigé (cycle entier) |
| v = d / t et ses deux autres formes (notion d'inconnue) | |
| Vitesse : direction, sens, valeur ; circulaire uniforme | |
| Force (point d'application, direction, sens, valeur), poids P = m × g | |
| Formes d'énergie (+ chimique), chaîne énergétique, E = P × t simple | |
| Unicité et additivité des intensités ; additivité des tensions, dérivation | |
| Influence d'une résistance ; loi d'Ohm (faite en 4e dans beaucoup de classes) | |
| Son : propagation, milieu matériel, vitesse, d = v × t | |
| Lumière : propagation rectiligne, vitesse, année-lumière | |

Outils mathématiques de 4e : puissances de dix d'exposant entier, notion d'inconnue (on peut demander
d ou t), produit en croix, proportionnalité, lecture de graphique, conversions. Pas de racine carrée,
pas de trigonométrie.

## 2. Sources consultées

- Programme 2020 cycle 4 (Éduscol, BO n° 31 du 30/07/2020) ; « Aide à la construction d'une progression
  en physique-chimie au cycle 4 » (Éduscol, 2016).
- Outil de planification en physique-chimie au cycle 4, académie de Bordeaux (2020) : répartition 5e / 4e / 3e.
- Kartable 4e : 12 cours (atomes et molécules, masse volumique, l'air, transformations et réactions chimiques,
  structure de l'Univers, vitesse, poids, lois de la tension et de l'intensité, résistances, bilans d'énergie,
  propagation de la lumière, propagation du son).
- Manuel Bordas (Regaud-Vento) 4e : 12 chapitres (conservation de la masse, masse volumique « flotte ou coule »,
  air et états de l'eau au niveau moléculaire, combustion du méthane et atome, Univers et puissances de dix,
  cinématique, intensité et court-circuit, tension, énergie, lumière et spectre, son et oreille).
- Manuel Ellipses « Physique-Chimie 4e Tout savoir » (août 2026) : molécules et formules, états au niveau
  microscopique, masse / volume / température, l'air (composition, compressibilité, pression, masse),
  changements d'état, transformations chimiques et combustions (carbone, méthane, triangle du feu,
  conservation de la masse), effet de serre, mouvement et vitesse, actions et interactions, énergie
  (chaîne, rendement), intensité, tension, adaptation, son, lumière (vitesse, lumières invisibles).
- Pass Éducation 4e : composition de l'air, masse volumique, transformations, combustions, Univers,
  actions et interactions, intensité, tension, résistance et loi d'Ohm, signaux sonores, distances avec
  la lumière et le son.
- Cahier de soutien 4e de l'académie de Lille (2020) : glaçons pesés (masse conservée), combustion de
  l'octane (modèles, combustible, bilan), diagramme objet-interactions d'une chaise, force à l'échelle
  (1 cm pour 100 N), radar tronçon (2,7 km en 105 s, vitesse retenue − 5 km/h), chronophotographie d'une
  goutte dans l'huile, branchement du multimètre (COM, V, A, calibres), caractéristique U(I) et pente.

## 3. Les 15 chapitres retenus (ordre de creer_pc_4e.py)

Organisation et transformations de la matière
1. Les molécules et les états de la matière — modèle particulaire (molécules), solide / liquide / gaz au
   niveau microscopique, changements d'état interprétés (masse conservée, volume qui change), corps pur
   et palier de température, mélange.
2. L'air qui nous entoure — composition (≈ 78 % diazote, 21 % dioxygène, 1 % autres), masse d'un litre
   d'air (≈ 1,2 g), compressibilité, pression (hPa, manomètre), modèle particulaire d'un gaz, solubilité
   d'un gaz dans l'eau, pollution.
3. La masse volumique — ρ = m / V, g/cm³, g/mL, g/L, kg/m³, mesure (balance, éprouvette, déplacement
   d'eau), flotter ou couler, liquides superposés, reconnaître un matériau.
4. Les transformations chimiques — réactifs, produits, tests (eau de chaux, sulfate de cuivre anhydre,
   bûchette incandescente), transformation physique ou chimique, conservation de la masse.
5. Atomes, molécules et équations de réaction — atome (modèle insécable), symboles, tableau périodique
   comme outil, formules et modèles moléculaires (couleurs : C noir, H blanc, O rouge, N bleu),
   redistribution des atomes, équation fournie (sans équilibrage exigé).
6. Les combustions — triangle du feu, carbone, méthane, butane, tests des produits, combustion
   incomplète (monoxyde de carbone, danger), sécurité, CO₂ et effet de serre.
7. L'Univers et le système solaire — système solaire, galaxies, ordres de grandeur, puissances de dix,
   unité astronomique, année-lumière, « voir loin, c'est voir dans le passé ».

Mouvement et interactions
8. Décrire un mouvement et calculer une vitesse — trajectoire, rectiligne / circulaire, uniforme /
   accéléré / ralenti, chronophotographie, v = d / t, d = v × t, t = d / v, km/h ↔ m/s, vitesse
   (direction, sens, valeur).
9. Actions mécaniques, forces et poids — contact / distance, diagramme objet-interactions, force
   (point d'application, direction, sens, valeur en N), dynamomètre, flèche à l'échelle, poids
   P = m × g, masse ≠ poids.

L'énergie et ses conversions
10. Sources, formes et conversions d'énergie — formes (électrique, thermique, lumineuse, chimique,
    mouvement), sources renouvelables ou non, chaîne énergétique, appareils qui rejettent du CO₂,
    E = P × t en cas simple (J, Wh, kWh).
11. L'intensité du courant électrique — série / dérivation, ampèremètre (en série, COM, calibre),
    unicité en série, additivité en dérivation (nœuds), court-circuit.
12. La tension électrique — voltmètre (en dérivation), tension d'un générateur, d'un fil, d'un
    interrupteur ouvert, additivité en série, égalité en dérivation.
13. La résistance électrique et la loi d'Ohm — rôle d'une résistance, ohm, ohmmètre, protection d'une
    DEL, caractéristique U(I), U = R × I, adaptation lampe / générateur.

Des signaux pour observer et communiquer
14. Le son : propagation et vitesse — vibration, milieu matériel (pas dans le vide), vitesses (air,
    eau, acier), d = v × t, écho, orage, risques auditifs (décibels).
15. La lumière : propagation et vitesse — sources primaires et objets diffusants, propagation rectiligne,
    rayon lumineux, vitesse (300 000 km/s), année-lumière, lumières invisibles, risques du laser.

## 4. Niveau des exercices (ce qu'on attend d'un élève de 4e)

- Consignes : « Nommer », « Indiquer », « Calculer », « Justifier », « Compléter le schéma »,
  « Choisir », « Proposer un protocole », « Vrai ou faux en justifiant ».
- Calculs à une ou deux étapes, conversions guidées, résultats arrondis raisonnablement.
- Données fournies dans un tableau ou dans l'énoncé (masses volumiques, vitesses, g = 9,8 N/kg ou 10 N/kg
  précisé).
- Contextes du quotidien : cuisine, sport, vélo, trajet, chauffage, bougie, gazinière, chauffe-eau,
  lampe de poche, guirlande, orage, piscine, mer, montgolfière, plongée, fusée, astronomie.
- 10 exercices par chapitre (consigne du 24/11) ; types (pas de « Type brevet » avant la 3e) : Découverte × 3,
  Entraînement × 3, Problème × 2, Synthèse × 2.
- Synthèse = un contexte, plusieurs notions du chapitre (et un rappel d'un chapitre voisin), un tableau de
  données, un choix à justifier, sans dépasser le niveau 4e.

## 5. Images (consigne du propriétaire : plus d'images en 4e et 5e)

- Cours PLUS COURT qu'au lycée et en 3e (question du propriétaire, 24/11 : « un cours un peu plus petit n'est pas
  mieux ? ») : 9 000 à 12 500 caractères, contrôlé par `controle_pedagogie.py` (seuils « collège » pour 4e-pc et 5e-pc).
- Cours : au moins 8 figures (une par notion importante, plus les montages).
- Chaque exercice : une image dans l'énoncé et au moins deux dans le corrigé (une par question visuelle :
  montage, schéma corrigé, graphique annoté, modèle moléculaire, échelle).
- Dessins réalistes et propres : verrerie de chimie (bécher, éprouvette graduée avec ménisque, tube à essai,
  erlenmeyer, flacon, bougie, bec Bunsen), modèles moléculaires compacts en couleurs officielles,
  multimètre avec bornes COM / V / A, circuits normalisés, chronophotographies, astres à l'échelle indiquée.
- Rigueur : forces depuis leur point d'application (poids en G), flèche à l'échelle indiquée, aucune réponse
  dans l'énoncé, aucun texte sur un trait, largeur adaptée au téléphone.

## 6. Pièges à éviter

- Ne pas parler d'ions, de protons, d'électrons ni de pH lié aux ions (3e).
- Pas d'équilibrage exigé : on donne l'équation équilibrée et on fait compter les atomes.
- Masse volumique de l'air ≈ 1,2 g/L (à 20 °C) ; eau 1,0 g/mL = 1 000 kg/m³ = 1 kg/L.
- Vitesse du son dans l'air ≈ 340 m/s ; eau ≈ 1 500 m/s ; acier ≈ 5 000 à 6 000 m/s.
- Lumière : 300 000 km/s = 3 × 10⁸ m/s ; une année-lumière ≈ 9 460 milliards de km ≈ 9,5 × 10¹² km.
- g = 9,8 N/kg sur Terre (10 N/kg si l'énoncé le dit), 1,6 N/kg sur la Lune.
- Ampèremètre en série, voltmètre en dérivation ; le courant entre par A (ou mA) ou V et sort par COM.
- Combustion du méthane : CH₄ + 2 O₂ → CO₂ + 2 H₂O ; du carbone : C + O₂ → CO₂ ;
  du butane : 2 C₄H₁₀ + 13 O₂ → 8 CO₂ + 10 H₂O.
