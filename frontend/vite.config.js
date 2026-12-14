import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import { resolve, extname, join } from 'path'
import { existsSync, statSync, createReadStream } from 'fs'
import { spawn } from 'child_process'

// Fichiers dont dépendent les pages gratuites : les pages elles-mêmes (contenu/), le
// générateur (scripts/ressources/), les chiffres et textes du site (src/config/) et les
// styles des contenus. Les dossiers de travail des figures ne comptent pas.
const SOURCES_RESSOURCES = /\/(contenu\/.+\.(md|json|png|svg|pdf)|scripts\/ressources\/[^/]+\.(mjs|js|css)|src\/config\/[^/]+\.js|src\/styles\/(scientific-content|optitab-doc)\.css)$/
const TRAVAIL_FIGURES = /\/(build|__pycache__|planches?)\//

// Pages gratuites toujours à jour pendant « npm run dev » (demande du propriétaire du
// 14/12/2026 : aucun chiffre à refaire à la main). La génération complète (environ une
// minute) tourne en arrière-plan au démarrage, puis 3 s après la dernière modification
// d'une source ; l'ancienne version reste servie pendant ce temps. Une modification faite
// pendant une génération en relance une à la fin.
function regenererRessources(server) {
  const journal = server.config.logger
  let enCours = null
  let encore = false
  let minuteur = null
  const lancer = () => {
    if (enCours) { encore = true; return }
    const debut = Date.now()
    let erreurs = ''
    enCours = spawn(process.execPath, ['scripts/ressources/generer.mjs', '--sortie', '.ressources-local'], { cwd: __dirname, stdio: ['ignore', 'ignore', 'pipe'] })
    enCours.stderr.on('data', (d) => { erreurs += d })
    enCours.on('close', (code) => {
      enCours = null
      const duree = Math.round((Date.now() - debut) / 1000)
      if (code === 0) journal.info(`[ressources] pages gratuites à jour (${duree} s)`, { timestamp: true })
      else journal.warn(`[ressources] pages gratuites non refaites : ${erreurs.trim().split('\n').slice(-3).join(' ')}`, { timestamp: true })
      if (encore) { encore = false; lancer() }
    })
  }
  const planifier = (fichier) => {
    const chemin = fichier.replace(/\\/g, '/')
    if (!SOURCES_RESSOURCES.test(chemin) || TRAVAIL_FIGURES.test(chemin)) return
    clearTimeout(minuteur)
    minuteur = setTimeout(lancer, 3000)
  }
  for (const evenement of ['add', 'change', 'unlink']) server.watcher.on(evenement, planifier)
  server.httpServer?.once('close', () => { clearTimeout(minuteur); enCours?.kill() })
  lancer()
}

// Ressources gratuites en développement : sert les pages statiques générées dans
// .ressources-local (refaites seules, voir regenererRessources), comme l'hébergeur
// le fait en ligne avec le dossier dist.
function ressourcesLocales() {
  const dossier = resolve(__dirname, '.ressources-local')
  const types = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.json': 'application/json', '.xml': 'application/xml', '.txt': 'text/plain; charset=utf-8', '.md': 'text/markdown; charset=utf-8', '.png': 'image/png' }
  return {
    name: 'ressources-locales',
    configureServer(server) {
      regenererRessources(server)
      server.middlewares.use((req, res, next) => {
        const chemin = decodeURIComponent((req.url || '').split('?')[0])
        if (!/^\/(ressources-gratuites\/|blog\/|llms\.txt$|sitemap-(ressources|blog)\.xml$)/.test(chemin)) return next()
        const fichier = join(dossier, chemin.endsWith('/') ? `${chemin}index.html` : chemin)
        if (!existsSync(fichier) || !statSync(fichier).isFile()) return next()
        res.setHeader('Content-Type', types[extname(fichier)] || 'application/octet-stream')
        createReadStream(fichier).pipe(res)
      })
    }
  }
}

// Dossiers de travail rangés dans frontend/ mais qui ne font pas partie du site :
// chantiers des chapitres (plus de 100 000 fichiers), build, ressources générées.
// Les surveiller ou les analyser rendait le premier lancement de « npm run dev »
// très lent (environ 4 minutes avant l'affichage de la première page).
const racine = __dirname.replace(/\\/g, '/')
const horsDuSite = ['cours', 'dist', '.ressources-local'].map(d => `${racine}/${d}/**`)

// https://vitejs.dev/config/
export default defineConfig(({ mode }) => ({
  plugins: [
    vue({
      template: {
        compilerOptions: {
          isCustomElement: tag => tag === 'math-field'
        }
      }
    }),
    ressourcesLocales()
  ],
  resolve: {
    alias: {
      '@': resolve(__dirname, 'src')
    }
  },
  server: {
    port: 3000,
    open: true,
    historyApiFallback: true,
    // Pages générées des ressources gratuites (servies telles quelles), chantiers et build : pas surveillés.
    watch: { ignored: horsDuSite },
    proxy: {
      '/api': {
        // Par défaut en dev, on cible le backend local.
        // Pour utiliser le backend distant en dev, exportez VITE_USE_REMOTE_IN_DEV=true
        target: process.env.VITE_USE_REMOTE_IN_DEV === 'true'
          ? (process.env.VITE_API_URL || 'https://optitab-backend.onrender.com')
          : 'http://127.0.0.1:8000',
        changeOrigin: true,
        secure: false,
        timeout: 900000,
        proxyTimeout: 900000,
      }
    }
  },
  build: {
    outDir: 'dist',
    assetsDir: 'assets',
    sourcemap: false,
    chunkSizeWarningLimit: 5000, // Increase warning limit to 5MB
    rollupOptions: {
      output: {
        manualChunks: {
          // Core framework chunks
          vendor: ['vue', 'vue-router', 'pinia'],

          // UI libraries
          ui: ['@heroicons/vue', 'axios'],

          // Math libraries (split for better caching)
          math: ['mathjax'],
          // mathlive (calculatrice) et html2canvas (outils d'administration) ne sont
          // plus regroupés ici : ils se chargent avec la page qui s'en sert, au lieu
          // d'être préchargés sur toutes les pages.

          // Heavy libraries
          calculator: ['plotly.js-dist-min'],

          // Utility libraries
          marked: ['marked']
        }
      }
    }
  },
  preview: {
    historyApiFallback: true
  },
  // Recherche des dépendances à préparer : uniquement depuis la page du site,
  // pas depuis les centaines de pages HTML des chantiers rangées dans cours/.
  optimizeDeps: {
    entries: ['index.html']
  },
  // Supprime console.* et debugger uniquement en production
  esbuild: mode === 'production' ? { drop: ['console', 'debugger'] } : undefined,
  // Minify agressif en production
  define: {
    __VUE_PROD_DEVTOOLS__: false,
    __VUE_OPTIONS_API__: true,
    __VUE_PROD_HYDRATION_MISMATCH_DETAILS__: false
  }
}))
