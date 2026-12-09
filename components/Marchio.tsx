// Il marchio di Trova Investigatore: una lente che inquadra la spunta della licenza verificata,
// con il manico ambra. Lo stesso disegno è nell'icona del sito (app/icon.svg).
export function Segno({ size = 38 }: { size?: number }) {
  return (
    <svg width={size} height={size} viewBox="0 0 48 48" aria-hidden="true" className="segno">
      <rect width="48" height="48" rx="13" fill="var(--c-mare)" />
      <path d="M29.5 29.5 L38 38" stroke="var(--c-acc)" strokeWidth="5.5" strokeLinecap="round" />
      <circle cx="21" cy="21" r="11.5" fill="var(--c-blu)" stroke="#fff" strokeWidth="3.2" />
      <path d="M15.8 21.4 L19.6 25 L26.4 17.6" fill="none" stroke="#fff" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round" />
      <path d="M14.5 15.5 A9 9 0 0 1 20 12.2" fill="none" stroke="#fff" strokeOpacity=".45" strokeWidth="1.6" strokeLinecap="round" />
    </svg>
  )
}

export default function Marchio({ chiaro = false }: { chiaro?: boolean }) {
  return (
    <span className={`marchio-forma${chiaro ? ' chiaro' : ''}`}>
      <Segno />
      <span className="marchio-parole">
        <span className="m1">Trova</span>
        <span className="m2">Investigatore</span>
      </span>
    </span>
  )
}
