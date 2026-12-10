# 🎄 Festive Theme for Claude Code

**A holiday look for Claude Code.** It replaces the plain app background with a moonlit winter night: snow falling at three depths, a Christmas tree with twinkling lights, and Santa's sleigh crossing the moon. Pine-green and cranberry colors run through the whole interface, in both light and dark mode.

![Santa's sleigh crossing the moon above a lit Christmas tree, with snow falling](docs/preview.gif)

---

## What it is

Claude Code supports **plugins**, small add-ons that change how it looks or behaves. This is a **theme plugin**. Once installed it changes two things:

1. **The colors of the interface.** Surfaces, text, links, buttons and code highlighting are all re-tinted with a holiday palette.
2. **The background.** Behind the conversation sits an animated winter scene, drawn as lightweight vector art, with no photos or video files.

It doesn't change how Claude works, what it can access, or anything in your projects. It's purely visual.

### Where it shows

| Where you use Claude Code | Does the theme show? |
| --- | --- |
| Claude **desktop app** (Mac / Windows) | ✅ Colors and animated background |
| Claude **mobile app** | ✅ Colors and background |
| Claude Code **cloud sessions** in the app | ✅ When installed in the environment (see below) |
| A **terminal** (`claude` on the command line) | ❌ Terminals can't draw backgrounds or app themes |

---

## The scene

![The full scene: a large glowing moon with Santa's sleigh silhouetted against it, a decorated Christmas tree with presents on snowy ground, and soft snow falling](docs/hero.png)

- **Night sky.** A deep green-black gradient with faint, slowly twinkling stars.
- **The moon.** Large and softly glowing, with a halo, low on the right.
- **Santa's sleigh.** A silhouette of Santa, his sack and two galloping reindeer. They glide across the moon about once a minute, bobbing gently.
- **Christmas tree.** Six tiers of drooping, shaded boughs with snow on the tips. It's strung with warm white, red and blue lights that each twinkle at their own pace, and topped with a glowing gold star. Wrapped presents sit underneath.
- **Snow.** Soft-edged flakes in three layers. Tiny distant flakes drift slowly, mid-ground flakes fall steadily, and a few large out-of-focus flakes pass close by. Every flake sways as it falls.
- **Landscape.** Rolling hills that fade into the distance, and a snowy foreground.

The tree and moon sit on the right-hand side, so they stay clear of the conversation text in the middle and the message box at the bottom. The app also lays a light tinted veil over the scene to keep text easy to read.

---

## The colors

![The theme's color palette: dark mode surfaces in deep pine greens with cream text, light mode surfaces in frosted mint with dark green text, and five accent colors: cranberry, red, pine green, gold and frost blue](docs/palette.png)

- **Dark mode** is a pine forest at night: deep green surfaces with warm cream text.
- **Light mode** is frosted mint: pale green-white surfaces with dark pine text.
- **Accents** are shared by both modes. Cranberry is used for links and highlights, pine green for success, gold for warnings, and frost blue for special elements. Code is colored from the same palette, so syntax highlighting feels festive too.

The palette is built with Claude Code's design-system color generator. That keeps every combination readable, including muted text, borders and buttons, not just the main text.

---

## Install

### In a terminal session

At the Claude Code prompt:

```
/plugin install festive --marketplace imparoj/claude-festive-theme
```

Answer `y` to add the marketplace, then press Enter to pick the **user** scope. That makes the theme apply to all your sessions.

### From a shell

```bash
claude plugin install festive --marketplace imparoj/claude-festive-theme
```

### In the Claude desktop app

The `/plugin` command doesn't run in the desktop app. Instead:

1. Click **+** next to the prompt box.
2. Choose **Plugins** → **Add marketplace**, and enter `imparoj/claude-festive-theme`.
3. Choose **Add plugin**, then pick **festive**.

### For Claude Code cloud sessions

Cloud sessions start in a fresh container each time, so install the theme from your environment's **setup script**. It then loads automatically in every new session. Add these lines to the setup script:

```bash
if command -v claude >/dev/null 2>&1; then
  claude plugin install festive --marketplace imparoj/claude-festive-theme || echo "festive theme install failed; continuing"
fi
```

If GitHub can't be reached, the session still starts normally, just without the theme.

---

## Turning it off

After the holidays, switch back to the standard look by uninstalling it:

```bash
claude plugin uninstall festive
```

For cloud sessions, also remove the lines above from your environment's setup script.

---

## Accessibility

- **Reduced motion.** If your system asks apps to reduce motion, the scene holds still. Santa stays in front of the moon and the snow stays in place, so it still looks complete.
- **No flashing.** All movement is slow and soft. The lights fade gently instead of blinking.
- **Readable text.** Main text is kept at high contrast on every surface. If you turn on higher contrast or an accessibility font in the app, those settings win over the theme.

---

## How it works

The whole theme is one small code file, [`hooks/register.tsx`](hooks/register.tsx), plus a color helper.

- When a session starts, the plugin calls `$.theme.set(...)` with the color palette and a request for a background scene.
- When the app draws the background, the plugin answers with the winter scene. The scene is a single SVG, about 47 KB, animated with plain CSS.
- [`hooks/make-colors.js`](hooks/make-colors.js) turns a handful of chosen colors into the full set the app needs, about 100 per mode, and checks their contrast.

```
claude-festive-theme/
├── .claude-plugin/
│   ├── plugin.json        # plugin name, version, description
│   └── marketplace.json   # lets people install it from this repo
├── hooks/
│   ├── hooks.json         # points Claude Code at register.tsx
│   ├── register.tsx       # the theme: colors and the winter scene
│   ├── make-colors.js     # color generator (copied from Claude Code; don't edit)
│   └── make-colors.d.ts
└── docs/                  # images used in this README
```

### Making it your own

- **Colors.** Change the hex values passed to `makeColors` near the top of `register.tsx`.
- **Scene.** The scene is the `SCENE` string in `register.tsx`. It's ordinary SVG, so you can recolor the tree, change the speed of the `fly` or `fall` animations, or remove elements you don't want.

Then check your changes with:

```bash
claude plugin validate .
```
