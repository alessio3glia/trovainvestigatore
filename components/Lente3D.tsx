// Lente d'ingrandimento in rilievo: anello metallico, vetro con riflessi, manico ambra con ghiera.
// Sotto il vetro, ingrandita, la spunta della licenza verificata. Solo decorativa (aria-hidden).
// Oscilla piano; con prefers-reduced-motion resta ferma.
export default function Lente3D({ size = 180 }: { size?: number }) {
  return (
    <div className="lente3d" style={{ width: size, height: size }} aria-hidden="true">
      <svg viewBox="0 0 200 200">
        <defs>
          <linearGradient id="l3-anello" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0" stopColor="#ffffff" />
            <stop offset=".35" stopColor="#c7d3d9" />
            <stop offset=".7" stopColor="#6f8591" />
            <stop offset="1" stopColor="#dfe8ec" />
          </linearGradient>
          <radialGradient id="l3-vetro" cx="40%" cy="35%" r="70%">
            <stop offset="0" stopColor="#ffffff" stopOpacity=".95" />
            <stop offset=".6" stopColor="#e3f0f4" stopOpacity=".92" />
            <stop offset="1" stopColor="#a9c7d2" stopOpacity=".95" />
          </radialGradient>
          <linearGradient id="l3-manico" x1="0" y1="0" x2="1" y2="0">
            <stop offset="0" stopColor="#ffd98a" />
            <stop offset=".45" stopColor="#f2b134" />
            <stop offset="1" stopColor="#9a6512" />
          </linearGradient>
          <linearGradient id="l3-ghiera" x1="0" y1="0" x2="1" y2="0">
            <stop offset="0" stopColor="#eef3f5" />
            <stop offset=".5" stopColor="#8a9ea8" />
            <stop offset="1" stopColor="#d5dfe3" />
          </linearGradient>
          <radialGradient id="l3-ombra" cx="50%" cy="50%" r="50%">
            <stop offset="0" stopColor="#14202b" stopOpacity=".35" />
            <stop offset="1" stopColor="#14202b" stopOpacity="0" />
          </radialGradient>
          <clipPath id="l3-clip">
            <circle cx="82" cy="82" r="54" />
          </clipPath>
        </defs>
        <ellipse className="l3-ombra" cx="104" cy="188" rx="74" ry="8" fill="url(#l3-ombra)" />
        <g className="l3-lente">
          <g transform="rotate(-45 82 82)">
            <rect x="72" y="146" width="20" height="56" rx="10" fill="#6b4710" transform="translate(3 3)" opacity=".5" />
            <rect x="72" y="146" width="20" height="56" rx="10" fill="url(#l3-manico)" />
            <rect x="76" y="152" width="4" height="44" rx="2" fill="#fff" opacity=".45" />
            <rect x="74" y="136" width="16" height="16" rx="3" fill="url(#l3-ghiera)" />
          </g>
          <circle cx="85" cy="86" r="68" fill="#14202b" opacity=".18" />
          <circle cx="82" cy="82" r="68" fill="url(#l3-anello)" />
          <circle cx="82" cy="82" r="56" fill="#5b7280" />
          <circle cx="82" cy="82" r="54" fill="url(#l3-vetro)" />
          <g clipPath="url(#l3-clip)">
            <rect x="34" y="50" width="70" height="7" rx="3.5" fill="#1e5a73" opacity=".18" />
            <rect x="34" y="112" width="58" height="7" rx="3.5" fill="#1e5a73" opacity=".18" />
            <path d="M52 84 L72 102 L110 62" fill="none" stroke="#1e5a73" strokeWidth="13" strokeLinecap="round" strokeLinejoin="round" />
            <path d="M52 84 L72 102 L110 62" fill="none" stroke="#276f8c" strokeWidth="5" strokeLinecap="round" strokeLinejoin="round" opacity=".7" />
            <ellipse className="l3-riflesso" cx="60" cy="52" rx="34" ry="16" fill="#fff" opacity=".55" transform="rotate(-30 60 52)" />
            <path d="M118 96 A40 40 0 0 1 96 124" fill="none" stroke="#fff" strokeOpacity=".7" strokeWidth="4" strokeLinecap="round" />
          </g>
          <circle cx="82" cy="82" r="68" fill="none" stroke="#fff" strokeOpacity=".8" strokeWidth="1.5" />
        </g>
      </svg>
    </div>
  )
}
