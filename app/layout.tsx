import type { Metadata, Viewport } from 'next'
import Script from 'next/script'
import { Source_Sans_3 } from 'next/font/google'
import { SITO_CONFIG as C, URL_SITO } from '@/sito.config'
import './globals.css'
import Rivela from '@/components/Rivela'
import Effetti from '@/components/Effetti'

// Caratteri scaricati al momento della build e serviti dal sito (nessuna richiesta a Google dal browser).
const testo = Source_Sans_3({ subsets: ['latin'], weight: ['400', '500', '600', '700'], display: 'swap', variable: '--f-testo' })

export const metadata: Metadata = {
  metadataBase: new URL(URL_SITO),
  title: { default: 'Investigatore privato: cosa può fare, costi e licenza – Trova Investigatore', template: `%s – ${C.nome}` },
  description: 'Investigatori privati in Italia: cosa possono fare per legge, quanto costano, come verificare la licenza del Prefetto e come si usano le prove, per tipo di indagine e città per città.',
  twitter: { card: 'summary_large_image' },
  robots: C.inCostruzione ? { index: false, follow: false } : undefined,
  openGraph: { siteName: C.nome, locale: 'it_IT', type: 'website' },
  verification: {
    google: process.env.GOOGLE_SITE_VERIFICATION || undefined,
    other: process.env.BING_SITE_VERIFICATION ? { 'msvalidate.01': process.env.BING_SITE_VERIFICATION } : undefined,
  },
}

// Colore della barra del browser sul telefono.
export const viewport: Viewport = { themeColor: '#1e5a73' }

// Chi siamo, in formato leggibile da Google e dai motori AI (schema.org).
const o = C.organizzazione
const ORG = {
  '@context': 'https://schema.org',
  '@graph': [
    {
      '@type': ['Organization', 'LocalBusiness'],
      '@id': URL_SITO + '/#org',
      name: C.nome,
      legalName: o.ragioneSociale || undefined,
      vatID: o.piva || undefined,
      url: URL_SITO + '/',
      email: o.email || undefined,
      telephone: o.telefono || undefined,
      description: C.descrizione,
      areaServed: o.areaServita,
      address: { '@type': 'PostalAddress', streetAddress: o.indirizzo, addressLocality: o.citta, addressCountry: 'IT' },
      makesOffer: C.servizi.map((s) => ({ '@type': 'Offer', itemOffered: { '@type': 'Service', name: s.nome, url: `${URL_SITO}/${s.slug}` } })),
    },
    { '@type': 'WebSite', '@id': URL_SITO + '/#sito', url: URL_SITO + '/', name: C.nome, inLanguage: 'it-IT', publisher: { '@id': URL_SITO + '/#org' } },
  ],
}

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="it" className={testo.variable}>
      <body>
        {/* Animazioni di comparsa: attive solo con JavaScript, il contenuto resta visibile senza. */}
        <script
          dangerouslySetInnerHTML={{
            __html:
              "var d=document.documentElement;d.classList.add('js');addEventListener('keydown',function(e){if(e.key==='Tab')d.classList.add('tastiera')});addEventListener('pointerdown',function(){d.classList.remove('tastiera')})",
          }}
        />
        <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(ORG).replace(/</g, '\\u003c') }} />
        {children}
        <Rivela />
        <Effetti />
        {/* Vercel Web Analytics: senza cookie */}
        <Script src="/_vercel/insights/script.js" strategy="afterInteractive" />
        {/* Cloudflare Web Analytics: statistiche senza cookie */}
        <Script src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{"token": "88ee1fae69a14d0fb1dfdebceb6eb189"}' strategy="afterInteractive" />
      </body>
    </html>
  )
}
