// Time of day: a light tint laid over whatever scene is showing.
//
// The scenes are night scenes. This does not redraw them; it adds a veil
// that darkens them late at night, a warm glow along the bottom at dawn
// and dusk, and a slight lift in the middle of the day. Every value blends
// smoothly between the keyframes, so there are no sudden changes.
//
// The hour comes from the clock plus a UTC offset in hours, because
// sessions in the cloud run on UTC and know nothing of the person's
// timezone. With no offset given there is no tint.

type Key = {
  hour: number
  veil: string // color laid over the whole scene
  veilOpacity: number
  glow: string // color of the glow along the bottom
  glowOpacity: number
}

// Hours are local, 0 to 24. The first and last keyframes match, so the day wraps.
const KEYS: readonly Key[] = [
  { hour: 0, veil: '#030a10', veilOpacity: 0.22, glow: '#ff9b66', glowOpacity: 0 },
  { hour: 5, veil: '#030a10', veilOpacity: 0.22, glow: '#ff9b66', glowOpacity: 0 },
  { hour: 7, veil: '#1b2a3a', veilOpacity: 0.05, glow: '#ff9b66', glowOpacity: 0.36 },
  { hour: 9.5, veil: '#a9cbd2', veilOpacity: 0.1, glow: '#ffd7a8', glowOpacity: 0 },
  { hour: 15.5, veil: '#a9cbd2', veilOpacity: 0.1, glow: '#ffd7a8', glowOpacity: 0 },
  { hour: 17.5, veil: '#3a2040', veilOpacity: 0.06, glow: '#ff7d5c', glowOpacity: 0.4 },
  { hour: 19.5, veil: '#030a10', veilOpacity: 0.18, glow: '#ff7d5c', glowOpacity: 0.05 },
  { hour: 22, veil: '#030a10', veilOpacity: 0.22, glow: '#ff7d5c', glowOpacity: 0 },
  { hour: 24, veil: '#030a10', veilOpacity: 0.22, glow: '#ff9b66', glowOpacity: 0 },
]

const mix = (a: number, b: number, t: number) => a + (b - a) * t

function mixColor(a: string, b: string, t: number): string {
  const channel = (hex: string, at: number) => Number.parseInt(hex.slice(at, at + 2), 16)
  const out = [1, 3, 5].map(at => Math.round(mix(channel(a, at), channel(b, at), t)))

  return `#${out.map(n => n.toString(16).padStart(2, '0')).join('')}`
}

/** The local hour (0 to 24, fractional) for a UTC time and an offset in hours. */
export function localHour(epochMs: number, utcOffsetHours: number): number {
  const msPerHour = 3_600_000
  const hour = (((epochMs / msPerHour + utcOffsetHours) % 24) + 24) % 24

  return hour
}

export type Tint = { veil: string; veilOpacity: number; glow: string; glowOpacity: number }

/** The blend of the two keyframes around `hour`. */
export function tintAt(hour: number): Tint {
  const h = ((hour % 24) + 24) % 24
  let before = KEYS[0] as Key
  let after = KEYS[KEYS.length - 1] as Key

  for (let i = 0; i < KEYS.length - 1; i++) {
    const a = KEYS[i] as Key
    const b = KEYS[i + 1] as Key

    if (h >= a.hour && h <= b.hour) {
      before = a
      after = b
      break
    }
  }
  const span = after.hour - before.hour
  const t = span === 0 ? 0 : (h - before.hour) / span

  return {
    veil: mixColor(before.veil, after.veil, t),
    veilOpacity: mix(before.veilOpacity, after.veilOpacity, t),
    glow: mixColor(before.glow, after.glow, t),
    glowOpacity: mix(before.glowOpacity, after.glowOpacity, t),
  }
}

const round = (n: number) => Math.round(n * 1000) / 1000

/** The SVG layers for a tint, ready to go just before a scene's closing tag. */
export function overlay(tint: Tint): string {
  const layers: string[] = []

  if (tint.veilOpacity > 0.004) {
    layers.push(`<rect width="1600" height="900" fill="${tint.veil}" opacity="${round(tint.veilOpacity)}"/>`)
  }
  if (tint.glowOpacity > 0.004) {
    layers.push(
      `<defs><linearGradient id="tod-glow" x1="0" y1="0" x2="0" y2="1">` +
        `<stop offset="0" stop-color="${tint.glow}" stop-opacity="0"/>` +
        `<stop offset="1" stop-color="${tint.glow}" stop-opacity="${round(tint.glowOpacity)}"/>` +
        `</linearGradient></defs><rect y="380" width="1600" height="520" fill="url(#tod-glow)"/>`,
    )
  }

  return layers.join('')
}

/** The scene with the time-of-day layers added before its closing </svg>. */
export function tinted(svg: string, hour: number): string {
  const layers = overlay(tintAt(hour))
  const end = svg.lastIndexOf('</svg>')

  return layers === '' || end === -1 ? svg : `${svg.slice(0, end)}${layers}${svg.slice(end)}`
}

/** A UTC offset in hours from a setting like "-5" or "5.5"; undefined when unset or not a sensible number. */
export function parseOffset(text: string | undefined): number | undefined {
  if (text === undefined || text.trim() === '') {
    return undefined
  }
  const value = Number(text.trim())

  return Number.isFinite(value) && value >= -12 && value <= 14 ? value : undefined
}
