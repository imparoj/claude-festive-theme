// What scenes to draw next. Run from the repository root:
//   node --experimental-strip-types scripts/plan.mjs [days ahead, default 75] [YYYY-MM-DD, default today]
import { readdirSync, existsSync } from 'node:fs'
import { pickScene, upcoming, listedYears } from '../hooks/calendar.ts'

const days = Number(process.argv[2] ?? 75)
const now = process.argv[3] ? Date.parse(`${process.argv[3]}T12:00:00Z`) : Date.now()
const scenes = new Set(readdirSync('scenes').filter(d => existsSync(`scenes/${d}/scene.svg`)))
const today = new Date(now).toISOString().slice(0, 10)

const pick = pickScene(now, scenes)
console.log(`Today (${today}) shows: ${pick ? pick.scene : 'the standard look (no scene)'}`)
console.log(`Scenes drawn: ${[...scenes].sort().join(', ')}`)
console.log(`\nComing up in the next ${days} days:`)
const missing = []
for (const u of upcoming(now, days)) {
  const has = scenes.has(u.scene)
  if (!has && !missing.includes(u.scene)) missing.push(u.scene)
  console.log(`  ${has ? 'drawn  ' : 'MISSING'}  ${u.showsFrom}  ${u.name} (scene "${u.scene}", main day ${u.day})`)
}
console.log(`\nTo draw, soonest first: ${missing.length ? missing.join(', ') : 'nothing'}`)

const year = new Date(now).getUTCFullYear()
const short = Object.entries(listedYears()).filter(([, years]) => !years.includes(year + 1))
console.log(short.length
  ? `\nDates to add to DATES in hooks/calendar.ts (no ${year + 1} entry): ${short.map(([id]) => id).join(', ')}`
  : `\nLunar-calendar dates are listed through ${year + 1}.`)
