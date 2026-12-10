import type { EngineInterface, Register, ThemeSetArgs } from 'claude-code'

import { makeColors } from './make-colors.js'
import { FESTIVE_SCENE, SNOW_SCENE } from './scenes'

// Pine green and cranberry, with gold accents.
const { theme, problems } = makeColors({
  label: 'Festive',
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
})

// The backdrops /backdrop can switch between. "off" is the app's standard look.
const SCENES = {
  festive: { svg: FESTIVE_SCENE, alt: 'Snow falling over a moonlit hillside, a lit Christmas tree, and Santa crossing the moon' },
  snow: { svg: SNOW_SCENE, alt: 'Snow falling over a quiet moonlit hillside' },
} as const

type Choice = keyof typeof SCENES | 'off'

const CHOICES: readonly Choice[] = ['festive', 'snow', 'off']

const DESCRIPTIONS: Record<Choice, string> = {
  festive: 'Christmas tree, Santa crossing the moon, and falling snow',
  snow: 'a quiet moonlit night with falling snow',
  off: "the app's standard look",
}

const DEFAULT_CHOICE: Choice = 'festive'

function parseChoice(text: string | undefined): Choice | undefined {
  const word = (text ?? '').trim().toLowerCase()

  return CHOICES.find(choice => choice === word)
}

function look(scene: keyof typeof SCENES): ThemeSetArgs {
  return {
    colors: theme,
    backdrop: { scene, glass: { blur: 2, tint: '#0f241c', opacity: 0.35 } },
  }
}

async function apply($: EngineInterface, choice: Choice): Promise<void> {
  if (choice === 'off') {
    await $.theme.clear()

    return
  }
  const set = await $.theme.set(look(choice))

  if (!set.isDrawn) {
    $.ui.status(set.reason)
  }
}

const USAGE = [
  'Usage: /backdrop festive | snow | off',
  ...CHOICES.map(choice => `  ${choice}: ${DESCRIPTIONS[choice]}`),
  'Set FESTIVE_BACKDROP on your environment to choose the one new sessions start with.',
].join('\n')

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    // While you build: the line that would stop Desktop painting this look.
    const unpainted = problems.find(line => line.startsWith("Desktop won't paint"))

    if (unpainted !== undefined) {
      $.ui.toast(unpainted)
    }

    await $.command.register({
      name: 'backdrop',
      description: 'Switch the background: festive, snow or off',
      argumentHint: 'festive | snow | off',
    })

    // New sessions start with the environment's choice, else the festive scene.
    const configured = await $.env.get('FESTIVE_BACKDROP')
    const choice = parseChoice(configured) ?? DEFAULT_CHOICE

    if (choice !== 'off') {
      await apply($, choice)
    }

    return next(e)
  })

  on('command.run', { command: 'backdrop' }, async ($, e) => {
    const choice = parseChoice(e.args)

    if (choice === undefined) {
      return { text: USAGE }
    }
    await apply($, choice)

    return { text: `Background set to ${choice}: ${DESCRIPTIONS[choice]}.` }
  })

  on('ui.render', { component: 'Backdrop' }, ($, e, next) => {
    if (e.surface !== 'desktop' && e.surface !== 'mobile') {
      return next(e)
    }
    const scene = e.props.scene === 'snow' ? SCENES.snow : e.props.scene === 'festive' ? SCENES.festive : undefined

    if (scene === undefined) {
      return next(e)
    }
    const { Svg } = $.ui.resolve(e)

    return <Svg source={scene.svg} alt={scene.alt} isInteractive />
  })
}
