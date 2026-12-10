import { expect, test } from 'claude-code/testing'
import type { TestBody } from 'claude-code/testing'

// Each hook here stands for the engine: a call on `$` is answered `{ value }`.
function engine(on: Parameters<TestBody>[1], configured: string | undefined) {
  const seen = { scenes: [] as (string | undefined)[], clears: 0 }

  on('command.register', () => ({ value: { command: 'backdrop' } }))
  on('env.get', () => ({ value: configured }))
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

test('a new session starts festive when nothing is configured', async ($, on) => {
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
  expect(off.text).toContain('Background set to off')
  expect(seen.clears).toBe(1)
})

test('/backdrop with no or unknown choice shows usage and changes nothing', async ($, on) => {
  const seen = engine(on, undefined)

  await $.session.start(START)
  const blank = await $.command.run(typed(''))
  const wrong = await $.command.run(typed('fireworks'))

  expect(blank.text).toContain('Usage: /backdrop festive | snow | off')
  expect(wrong.text).toContain('Usage:')
  expect(seen.scenes).toEqual(['festive'])
})
