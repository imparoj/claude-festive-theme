// Renders scenes to PNGs, to look at before publishing. Run from the repository root:
//   node scripts/render.js [scene ...]         (default: every scene)
// Writes renders/<scene>-wide.png (1600x900), -narrow.png (600x900) and -still.png
// (animations removed, as for reduced motion). renders/ is not committed.
const { chromium } = require('playwright')
const fs = require('fs')
const path = require('path')

const root = path.resolve(__dirname, '..')
const all = fs.readdirSync(path.join(root, 'scenes')).filter(d => fs.existsSync(path.join(root, 'scenes', d, 'scene.svg')))
const names = process.argv.slice(2).length ? process.argv.slice(2) : all
const out = path.join(root, 'renders')
fs.mkdirSync(out, { recursive: true })

;(async () => {
  const browser = await chromium.launch()
  for (const name of names) {
    const svg = fs.readFileSync(path.join(root, 'scenes', name, 'scene.svg'), 'utf8')
    const page = (extra) => `<html><body style="margin:0;background:#000"><style>svg{display:block;width:100vw;height:100vh}${extra}</style>${svg}</body></html>`
    const p = await browser.newPage({ viewport: { width: 1600, height: 900 } })
    const errors = []
    p.on('pageerror', e => errors.push(String(e)))
    await p.setContent(page(''))
    await p.waitForTimeout(2500)
    await p.screenshot({ path: path.join(out, `${name}-wide.png`) })
    await p.setViewportSize({ width: 600, height: 900 })
    await p.screenshot({ path: path.join(out, `${name}-narrow.png`) })
    await p.setViewportSize({ width: 1600, height: 900 })
    await p.setContent(page('*{animation:none!important}'))
    await p.waitForTimeout(300)
    await p.screenshot({ path: path.join(out, `${name}-still.png`) })
    await p.close()
    console.log(`${name}: renders/${name}-wide.png, -narrow.png, -still.png${errors.length ? ` (page errors: ${errors.join('; ')})` : ''}`)
  }
  await browser.close()
})()
