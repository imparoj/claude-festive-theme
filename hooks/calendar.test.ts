import { expect, test } from 'claude-code/testing'

import { DATES, HOLIDAYS, dayNumber, easterSunday, pickScene, spansIn } from './calendar'

const at = (date: string) => Date.parse(`${date}T12:00:00Z`)
const scenes = (...names: string[]) => new Set(names)
const holidayNamed = (id: string) => HOLIDAYS.find(h => h.id === id)!

test('Easter falls on the right Sunday', async () => {
  expect(easterSunday(2026)).toBe(dayNumber(2026, 4, 5))
  expect(easterSunday(2027)).toBe(dayNumber(2027, 3, 28))
  expect(easterSunday(2028)).toBe(dayNumber(2028, 4, 16))
})

test('weekday rules land on the right day', async () => {
  expect(spansIn(holidayNamed('thanksgiving'), 2027)[0]?.start).toBe(dayNumber(2027, 11, 25))
  expect(spansIn(holidayNamed('memorial-day'), 2027)[0]?.start).toBe(dayNumber(2027, 5, 31))
  expect(spansIn(holidayNamed('mothers-day'), 2027)[0]?.start).toBe(dayNumber(2027, 5, 9))
  expect(spansIn(holidayNamed('labor-day'), 2027)[0]?.start).toBe(dayNumber(2027, 9, 6))
})

test('every holiday is listed once and every table holiday has dates', async () => {
  const ids = HOLIDAYS.map(h => h.id)
  expect(new Set(ids).size).toBe(ids.length)
  for (const h of HOLIDAYS) {
    if ('table' in h.rule) {
      expect((DATES[h.id] ?? []).length > 0).toBe(true)
    }
  }
})

test('the nearest holiday with a scene wins', async () => {
  // Hanukkah 2026 runs Dec 4-12, inside the Christmas window.
  expect(pickScene(at('2026-12-10'), scenes('festive'))?.scene).toBe('festive')
  expect(pickScene(at('2026-12-10'), scenes('festive', 'hanukkah'))?.scene).toBe('hanukkah')
  expect(pickScene(at('2026-12-20'), scenes('festive', 'hanukkah'))?.scene).toBe('festive')
  // New Year's beats Kwanzaa on its own days, by its shorter span.
  expect(pickScene(at('2026-12-31'), scenes('festive', 'kwanzaa', 'new-year'))?.scene).toBe('new-year')
  expect(pickScene(at('2026-12-28'), scenes('festive', 'kwanzaa', 'new-year'))?.scene).toBe('kwanzaa')
  // Father's Day beats Pride Month on its day, Pride the rest of June.
  expect(pickScene(at('2027-06-20'), scenes('pride', 'fathers-day'))?.scene).toBe('fathers-day')
  expect(pickScene(at('2027-06-08'), scenes('pride', 'fathers-day'))?.scene).toBe('pride')
})

test('with no holiday scene, the season stands in', async () => {
  expect(pickScene(at('2027-01-08'), scenes('festive', 'snow'))?.scene).toBe('snow')
  expect(pickScene(at('2027-01-08'), scenes('snow', 'winter'))?.scene).toBe('winter')
  expect(pickScene(at('2027-07-20'), scenes('festive', 'snow'))).toBe(undefined)
  expect(pickScene(at('2027-07-20'), scenes('summer'))?.scene).toBe('summer')
})
