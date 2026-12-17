# Maintaining the scenes

This repository is kept up to date by a scheduled Claude session. Every run, it draws the scenes for the next holidays and seasons and publishes them directly to `main`. Every new Claude Code cloud session installs the latest `main`, so **what you push goes live without review**. These rules exist so that is safe.

A person can follow the same steps by hand.

## One run, step by step

### 1. See what's needed

```bash
node --experimental-strip-types scripts/plan.mjs 75
```

This prints what shows today, every holiday and season starting in the next 75 days, which of them have no scene yet (`MISSING`), and whether any lunar-calendar holiday needs next year's dates.

### 2. Keep the lunar-calendar dates a year ahead

Lunar New Year, Holi, Eid al-Fitr, Eid al-Adha, Passover, Rosh Hashanah, Diwali and Hanukkah have no fixed rule. Their dates are listed in `DATES` in [`hooks/calendar.ts`](hooks/calendar.ts). If `plan.mjs` says any of them has no entry for next year:

- Look the date up with web search, and confirm it in **at least two independent sources**: an official or religious calendar, plus a reputable reference.
- Add it in the same format: the first day of the main celebration, and the last day if it lasts several days.
- If sources disagree by a day, use the date most sources give.
- Never remove past entries, and never change an entry that's already listed unless the sources clearly show it's wrong.

### 3. Draw the missing scenes, soonest first

Draw **at most 3 scenes per run**, starting with the soonest `MISSING` one. Seasons count too: `winter`, `spring`, `summer`, `autumn`. Don't redraw a scene that already exists.

Each scene is a folder named after the scene in `plan.mjs`'s output, for example `scenes/new-year/`:

| File | What it holds |
| --- | --- |
| `scene.svg` | The backdrop: one self-contained SVG, animated with CSS |
| `meta.json` | `label` (short title), `description` (one line, lowercase start, shown by `/backdrop`), `alt` (what the picture shows, for screen readers), and optionally `palette` |
| `draw.py` | Optional: the script that wrote `scene.svg`, so it can be redrawn later |

`scripts/draw-original-scenes.py` is a worked example of drawing a scene in code: gradients, layered shapes, soft glows, and snow in three depths. Aim for that level of finish or better. The scene should look illustrated and polished, never like clip art.

#### Drawing rules

The compiler enforces the ones marked ✱. The rest are up to you, and they matter just as much.

- ✱ The root is `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" preserveAspectRatio="xMaxYMax slice">`.
- ✱ Pure vector. No `<image>`, fonts, links (`href`), scripts, `<foreignObject>`, external or `data:` URLs, CDATA, or event attributes. Keep the scene under 85,000 characters; the compiler refuses over 90,000.
- ✱ Comments are plain words: no `<` or `--` inside `<!-- -->`, and no `@` or `(` inside CSS comments.
- Quote every attribute value.
- **Composition.** Put the subject in the **right third and lower right**. The conversation text sits in the middle and the message box at the bottom, so keep the middle calm. Narrow windows crop from the left, so anything important must sit right of x≈1000. The compiler also shrinks every scene toward the bottom right in portrait windows (everything after the first full-size background `<rect>`), so keep that `<rect>` first and the subject right of x≈850.
- **Mostly dark.** Keep the background mostly dark, like the original scenes, so the app's text stays readable over it. A light scene needs a light `palette` (see below).
- **Motion is slow and gentle.** Use CSS animations in the SVG's own `<style>`, with loops no faster than about 2 seconds. Nothing may flash: no spot may swing between light and dark, or between two colors, more than 3 times a second. No strobing and no fast sparkles.
- **Reduced motion.** With animation removed, the scene must still look finished. Give every moving part a sensible resting place in the plain markup.
- **No text** in the scene, so there's nothing to misspell or translate.

#### Respect and safety

These scenes go live for everyone without review, so stay well within these lines:

- **Religious and cultural holidays** (Diwali, Hanukkah, Eid, Passover, Rosh Hashanah, Lunar New Year, Holi, Día de los Muertos, Kwanzaa, Easter, Christmas): use widely accepted, celebratory symbols. Examples: diyas and rangoli for Diwali, a menorah and dreidel for Hanukkah, a crescent moon and lanterns for Eid, red lanterns for Lunar New Year, colored powder clouds for Holi, marigolds and papel picado for Día de los Muertos, the kinara for Kwanzaa. **Never** depict deities, prophets or religious figures. No caricatures, stereotypes or costumes of people, and no mixing of one tradition's symbols into another's.
- **Solemn days** (Memorial Day, Veterans Day, MLK Day, Juneteenth): quiet and respectful. Flags, poppies, sunrise, open sky, doves. No weapons, battle scenes or violence. No likeness of any real person.
- **Never** depict real people, trademarked characters, logos, brands or sports teams. No political messaging.
- Keep everything family-friendly. Halloween can be spooky-cute (pumpkins, bats, a moon), never gory.

#### Palette (optional)

By default a scene uses the pine-green-and-cranberry colors. A scene that wants its own, such as orange for Halloween or pastels for spring, adds `palette` to `meta.json`. It uses the same shape as `DEFAULT_PALETTE` in `hooks/register.tsx`, with `roles`, `light` and `dark`.

- Every color is six-digit hex.
- `light.gray.anchors` and `dark.gray.anchors` need at least `surface-0` and `text-primary`.
- In dark mode, `surface-0` is the darkest surface, and each later surface is the same or lighter.
- Keep `text-primary` at 7:1 contrast or better on every surface.

The compiler runs every palette through `makeColors` and refuses one the desktop app wouldn't paint.

### 4. Check everything

All of these must pass before anything is published:

```bash
python3 scripts/compile-scenes.py
claude plugin validate .
claude plugin test .
node scripts/render.js <scene> [<scene> ...]
```

Then **look at the renders**, opening each PNG in `renders/`: `-wide`, `-narrow` and `-still`. Check that:

- the subject is visible and recognizable in the wide and narrow renders
- the middle and bottom are calm enough for text
- the still render looks finished
- nothing looks broken, blank, garish or off-topic

If a scene fails any check and two attempts don't fix it, **delete its folder and don't publish it.** The calendar falls back to the season's scene, so a missing scene is always better than a bad one.

### 5. Publish

```bash
python3 scripts/compile-scenes.py
python3 scripts/update-gallery.py
bash scripts/package.sh
```

Then:

1. Raise the patch version in `.claude-plugin/plugin.json`, for example `0.3.0` → `0.3.1`.
2. Commit with a message naming the scenes and any dates added, such as `Add new-year and kwanzaa scenes`.
3. Push to `main` with a plain `git push`.

**Only change these files:**

- `scenes/**`
- `hooks/scenes.ts` (generated)
- `DATES` in `hooks/calendar.ts`
- the version in `.claude-plugin/plugin.json`
- `dist/festive.plugin` (generated)
- `docs/scenes/*.png` (generated)
- the gallery table in `README.md` (generated)

Never force-push, rewrite history, delete other scenes, or change the plugin's code, tests or this file. Those changes are for a person to make.

If there was nothing to draw and no dates to add, change nothing and push nothing.

### 6. Report

End the run with a short summary: what was drawn, what dates were added, anything skipped and why, and the commit pushed.
