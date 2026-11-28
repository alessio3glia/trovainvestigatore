// Immagine di condivisione di questa pagina: titolo della pagina sul modello del sito (lib/og.tsx).
import { og } from '@/lib/og'

export { alt, size, contentType } from '@/lib/og'

export default async function Image() {
  return og('L’investigatore giusto, con la licenza giusta', 'Cosa può fare, quanto costa, come verificarlo')
}
