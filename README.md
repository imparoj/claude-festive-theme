# 🎄 Festive Theme for Claude Code

**A holiday look for Claude Code that follows the calendar.** It replaces the plain app background with an animated scene for whichever holiday or season is coming up: Christmas in December, fireworks for New Year's, lanterns for Lunar New Year, and so on through the year. The Christmas scene has snow falling at three depths, a tree with twinkling lights, and Santa's sleigh crossing the moon. The colors of the whole interface follow along. Switch scenes anytime with `/backdrop`.

New holiday scenes are drawn and published automatically ahead of each holiday. See [How new scenes appear](#how-new-scenes-appear).

**[⬇️ Download festive.plugin](https://github.com/imparoj/claude-festive-theme/raw/main/dist/festive.plugin)** · [Install from GitHub](#install) · [Choose your background](#choose-your-background) · [Scene gallery](#scene-gallery)

![Santa's sleigh crossing the moon above a lit Christmas tree, with snow falling](docs/preview.gif)

---

## What it is

Claude Code supports **plugins**, small add-ons that change how it looks or behaves. This is a **theme plugin**. Once installed it changes two things:

1. **The colors of the interface.** Surfaces, text, links, buttons and code highlighting are all re-tinted with a holiday palette.
2. **The background.** Behind the conversation sits an animated scene for the current holiday or season, drawn as lightweight vector art, with no photos or video files.

It doesn't change how Claude works, what it can access, or anything in your projects. It's purely visual.

### Where it shows

| Where you use Claude Code | Does the theme show? |
| --- | --- |
| Claude **desktop app** (Mac / Windows) | ✅ Colors and animated background |
| Claude **mobile app** | ✅ Colors and background |
| Claude Code **cloud sessions** in the app | ✅ When installed in the environment (see below) |
| A **terminal** (`claude` on the command line) | ❌ Terminals can't draw backgrounds or app themes |

---

## The Christmas scene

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

By default the background follows the calendar (`auto`). You can pick a scene yourself the same way you'd switch between light and dark mode. Type a command in any session, and it changes right away:

| Command | Background |
| --- | --- |
| `/backdrop auto` | Follow the calendar: the nearest holiday's scene, otherwise the season's |
| `/backdrop festive` | The Christmas scene: tree, Santa crossing the moon, and falling snow |
| `/backdrop snow` | A quieter moonlit night with just the falling snow |
| `/backdrop <scene>` | Any scene in the [gallery](#scene-gallery) |
| `/backdrop off` | The app's standard look |
| `/backdrop` | Lists every scene |

### Choosing what new sessions start with

New sessions start with `auto`. To start with something else, set the environment variable `FESTIVE_BACKDROP` to `auto`, `off` or a scene name:

- **Claude Code cloud sessions:** add `FESTIVE_BACKDROP` to your cloud environment's environment variables.
- **On your own computer:** add it to the `env` block of `~/.claude/settings.json`:

  ```json
  { "env": { "FESTIVE_BACKDROP": "snow" } }
  ```

### Time of day and hemisphere

Two optional settings, set the same way as `FESTIVE_BACKDROP`:

| Setting | Example | What it does |
| --- | --- | --- |
| `FESTIVE_UTC_OFFSET` | `-5` | Your hours from UTC. The scene is tinted for your time of day: darker late at night, a warm glow along the bottom at dawn and dusk, and a slight lift at midday. The change is smooth, with no sudden jumps. Without this setting there is no tint, because cloud sessions run on UTC and can't know your timezone. |
| `FESTIVE_HEMISPHERE` | `south` | Flips the seasons for the southern hemisphere, so January shows summer. Holidays are unaffected. |

The tint is applied when the background is drawn, so it updates the next time the background redraws, such as in a new session or after `/backdrop`.

---

## The calendar

Each holiday's scene shows for a few days around it. Christmas runs Dec 1–26, Halloween all of October, and Valentine's Day the week before. When two holidays overlap, the nearer one wins. When no holiday scene is up, the season's scene shows instead.

| Month | Holidays |
| --- | --- |
| January | New Year's · Martin Luther King Jr. Day · Lunar New Year (some years) |
| February | Lunar New Year · Valentine's Day · Presidents' Day · Eid al-Fitr (2028) |
| March | Holi · St. Patrick's Day · Eid al-Fitr (2027) · Easter (some years) |
| April | Passover · Easter · Earth Day |
| May | Cinco de Mayo · Mother's Day · Eid al-Adha · Memorial Day |
| June | Pride Month · Father's Day · Juneteenth |
| July | Independence Day |
| September | Labor Day · Rosh Hashanah (some years) |
| October | Rosh Hashanah · Indigenous Peoples' Day · Diwali · Halloween |
| November | Día de los Muertos · Diwali (some years) · Veterans Day · Thanksgiving |
| December | Hanukkah · Christmas · Kwanzaa · New Year's Eve |

Plus a scene for each season: winter, spring, summer and autumn. Dates follow the Gregorian calendar in UTC. Holidays set by lunar calendars are listed year by year in [`hooks/calendar.ts`](hooks/calendar.ts) and kept at least a year ahead.

---

## Scene gallery

Every scene drawn so far. More arrive ahead of each holiday.

<!-- gallery:start -->
| Preview | Scene | Command | What it shows |
| --- | --- | --- | --- |
| <img src="docs/scenes/festive.png" width="320" alt="Snow falling over a moonlit hillside, a lit Christmas tree, and Santa crossing the moon"> | **Christmas** | `/backdrop festive` | Christmas tree, Santa crossing the moon, and falling snow |
| <img src="docs/scenes/kwanzaa.png" width="320" alt="A kinara with three red candles, one black and three green, all lit, on a woven mat beside ears of corn and fruit"> | **Kwanzaa** | `/backdrop kwanzaa` | a kinara with seven glowing candles, corn and fruit on a woven mat |
| <img src="docs/scenes/lunar-new-year.png" width="320" alt="Red lanterns with gold tassels swaying beside a blossoming plum branch under a glowing moon, with golden sparks drifting upward"> | **Lunar New Year** | `/backdrop lunar-new-year` | red lanterns and plum blossom under a golden moon |
| <img src="docs/scenes/mlk-day.png" width="320" alt="White doves flying toward a sunrise at the end of a long open road under a calm dawn sky"> | **Martin Luther King Jr. Day** | `/backdrop mlk-day` | doves in flight toward a quiet sunrise over an open road |
| <img src="docs/scenes/new-year.png" width="320" alt="Gold, pink and blue fireworks bursting over a night city skyline with lit windows and confetti drifting down"> | **New Year** | `/backdrop new-year` | fireworks bursting over a city skyline |
| <img src="docs/scenes/presidents-day.png" width="320" alt="A flag waving on a tall pole beside a columned, domed hall with glowing windows under a calm dusk sky"> | **Presidents' Day** | `/backdrop presidents-day` | a flag waving beside a columned hall at dusk |
| <img src="docs/scenes/snow.png" width="320" alt="Snow falling over a quiet moonlit hillside"> | **Winter night** | `/backdrop snow` | a quiet moonlit night with falling snow |
| <img src="docs/scenes/spring.png" width="320" alt="A blossoming pink tree beside rolling green hills with tulips in the foreground, butterflies drifting by, and petals and a light spring rain falling"> | **Spring** | `/backdrop spring` | a blossoming tree, tulips and butterflies on green hills |
| <img src="docs/scenes/valentines-day.png" width="320" alt="A large glowing heart wrapped in warm fairy lights, with small pink and red hearts floating upward in a deep rose night sky"> | **Valentine's Day** | `/backdrop valentines-day` | a glowing heart wrapped in fairy lights with small hearts floating up |
| <img src="docs/scenes/winter.png" width="320" alt="Green aurora ribbons over a snowy cabin with glowing windows beside a frozen lake, with snow falling"> | **Winter** | `/backdrop winter` | an aurora over a snowy cabin by a frozen lake |
<!-- gallery:end -->

---

## How new scenes appear

A scheduled Claude session runs on a regular timetable. Each run it:

1. Checks which holidays and seasons are coming up in the next ten weeks, and which have no scene yet.
2. Draws up to three of them, following the drawing and respect rules in [MAINTAINING.md](MAINTAINING.md).
3. Runs the compiler, the plugin validator and the tests, renders each new scene, and looks at the renders.
4. Publishes only what passes, straight to `main`. Every Claude Code session that installs from this repository picks it up.

A scene that fails its checks is dropped, and the season's scene shows instead. The same steps can be followed by hand. See [MAINTAINING.md](MAINTAINING.md).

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

If GitHub can't be reached, the session still starts normally, just without the theme. To start sessions with a fixed background instead of the calendar, also set `FESTIVE_BACKDROP` on the environment (see [Choose your background](#choose-your-background)).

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

- When a session starts, the plugin reads `FESTIVE_BACKDROP`, which defaults to `auto`. For `auto`, it asks the calendar in [`hooks/calendar.ts`](hooks/calendar.ts) for today's scene, then calls `$.theme.set(...)` with that scene and its colors.
- The `/backdrop` command calls `$.theme.set(...)` again with another scene, or `$.theme.clear()` for the standard look.
- When the app draws the background, the plugin answers with the scene. Each scene is a single SVG of up to 60 KB, animated with plain CSS. With `FESTIVE_UTC_OFFSET` set, [`hooks/daylight.ts`](hooks/daylight.ts) first adds a tint layer for the time of day.
- [`hooks/make-colors.js`](hooks/make-colors.js) turns a handful of chosen colors into the full set the app needs, about 100 per mode, and checks their contrast.

```
claude-festive-theme/
├── .claude-plugin/
│   ├── plugin.json        # plugin name, version, description
│   └── marketplace.json   # lets people install it from this repo
├── hooks/
│   ├── hooks.json         # points Claude Code at register.tsx
│   ├── register.tsx       # the theme: colors, scene choice and /backdrop
│   ├── calendar.ts        # holidays, their dates, and which scene shows when
│   ├── daylight.ts        # time-of-day tint laid over the scene
│   ├── scenes.ts          # every scene, compiled from scenes/ (generated)
│   ├── *.test.ts(x)       # tests: run with `claude plugin test .`
│   ├── make-colors.js     # color generator (copied from Claude Code; don't edit)
│   └── make-colors.d.ts
├── scenes/<scene>/        # one folder per scene: scene.svg + meta.json
├── scripts/
│   ├── plan.mjs           # what to draw next
│   ├── compile-scenes.py  # checks scenes and writes hooks/scenes.ts
│   ├── render.js          # renders scenes to PNG for checking
│   ├── update-gallery.py  # refreshes the README gallery
│   ├── package.sh         # builds dist/festive.plugin
│   └── draw-original-scenes.py  # drew the festive and snow scenes
├── dist/festive.plugin    # the downloadable plugin (generated)
├── docs/                  # images used in this README
├── MAINTAINING.md         # how scenes are added and published
└── CLAUDE.md              # points Claude sessions at MAINTAINING.md
```

### Making it your own

- **Default colors.** Change `DEFAULT_PALETTE` near the top of `hooks/register.tsx`. A scene can bring its own colors through `palette` in its `meta.json`.
- **Scenes.** Add or edit a folder under `scenes/`. [MAINTAINING.md](MAINTAINING.md) covers the format and the drawing rules.
- **Holidays.** Add or adjust entries in `HOLIDAYS` in `hooks/calendar.ts`.

Then check your changes and rebuild:

```bash
python3 scripts/compile-scenes.py
claude plugin validate .
claude plugin test .
bash scripts/package.sh
```
