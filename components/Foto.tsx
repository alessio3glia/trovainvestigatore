import { type Foto as TFoto, srcFoto, srcsetFoto } from '@/lib/foto'

// Fotografia da Wikimedia Commons con srcset; il ritaglio lo decide il contenitore (object-fit nel CSS).
export default function Foto({ f, sizes = '100vw', prima = false, className = 'foto' }: { f: TFoto; sizes?: string; prima?: boolean; className?: string }) {
  return (
    // eslint-disable-next-line @next/next/no-img-element
    <img
      className={className}
      src={srcFoto(f)}
      srcSet={srcsetFoto(f)}
      sizes={sizes}
      width={f.w}
      height={f.h}
      alt={f.alt}
      loading={prima ? 'eager' : 'lazy'}
      fetchPriority={prima ? 'high' : undefined}
      decoding="async"
      style={f.posizione ? { objectPosition: f.posizione } : undefined}
    />
  )
}
