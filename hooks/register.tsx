import type { EngineInterface, Register, ThemeColors, ThemeSetArgs } from 'claude-code'

import { pickScene } from './calendar'
import { localHour, parseOffset, tinted } from './daylight'
import { makeColors } from './make-colors.js'
import { SCENES } from './scenes'
import type { Scene, ScenePalette } from './scenes'

// Pine green and cranberry: the colors of any scene without a palette of its own.
const DEFAULT_PALETTE = {
  roles: { accent: '#d64541', danger: '#e0594f', success: '#4caf72', warning: '#e6b84a', pro: '#8fb8de' },
  light: {
    gray: {
      anchors: {
        'surface-0': '#e9f0e8',
        'surface-1': '#f1f6ef',
        'surface-2': '#f8fbf6',
        'text-primary': '#14291f',
        'text-secondary': '#2f4a3b',
        'text-muted': '#4a6455',
      },
    },
  },
  dark: {
    gray: {
      anchors: {
        'surface-0': '#0f241c',
        'surface-1': '#14302a',
        'surface-2': '#17352c',
        'surface-3': '#1a3a30',
        'text-primary': '#f4efe2',
        'text-secondary': '#d3dccd',
        'text-muted': '#a9bcae',
      },
    },
  },
}

const DEFAULT_COLORS = makeColors({ label: 'Festive', ...DEFAULT_PALETTE }).theme
const colorCache = new Map<string, ThemeColors>()

/** The scene's own palette, or the default when it has none or Desktop would not paint it. */
function colorsFor(scene: string, palette: ScenePalette | undefined): ThemeColors {
  if (palette === undefined) {
    return DEFAULT_COLORS
  }
  const cached = colorCache.get(scene)

  if (cached !== undefined) {
    return cached
  }
  let colors = DEFAULT_COLORS

  try {
    const made = makeColors({ ...(palette as object), label: scene } as Parameters<typeof makeColors>[0])

    if (!made.problems.some(line => line.startsWith("Desktop won't paint"))) {
      colors = made.theme
    }
  } catch {
    // A palette makeColors cannot use falls back to the default colors.
  }
  colorCache.set(scene, colors)

  return colors
}

const AVAILABLE: ReadonlySet<string> = new Set(Object.keys(SCENES))

/** The scene of that name, or undefined for any name scenes/ does not hold. */
function sceneOf(name: string): Scene | undefined {
  return AVAILABLE.has(name) ? SCENES[name] : undefined
}

/** The palette's dark page color, which tints the veil over the scene. */
function tintOf(palette: ScenePalette | undefined): string {
  const dark = (palette as { dark?: { gray?: { anchors?: Record<string, unknown> } } } | undefined)?.dark
  const page = dark?.gray?.anchors?.['surface-0']

  return typeof page === 'string' && /^#[0-9a-fA-F]{6}$/.test(page) ? page : '#0f241c'
}

function look(scene: string): ThemeSetArgs {
  const palette = sceneOf(scene)?.palette

  return {
    colors: colorsFor(scene, palette),
    backdrop: { scene, glass: { blur: 2, tint: tintOf(palette), opacity: 0.35 } },
  }
}

/** What a session shows: `auto` follows the calendar, `off` is the standard look. */
type Choice = { kind: 'auto' } | { kind: 'off' } | { kind: 'scene'; scene: string }

function parseChoice(text: string | undefined): Choice | undefined {
  const word = (text ?? '').trim().toLowerCase()

  if (word === 'auto') {
    return { kind: 'auto' }
  }
  if (word === 'off') {
    return { kind: 'off' }
  }
  if (AVAILABLE.has(word)) {
    return { kind: 'scene', scene: word }
  }

  return undefined
}

/** Applies the choice; answers what now shows, in words. */
async function apply($: EngineInterface, choice: Choice): Promise<string> {
  let scene: string | undefined
  let why = ''

  if (choice.kind === 'scene') {
    scene = choice.scene
  } else if (choice.kind === 'auto') {
    const hemisphere = (await $.env.get('FESTIVE_HEMISPHERE'))?.trim().toLowerCase() === 'south' ? 'south' : 'north'
    const pick = pickScene(await $.clock.now(), AVAILABLE, hemisphere)

    scene = pick?.scene
    why = pick?.holiday ? ` for ${pick.holiday.name}` : pick?.season ? ` for ${pick.season}` : ''
  }
  if (scene === undefined) {
    await $.theme.clear()

    return choice.kind === 'auto' ? "the app's standard look (no scene for today yet)" : "the app's standard look"
  }
  const set = await $.theme.set(look(scene))

  if (!set.isDrawn) {
    $.ui.status(set.reason)
  }

  return `${scene}${why}: ${sceneOf(scene)?.description ?? ''}`
}

function usage(): string {
  const names = Object.keys(SCENES).sort()

  return [
    'Usage: /backdrop auto | off | <scene>',
    "  auto: follow the calendar (holidays and seasons)",
    "  off: the app's standard look",
    ...names.map(name => `  ${name}: ${sceneOf(name)?.description ?? ''}`),
    'Environment settings: FESTIVE_BACKDROP (what new sessions start with; default auto),',
    '  FESTIVE_UTC_OFFSET (your hours from UTC, such as -5, to tint scenes by the time of day),',
    '  FESTIVE_HEMISPHERE (south, to flip the seasons).',
  ].join('\n')
}

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    await $.command.register({
      name: 'backdrop',
      description: 'Switch the background: auto (follows holidays), off, or a scene',
      argumentHint: 'auto | off | <scene>',
    })

    // New sessions start with the environment's choice, else the calendar.
    const choice = parseChoice(await $.env.get('FESTIVE_BACKDROP')) ?? { kind: 'auto' }

    if (choice.kind !== 'off') {
      await apply($, choice)
    }

    return next(e)
  })

  on('command.run', { command: 'backdrop' }, async ($, e) => {
    const choice = parseChoice(e.args)

    if (choice === undefined) {
      return { text: usage() }
    }

    return { text: `Background set to ${await apply($, choice)}.` }
  })

  on('ui.render', { component: 'Backdrop' }, async ($, e, next) => {
    if (e.surface !== 'desktop' && e.surface !== 'mobile') {
      return next(e)
    }
    const scene = sceneOf(e.props.scene)

    if (scene === undefined) {
      return next(e)
    }
    // With a UTC offset set, tint the scene by the person's time of day.
    const offset = parseOffset(await $.env.get('FESTIVE_UTC_OFFSET'))
    const source = offset === undefined ? scene.svg : tinted(scene.svg, localHour(await $.clock.now(), offset))
    const { Svg } = $.ui.resolve(e)

    return <Svg source={source} alt={scene.alt} isInteractive />
  })
}
