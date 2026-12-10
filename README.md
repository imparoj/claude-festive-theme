# 🎄 Festive Theme for Claude Code

**A holiday look for Claude Code.** It replaces the plain app background with a moonlit winter night: snow falling at three depths, a Christmas tree with twinkling lights, and Santa's sleigh crossing the moon. Pine-green and cranberry colors run through the whole interface, in both light and dark mode. Switch scenes anytime with `/backdrop`.

**[⬇️ Download festive.plugin](https://github.com/imparoj/claude-festive-theme/raw/main/dist/festive.plugin)** · [Install from GitHub](#install) · [Choose your background](#choose-your-background)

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

## Choose your background

Pick a background the same way you'd switch between light and dark mode. Type a command in any session, and it changes right away:

| Command | Background |
| --- | --- |
| `/backdrop festive` | The full scene: Christmas tree, Santa crossing the moon, and falling snow |
| `/backdrop snow` | A quieter moonlit night with just the falling snow, stars and hills |
| `/backdrop off` | The app's standard look |
| `/backdrop` | Lists the choices |

![The snow scene: a glowing moon over dark hills and a snowy foreground, with soft snow falling and no tree or sleigh](docs/snow.png)

### Choosing the background new sessions start with

New sessions start with the **festive** scene. To start with a different one, set the environment variable `FESTIVE_BACKDROP` to `festive`, `snow` or `off`:

- **Claude Code cloud sessions:** add `FESTIVE_BACKDROP=snow` (for example) to your cloud environment's environment variables.
- **On your own computer:** add it to the `env` block of `~/.claude/settings.json`:

  ```json
  { "env": { "FESTIVE_BACKDROP": "snow" } }
  ```

---

## The colors

![The theme's color palette: dark mode surfaces in deep pine greens with cream text, light mode surfaces in frosted mint with dark green text, and five accent colors: cranberry, red, pine green, gold and frost blue](docs/palette.png)

- **Dark mode** is a pine forest at night: deep green surfaces with warm cream text.
- **Light mode** is frosted mint: pale green-white surfaces with dark pine text.
- **Accents** are shared by both modes. Cranberry is used for links and highlights, pine green for success, gold for warnings, and frost blue for special elements. Code is colored from the same palette, so syntax highlighting feels festive too.

The palette is built with Claude Code's design-system color generator. That keeps every combination readable, including muted text, borders and buttons, not just the main text.

---

## Install

### Download the plugin file

**[⬇️ festive.plugin](https://github.com/imparoj/claude-festive-theme/raw/main/dist/festive.plugin)** is the whole theme in one file, about 35 KB. It's a zip with the plugin's files inside.

- **In the Claude app:** if your app offers uploading a plugin file, upload `festive.plugin` there.
- **With Claude Code on your computer:** unzip it into a folder you keep, for example `~/claude-plugins/festive`, then start Claude Code with that folder:

  ```bash
  claude --plugin-dir ~/claude-plugins/festive
  ```

  To load it in every session, including ones the desktop app starts, add the folder to the `env` block of `~/.claude/settings.json`:

  ```json
  { "env": { "CLAUDE_CODE_PLUGIN_DIRS": "~/claude-plugins/festive" } }
  ```

Installing from GitHub (below) is the easiest way to get updates, because there's no file to keep.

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

If GitHub can't be reached, the session still starts normally, just without the theme. To start sessions with a different background, also set `FESTIVE_BACKDROP` on the environment (see [Choose your background](#choose-your-background)).

---

## Turning it off

For a single session, type `/backdrop off`. To switch back to the standard look for good, uninstall it:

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

- When a session starts, the plugin reads `FESTIVE_BACKDROP`, then calls `$.theme.set(...)` with the color palette and the chosen scene.
- The `/backdrop` command calls `$.theme.set(...)` again with another scene, or `$.theme.clear()` for the standard look.
- When the app draws the background, the plugin answers with the scene. Each scene is a single SVG, animated with plain CSS: about 47 KB for festive and 28 KB for snow.
- [`hooks/make-colors.js`](hooks/make-colors.js) turns a handful of chosen colors into the full set the app needs, about 100 per mode, and checks their contrast.

```
claude-festive-theme/
├── .claude-plugin/
│   ├── plugin.json        # plugin name, version, description
│   └── marketplace.json   # lets people install it from this repo
├── hooks/
│   ├── hooks.json         # points Claude Code at register.tsx
│   ├── register.tsx       # the theme: colors, scene choice and /backdrop
│   ├── scenes.ts          # the scenes, generated by scripts/build-scenes.py
│   ├── backdrop.test.tsx  # tests: run with `claude plugin test .`
│   ├── make-colors.js     # color generator (copied from Claude Code; don't edit)
│   └── make-colors.d.ts
├── scripts/
│   ├── build-scenes.py    # draws the scenes and writes hooks/scenes.ts
│   └── package.sh         # builds dist/festive.plugin
├── dist/
│   └── festive.plugin     # the downloadable plugin
└── docs/                  # images used in this README
```

### Making it your own

- **Colors.** Change the hex values passed to `makeColors` near the top of `register.tsx`.
- **Scenes.** The scenes are drawn by [`scripts/build-scenes.py`](scripts/build-scenes.py). Edit it to recolor the tree, change the speed of the `fly` or `fall` animations, or remove elements you don't want, then rebuild:

  ```bash
  python3 scripts/build-scenes.py
  ```

Then check your changes and rebuild the download:

```bash
claude plugin validate .
claude plugin test .
bash scripts/package.sh
```
