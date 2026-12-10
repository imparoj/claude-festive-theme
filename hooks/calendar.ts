// The holiday calendar: which scene a given day gets.
//
// Days are counted in UTC. Each holiday has a main span (the day or days it
// is celebrated) and a window around it when its scene shows: `lead` days
// before and `linger` days after. When several windows hold today, the
// holiday nearest today wins (0 inside its main span); on a tie, the one
// with the shorter main span. A holiday whose scene has not been drawn yet
// is skipped, and the season's scene stands in.
//
// Holidays that follow a lunar or lunisolar calendar have no rule here:
// their dates are listed per year in DATES below, and MAINTAINING.md says
// how they are kept at least a year ahead.

export type Rule =
  | { fixed: readonly [month: number, day: number]; days?: number }
  | { nth: readonly [month: number, weekday: number, n: number] } // weekday 0 = Sunday; n = -1 is the last
  | { easter: number } // days from Western Easter Sunday
  | { table: true } // dates listed in DATES

export type Holiday = {
  id: string // scenes/<scene>/ draws it; also the name /backdrop takes
  name: string
  scene: string
  rule: Rule
  lead: number
  linger: number
}

const holiday = (id: string, name: string, rule: Rule, lead: number, linger = 0, scene = id): Holiday => ({
  id,
  name,
  scene,
  rule,
  lead,
  linger,
})

export const HOLIDAYS: readonly Holiday[] = [
  holiday('new-year', "New Year's", { fixed: [12, 31], days: 2 }, 1, 1),
  holiday('mlk-day', 'Martin Luther King Jr. Day', { nth: [1, 1, 3] }, 2),
  holiday('lunar-new-year', 'Lunar New Year', { table: true }, 3, 14),
  holiday('valentines-day', "Valentine's Day", { fixed: [2, 14] }, 7),
  holiday('presidents-day', "Presidents' Day", { nth: [2, 1, 3] }, 1),
  holiday('eid-al-fitr', 'Eid al-Fitr', { table: true }, 1, 2),
  holiday('holi', 'Holi', { table: true }, 1, 1),
  holiday('st-patricks-day', "St. Patrick's Day", { fixed: [3, 17] }, 7),
  holiday('passover', 'Passover', { table: true }, 2),
  holiday('easter', 'Easter', { easter: 0 }, 7, 1),
  holiday('earth-day', 'Earth Day', { fixed: [4, 22] }, 2),
  holiday('cinco-de-mayo', 'Cinco de Mayo', { fixed: [5, 5] }, 1),
  holiday('mothers-day', "Mother's Day", { nth: [5, 0, 2] }, 3),
  holiday('eid-al-adha', 'Eid al-Adha', { table: true }, 1, 3),
  holiday('memorial-day', 'Memorial Day', { nth: [5, 1, -1] }, 2),
  holiday('pride', 'Pride Month', { fixed: [6, 1], days: 30 }, 0),
  holiday('fathers-day', "Father's Day", { nth: [6, 0, 3] }, 3),
  holiday('juneteenth', 'Juneteenth', { fixed: [6, 19] }, 1),
  holiday('independence-day', 'Independence Day', { fixed: [7, 4] }, 4),
  holiday('labor-day', 'Labor Day', { nth: [9, 1, 1] }, 2),
  holiday('rosh-hashanah', 'Rosh Hashanah', { table: true }, 2),
  holiday('indigenous-peoples-day', "Indigenous Peoples' Day", { nth: [10, 1, 2] }, 1),
  holiday('diwali', 'Diwali', { table: true }, 3, 2),
  holiday('halloween', 'Halloween', { fixed: [10, 31] }, 30),
  holiday('dia-de-los-muertos', 'Día de los Muertos', { fixed: [11, 1], days: 2 }, 1),
  holiday('veterans-day', 'Veterans Day', { fixed: [11, 11] }, 1),
  holiday('thanksgiving', 'Thanksgiving', { nth: [11, 4, 4] }, 6, 1),
  holiday('hanukkah', 'Hanukkah', { table: true }, 1),
  holiday('christmas', 'Christmas', { fixed: [12, 25] }, 24, 1, 'festive'),
  holiday('kwanzaa', 'Kwanzaa', { fixed: [12, 26], days: 7 }, 0),
]

// Main spans of the lunar-calendar holidays, as [first day, last day] in
// YYYY-MM-DD (the last day left out for a one-day holiday). Islamic dates
// are astronomical estimates and can move a day with the moon sighting.
export const DATES: Readonly<Record<string, readonly (readonly [string, string?])[]>> = {
  'lunar-new-year': [['2027-02-06'], ['2028-01-26'], ['2029-02-13']],
  holi: [['2027-03-22'], ['2028-03-11']],
  'eid-al-fitr': [['2027-03-09'], ['2028-02-26']],
  passover: [['2027-04-21', '2027-04-29'], ['2028-04-10', '2028-04-18']],
  'eid-al-adha': [['2027-05-16'], ['2028-05-05']],
  'rosh-hashanah': [['2027-10-01', '2027-10-03'], ['2028-09-20', '2028-09-22']],
  diwali: [['2027-10-29'], ['2028-10-17'], ['2029-11-05']],
  hanukkah: [['2026-12-04', '2026-12-12'], ['2027-12-24', '2028-01-01'], ['2028-12-12', '2028-12-20']],
}

// Seasons, by month (northern hemisphere): the scene when no holiday's is up.
export const SEASONS: readonly { scene: string; months: readonly number[]; fallback?: string }[] = [
  { scene: 'winter', months: [12, 1, 2], fallback: 'snow' },
  { scene: 'spring', months: [3, 4, 5] },
  { scene: 'summer', months: [6, 7, 8] },
  { scene: 'autumn', months: [9, 10, 11] },
]

const MS_PER_DAY = 86_400_000

/** Days since 1970-01-01 (UTC) for a calendar date. */
export function dayNumber(year: number, month: number, day: number): number {
  return Math.floor(Date.UTC(year, month - 1, day) / MS_PER_DAY)
}

function parseDay(text: string): number {
  const [year = 1970, month = 1, day = 1] = text.split('-').map(Number)

  return dayNumber(year, month, day)
}

/** Western (Gregorian) Easter Sunday, by the anonymous Gregorian algorithm. */
export function easterSunday(year: number): number {
  const a = year % 19
  const b = Math.floor(year / 100)
  const c = year % 100
  const d = Math.floor(b / 4)
  const e = b % 4
  const f = Math.floor((b + 8) / 25)
  const g = Math.floor((b - f + 1) / 3)
  const h = (19 * a + b - d - g + 15) % 30
  const i = Math.floor(c / 4)
  const k = c % 4
  const l = (32 + 2 * e + 2 * i - h - k) % 7
  const m = Math.floor((a + 11 * h + 22 * l) / 451)
  const month = Math.floor((h + l - 7 * m + 114) / 31)
  const day = ((h + l - 7 * m + 114) % 31) + 1

  return dayNumber(year, month, day)
}

function nthWeekday(year: number, month: number, weekday: number, n: number): number {
  if (n > 0) {
    const first = dayNumber(year, month, 1)
    const firstWeekday = new Date(first * MS_PER_DAY).getUTCDay()

    return first + ((weekday - firstWeekday + 7) % 7) + (n - 1) * 7
  }
  const last = dayNumber(year, month + 1, 0)
  const lastWeekday = new Date(last * MS_PER_DAY).getUTCDay()

  return last - ((lastWeekday - weekday + 7) % 7)
}

export type Span = { start: number; end: number }

/** The holiday's main spans that start in `year` (none for a year with no listed date). */
export function spansIn(h: Holiday, year: number): Span[] {
  const rule = h.rule

  if ('fixed' in rule) {
    const start = dayNumber(year, rule.fixed[0], rule.fixed[1])

    return [{ start, end: start + (rule.days ?? 1) - 1 }]
  }
  if ('nth' in rule) {
    const day = nthWeekday(year, rule.nth[0], rule.nth[1], rule.nth[2])

    return [{ start: day, end: day }]
  }
  if ('easter' in rule) {
    const day = easterSunday(year) + rule.easter

    return [{ start: day, end: day }]
  }

  return (DATES[h.id] ?? [])
    .filter(([first]) => first.startsWith(`${year}-`))
    .map(([first, last]) => ({ start: parseDay(first), end: parseDay(last ?? first) }))
}

export type Pick = { scene: string; holiday?: Holiday; season?: string }

/**
 * The scene for the day holding `epochMs`, from the scenes that exist.
 * Undefined when neither a holiday nor the season has one: the standard look.
 * `hemisphere` shifts the seasons by half a year; holidays are unaffected.
 */
export function pickScene(
  epochMs: number,
  available: ReadonlySet<string>,
  hemisphere: 'north' | 'south' = 'north',
): Pick | undefined {
  const today = Math.floor(epochMs / MS_PER_DAY)
  const date = new Date(epochMs)
  const year = date.getUTCFullYear()
  let best: { holiday: Holiday; distance: number; length: number } | undefined

  for (const h of HOLIDAYS) {
    if (!available.has(h.scene)) {
      continue
    }
    for (const y of [year - 1, year, year + 1]) {
      for (const span of spansIn(h, y)) {
        if (today < span.start - h.lead || today > span.end + h.linger) {
          continue
        }
        const distance = today < span.start ? span.start - today : today > span.end ? today - span.end : 0
        const length = span.end - span.start + 1

        if (best === undefined || distance < best.distance || (distance === best.distance && length < best.length)) {
          best = { holiday: h, distance, length }
        }
      }
    }
  }
  if (best !== undefined) {
    return { scene: best.holiday.scene, holiday: best.holiday }
  }
  // The seasons are the northern hemisphere's; the south is half a year behind.
  const month = ((date.getUTCMonth() + (hemisphere === 'south' ? 6 : 0)) % 12) + 1
  const season = SEASONS.find(s => s.months.includes(month))

  if (season === undefined) {
    return undefined
  }
  if (available.has(season.scene)) {
    return { scene: season.scene, season: season.scene }
  }
  if (season.fallback !== undefined && available.has(season.fallback)) {
    return { scene: season.fallback, season: season.scene }
  }

  return undefined
}

export type Upcoming = { id: string; name: string; scene: string; showsFrom: string; day: string }

/** Holidays and seasons whose scene starts showing within `days` days of `epochMs`, soonest first. */
export function upcoming(epochMs: number, days: number): Upcoming[] {
  const today = Math.floor(epochMs / MS_PER_DAY)
  const year = new Date(epochMs).getUTCFullYear()
  const iso = (n: number) => new Date(n * MS_PER_DAY).toISOString().slice(0, 10)
  const found: (Upcoming & { from: number })[] = []

  for (const h of HOLIDAYS) {
    for (const y of [year, year + 1]) {
      for (const span of spansIn(h, y)) {
        const from = span.start - h.lead

        if (span.end + h.linger >= today && from <= today + days) {
          found.push({ id: h.id, name: h.name, scene: h.scene, showsFrom: iso(from), day: iso(span.start), from })
        }
      }
    }
  }
  for (const s of SEASONS) {
    for (const y of [year, year + 1]) {
      const from = dayNumber(y, s.months[0] ?? 1, 1)

      if (from + 90 >= today && from <= today + days) {
        found.push({ id: s.scene, name: `${s.scene.charAt(0).toUpperCase()}${s.scene.slice(1)} (season)`, scene: s.scene, showsFrom: iso(from), day: iso(from), from })
      }
    }
  }

  return found.sort((a, b) => a.from - b.from).map(({ from: _from, ...rest }) => rest)
}

/** Years each lunar-calendar holiday has dates for: what to extend before it runs out. */
export function listedYears(): Record<string, number[]> {
  return Object.fromEntries(
    Object.entries(DATES).map(([id, list]) => [id, list.map(([first]) => Number(first.slice(0, 4)))]),
  )
}
