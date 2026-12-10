import { expect, test } from 'claude-code/testing'

import { pickScene } from './calendar'
import { localHour, overlay, parseOffset, tintAt, tinted } from './daylight'

const at = (date: string) => Date.parse(`${date}T12:00:00Z`)

test('the local hour follows the UTC offset and wraps around midnight', async () => {
  const noonUtc = at('2027-03-01')
  expect(localHour(noonUtc, 0)).toBe(12)
  expect(localHour(noonUtc, -5)).toBe(7)
  expect(localHour(noonUtc, 14)).toBe(2)
  expect(localHour(noonUtc, -12)).toBe(0)
  expect(localHour(noonUtc, 5.5)).toBe(17.5)
})

test('night darkens, dusk glows, midday lifts, and the day wraps', async () => {
  const night = tintAt(2)
  const dusk = tintAt(17.5)
  const noon = tintAt(12)
  expect(night.veilOpacity).toBeGreaterThan(noon.veilOpacity)
  expect(night.glowOpacity).toBe(0)
  expect(dusk.glowOpacity).toBeGreaterThan(0.3)
  expect(noon.glowOpacity).toBe(0)
  expect(tintAt(0)).toEqual(tintAt(24))
  expect(tintAt(-3)).toEqual(tintAt(21))
})

test('the tint blends smoothly with no jumps', async () => {
  let last = tintAt(0).veilOpacity
  for (let hour = 0.1; hour <= 24; hour += 0.1) {
    const now = tintAt(hour).veilOpacity
    expect(Math.abs(now - last)).toBeLessThan(0.05)
    last = now
  }
})

test('the layers go in before the closing tag and leave a bare scene alone', async () => {
  const svg = '<svg viewBox="0 0 1600 900"><rect width="1600" height="900"/></svg>'
  const dusk = tinted(svg, 17.5)
  expect(dusk.startsWith(svg.slice(0, -6))).toBe(true)
  expect(dusk.endsWith('</svg>')).toBe(true)
  expect(dusk).toContain('tod-glow')
  expect(overlay({ veil: '#000000', veilOpacity: 0, glow: '#000000', glowOpacity: 0 })).toBe('')
})

test('the UTC offset setting accepts sensible numbers only', async () => {
  expect(parseOffset(undefined)).toBe(undefined)
  expect(parseOffset('')).toBe(undefined)
  expect(parseOffset('-5')).toBe(-5)
  expect(parseOffset(' 5.5 ')).toBe(5.5)
  expect(parseOffset('banana')).toBe(undefined)
  expect(parseOffset('40')).toBe(undefined)
})

test('the southern hemisphere is half a year behind for seasons, not for holidays', async () => {
  const all = new Set(['winter', 'summer', 'autumn', 'spring'])
  expect(pickScene(at('2027-01-20'), all)?.scene).toBe('winter')
  expect(pickScene(at('2027-01-20'), all, 'south')?.scene).toBe('summer')
  expect(pickScene(at('2027-07-20'), all, 'south')?.scene).toBe('winter')
  const holidays = new Set(['winter', 'summer', 'festive'])
  expect(pickScene(at('2026-12-20'), holidays, 'south')?.scene).toBe('festive')
})
