import { expect, test } from 'claude-code/testing'
import type { TestBody } from 'claude-code/testing'

// Each hook here stands for the engine: a call on `$` is answered `{ value }`.
// 2026-12-10, inside the Christmas window.
const DEC_10 = Date.parse('2026-12-10T12:00:00Z')
// 2027-07-20: no holiday, and no summer scene yet.
const JUL_20 = Date.parse('2027-07-20T12:00:00Z')

function engine(on: Parameters<TestBody>[1], configured: string | undefined, now = DEC_10) {
  const seen = { scenes: [] as (string | undefined)[], clears: 0 }

  on('command.register', () => ({ value: { command: 'backdrop' } }))
  on('env.get', () => ({ value: configured }))
  on('clock.now', () => ({ value: now }))
  on('theme.set', (_, e) => {
    seen.scenes.push(e.backdrop?.scene)

    return { value: { isDrawn: true, requestId: 'theme' } } as const
  })
  on('theme.clear', () => {
    seen.clears += 1

    return { value: { isDrawn: true, requestId: 'theme' } } as const
  })
  on('session.start', (_, e) => ({ cwd: e.cwd }))

  return seen
}

const START = { cwd: '/', surface: 'desktop', isInteractive: true } as const

// The person typing /backdrop at the prompt.
const typed = (args: string) =>
  ({ command: 'backdrop', args, origin: { kind: 'composer' }, presentation: { isFullscreen: false, columns: 80 } }) as const

test('a new session follows the calendar when nothing is configured', async ($, on) => {
  const seen = engine(on, undefined)

  await $.session.start(START)
  expect(seen.scenes).toEqual(['festive'])
})

test('FESTIVE_BACKDROP chooses the starting scene', async ($, on) => {
  const seen = engine(on, 'snow')

  await $.session.start(START)
  expect(seen.scenes).toEqual(['snow'])
})

test('FESTIVE_BACKDROP=off leaves the standard look alone', async ($, on) => {
  const seen = engine(on, 'off')

  await $.session.start(START)
  expect(seen.scenes).toEqual([])
  expect(seen.clears).toBe(0)
})

test('/backdrop switches scenes and turns the theme off', async ($, on) => {
  const seen = engine(on, undefined)

  await $.session.start(START)
  const snow = await $.command.run(typed('Snow'))
  expect(snow.text).toContain('Background set to snow')
  expect(seen.scenes).toEqual(['festive', 'snow'])

  const off = await $.command.run(typed('off'))
  expect(off.text).toContain("Background set to the app's standard look")
  expect(seen.clears).toBe(1)
})

test('auto shows the standard look when no scene fits the day', async ($, on) => {
  const seen = engine(on, 'auto', JUL_20)

  await $.session.start(START)
  expect(seen.scenes).toEqual([])
  expect(seen.clears).toBe(1)
  const text = (await $.command.run(typed('auto'))).text
  expect(text).toContain('no scene for today yet')
})

test('/backdrop auto names the holiday it follows', async ($, on) => {
  engine(on, 'off')

  await $.session.start(START)
  const text = (await $.command.run(typed('auto'))).text
  expect(text).toContain('Background set to festive for Christmas')
})

test('/backdrop with no or unknown choice shows usage and changes nothing', async ($, on) => {
  const seen = engine(on, undefined)

  await $.session.start(START)
  const blank = await $.command.run(typed(''))
  const wrong = await $.command.run(typed('fireworks'))

  expect(blank.text).toContain('Usage: /backdrop auto | off | <scene>')
  expect(blank.text).toContain('snow:')
  expect(wrong.text).toContain('Usage:')
  expect(seen.scenes).toEqual(['festive'])
})
