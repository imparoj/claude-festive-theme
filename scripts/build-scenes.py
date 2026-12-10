"""Builds the backdrop scenes into hooks/scenes.ts.

Run from the repository root:  python3 scripts/build-scenes.py

Each scene is one SVG string. "festive" has the tree and Santa's sleigh;
"snow" is the same moonlit night with only the snow, stars and hills.
"""
import math
import pathlib
import random

W, H = 1600, 900


def f(v):
    return f'{v:.1f}'.rstrip('0').rstrip('.')


def build(with_tree, with_santa):
    random.seed(11)
    # ---------- defs ----------
    defs = (
        '<defs>'
        '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0" stop-color="#06141a"/><stop offset=".55" stop-color="#0c2427"/><stop offset="1" stop-color="#16342f"/>'
        '</linearGradient>'
        '<radialGradient id="moon" cx=".42" cy=".4" r=".65">'
        '<stop offset="0" stop-color="#fffbea"/><stop offset=".7" stop-color="#f3ecd2"/><stop offset="1" stop-color="#dcd3b4"/>'
        '</radialGradient>'
        '<radialGradient id="halo"><stop offset="0" stop-color="#f6f0d8" stop-opacity=".35"/><stop offset=".45" stop-color="#f6f0d8" stop-opacity=".1"/><stop offset="1" stop-color="#f6f0d8" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="fk"><stop offset="0" stop-color="#fff"/><stop offset=".45" stop-color="#fff" stop-opacity=".85"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="bk"><stop offset="0" stop-color="#fff" stop-opacity=".5"/><stop offset=".6" stop-color="#fff" stop-opacity=".25"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="warm"><stop offset="0" stop-color="#ffe7a8" stop-opacity=".95"/><stop offset=".3" stop-color="#ffc861" stop-opacity=".45"/><stop offset="1" stop-color="#ffb347" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="red"><stop offset="0" stop-color="#ffb0a0" stop-opacity=".95"/><stop offset=".3" stop-color="#ff5a46" stop-opacity=".45"/><stop offset="1" stop-color="#ff3b30" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="blue"><stop offset="0" stop-color="#d8efff" stop-opacity=".95"/><stop offset=".3" stop-color="#6cc0ff" stop-opacity=".45"/><stop offset="1" stop-color="#3d9bff" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="starglow"><stop offset="0" stop-color="#fff3c4" stop-opacity=".9"/><stop offset=".25" stop-color="#ffd76a" stop-opacity=".35"/><stop offset="1" stop-color="#ffd76a" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="pine" x1="0" y1="0" x2="1" y2="0">'
        '<stop offset="0" stop-color="#2c6b47"/><stop offset=".45" stop-color="#1d5236"/><stop offset="1" stop-color="#0c2a1c"/>'
        '</linearGradient>'
        '<linearGradient id="pineShade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></linearGradient>'
        '<linearGradient id="snowg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9f1f2"/><stop offset="1" stop-color="#a9bfc4"/></linearGradient>'
        '<linearGradient id="hill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b5a5c"/><stop offset="1" stop-color="#1c3436"/></linearGradient>'
        '<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff0b0"/><stop offset=".5" stop-color="#f2c14e"/><stop offset="1" stop-color="#b9862a"/></linearGradient>'
        '<linearGradient id="boxR" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#b8322b"/><stop offset="1" stop-color="#7a1d19"/></linearGradient>'
        '<linearGradient id="boxB" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2f6f9e"/><stop offset="1" stop-color="#1b4466"/></linearGradient>'
        '<linearGradient id="boxG" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e8dcc0"/><stop offset="1" stop-color="#a99a78"/></linearGradient>'
        '</defs>'
    )

    style = (
        '<style>'
        '.fa{animation:fall linear infinite}'
        '@keyframes fall{from{transform:translateY(var(--a))}to{transform:translateY(calc(var(--a) + 960px))}}'
        '.sw{animation:sway ease-in-out infinite alternate}'
        '@keyframes sway{from{transform:translateX(-14px)}to{transform:translateX(14px)}}'
        '.tw{animation:tw 3.2s ease-in-out infinite}'
        '@keyframes tw{50%{opacity:.35}}'
        '.st{animation:st 5s ease-in-out infinite}'
        '@keyframes st{50%{opacity:.25}}'
        '.fly{animation:fly 55s linear infinite}'
        '@keyframes fly{from{transform:translate(-1500px,70px)}to{transform:translate(700px,-70px)}}'
        '.bob{animation:bob 2.6s ease-in-out infinite alternate}'
        '@keyframes bob{from{transform:translateY(-3px)}to{transform:translateY(3px)}}'
        '</style>'
    )

    parts = [defs, style, f'<rect width="{W}" height="{H}" fill="url(#sky)"/>']

    # ---------- stars ----------
    stars = []
    for i in range(55):
        x, y = random.uniform(0, W), random.uniform(40, 520)
        r = random.choice([0.7, 0.9, 1.1, 1.4])
        o = random.uniform(.35, .85)
        cls = ' class="st"' if i % 4 == 0 else ''
        d = f' style="animation-delay:-{f(random.uniform(0,5))}s"' if cls else ''
        stars.append(f'<circle{cls} cx="{f(x)}" cy="{f(y)}" r="{r}" fill="#fff" opacity="{f(o)}"{d}/>')
    parts.append('<g>' + ''.join(stars) + '</g>')

    # ---------- moon ----------
    MX, MY, MR = 1170, 290, 106
    parts.append(f'<circle cx="{MX}" cy="{MY}" r="{MR*3.2}" fill="url(#halo)"/>')
    parts.append(f'<circle cx="{MX}" cy="{MY}" r="{MR}" fill="url(#moon)"/>')
    # soft maria
    for (dx, dy, r, o) in [(-28, -18, 22, .10), (18, 10, 30, .08), (-6, 34, 16, .09), (34, -30, 12, .07)]:
        parts.append(f'<circle cx="{MX+dx}" cy="{MY+dy}" r="{r}" fill="#b9ae8a" opacity="{o}"/>')

    # ---------- hills ----------
    def ridge(y0, amp, seed, step=80):
        rnd = random.Random(seed)
        pts = []
        x = -50
        while x <= W + 80:
            pts.append((x, y0 + rnd.uniform(-amp, amp)))
            x += step
        d = f'M{pts[0][0]} {f(pts[0][1])}'
        for i in range(1, len(pts)):
            px, py = pts[i - 1]
            cx = (px + pts[i][0]) / 2
            d += f'Q{f(px+ (pts[i][0]-px)*.5)} {f(py)} {f(cx)} {f((py+pts[i][1])/2)}'
        d += f'T{f(pts[-1][0])} {f(pts[-1][1])}L{W+80} {H}L-50 {H}Z'
        return d

    parts.append(f'<path d="{ridge(700, 35, 3, 140)}" fill="url(#hill)" opacity=".55"/>')
    parts.append(f'<path d="{ridge(770, 25, 5, 110)}" fill="#2a4547" opacity=".8"/>')
    parts.append(f'<path d="{ridge(835, 14, 9, 120)}" fill="url(#snowg)"/>')

    # ---------- tree ----------
    TX, TY = 1335, 470  # apex
    tree = [f'<g transform="translate({TX} {TY})">']
    tree.append(f'<circle cx="0" cy="185" r="230" fill="url(#warm)" opacity=".18"/>')
    tree.append('<path d="M-11 330L-13 378H13L11 330Z" fill="#3d2618"/>')
    tiers = [(0, 70, 42), (38, 120, 70), (82, 170, 96), (128, 222, 122), (176, 278, 148), (224, 338, 172)]
    rnd = random.Random(21)
    tips = []
    for (yt, yb, w) in tiers:
        n = max(3, int(w / 22))
        d = f'M0 {yt}'
        # left edge with slight bough notches
        d += f'Q{f(-w*.35)} {f(yt+(yb-yt)*.55)} {f(-w)} {f(yb)}'
        xs = [-w + (2 * w) * k / n for k in range(n + 1)]
        for k in range(1, n + 1):
            x0, x1 = xs[k - 1], xs[k]
            mid = (x0 + x1) / 2
            sag = rnd.uniform(9, 16)
            d += f'Q{f(mid)} {f(yb - sag)} {f(x1)} {f(yb + rnd.uniform(-3, 3))}'
            tips.append((x1, yb))
        d += f'Q{f(w*.35)} {f(yt+(yb-yt)*.55)} 0 {yt}Z'
        tree.append(f'<path d="{d}" fill="url(#pine)"/>')
        tree.append(f'<path d="{d}" fill="url(#pineShade)"/>')
        # needle texture strokes
        for k in range(int(w / 9)):
            sx = rnd.uniform(-w * .8, w * .8)
            sy = yt + (yb - yt) * rnd.uniform(.45, .92)
            if abs(sx) > w * (sy - yt) / (yb - yt) * .95:
                continue
            ln = rnd.uniform(8, 16)
            dx = -ln if sx < 0 else ln
            col = '#3f8a5c' if sx < 0 else '#123826'
            tree.append(f'<path d="M{f(sx)} {f(sy)}l{f(dx*.6)} {f(ln*.55)}" stroke="{col}" stroke-width="1.4" stroke-linecap="round" opacity=".7"/>')
        # snow along the bough tips
        for k in range(1, n + 1):
            x0, x1 = xs[k - 1], xs[k]
            mid = (x0 + x1) / 2
            if rnd.random() < .6:
                a, b2 = x0 + rnd.uniform(4, 9), x1 - rnd.uniform(4, 9)
                tree.append(f'<path d="M{f(a)} {f(yb-6)}Q{f(mid)} {f(yb-15)} {f(b2)} {f(yb-6)}Q{f(mid)} {f(yb-10)} {f(a)} {f(yb-6)}Z" fill="#dfe9ec" opacity=".5"/>')

    # lights along drooping garlands
    glows = ['warm', 'warm', 'red', 'warm', 'blue']
    li = 0
    for (yt, yb, w) in tiers[1:]:
        y0 = yt + (yb - yt) * .55
        wl = w * (y0 - 0) / yb * 1.02
        for k in range(9):
            t = k / 8
            x = -wl * .9 + 1.8 * wl * .9 * t
            y = y0 + 14 * math.sin(math.pi * t) + (t - .5) * 10
            g = glows[li % len(glows)]
            delay = f(rnd.uniform(0, 3.2))
            tree.append(f'<g class="tw" style="animation-delay:-{delay}s"><circle cx="{f(x)}" cy="{f(y)}" r="11" fill="url(#{g})"/><circle cx="{f(x)}" cy="{f(y)}" r="2" fill="#fff8e1"/></g>')
            li += 1
    # star
    tree.append('<circle cx="0" cy="-4" r="60" fill="url(#starglow)"/>')
    sp = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        r = 20 if k % 2 == 0 else 8.5
        sp.append(f'{f(r*math.cos(a))} {f(-4 + r*math.sin(a))}')
    tree.append(f'<path d="M{"L".join(sp)}Z" fill="url(#gold)" stroke="#fff4c8" stroke-width=".8"/>')
    # presents
    def gift(x, y, w, h, fill, ribbon):
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="url(#{fill})"/>'
                f'<rect x="{x}" y="{y}" width="{w}" height="5" fill="#000" opacity=".12"/>'
                f'<path d="M{x+w/2} {y}V{y+h}M{x} {y+h*.45}H{x+w}" stroke="{ribbon}" stroke-width="4"/>'
                f'<path d="M{x+w/2} {y}q-12 -12 -14 -2q4 6 14 2q12 -12 14 -2q-4 6 -14 2Z" fill="{ribbon}"/>')
    tree.append(gift(-150, 340, 52, 40, 'boxR', '#f2c14e'))
    tree.append(gift(-92, 352, 40, 28, 'boxG', '#b8322b'))
    tree.append(gift(70, 336, 58, 44, 'boxB', '#eef5f6'))
    tree.append(gift(132, 356, 36, 24, 'boxR', '#eef5f6'))
    tree.append('<ellipse cx="0" cy="382" rx="200" ry="10" fill="#dfe9eb" opacity=".8"/>')
    tree.append('</g>')
    if with_tree:
        parts.append(''.join(tree))

    # ---------- santa silhouette ----------
    INK = '#0a1712'
    def deer(x, y, phase):
        front = 'M16 4L28 12L33 10M13 5L22 16L27 17' if phase else 'M16 4L30 9L35 6M13 5L27 12L31 11'
        back = 'M-16 4L-30 11L-35 10M-13 6L-26 15L-31 16' if phase else 'M-16 4L-28 13L-32 13M-13 6L-30 11L-34 9'
        return (f'<g transform="translate({x} {y})">'
                '<ellipse cx="0" cy="0" rx="21" ry="8.5"/>'
                '<path d="M14 -4Q22 -12 27 -19L35 -19Q38 -17 35 -14L29 -12Q25 -5 19 4Z"/>'
                '<path d="M-20 -3l-6 -3l2 5Z"/>'
                f'<path d="{front}{back}" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
                '<path d="M29 -19Q26 -29 31 -36M28 -26L23 -30M30 -31L35 -34M32 -19Q36 -27 43 -29M37 -24L42 -22" fill="none" stroke="'
                + INK + '" stroke-width="1.6" stroke-linecap="round"/>'
                '</g>')

    santa = (
        f'<g transform="translate({MX-66} {MY+10})"><g class="fly"><g class="bob" fill="{INK}">'
        '<path d="M-42 -6Q-46 -26 -32 -29Q-25 -29 -25 -20L-23 -6L18 -6Q26 -6 28 -16Q30 -23 37 -21Q34 -2 21 6L-31 6Q-42 6 -42 -6Z"/>'
        f'<path d="M-38 14L26 14Q41 14 43 2Q44 -5 38 -5M-27 6L-27 14M10 6L10 14" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>'
        '<path d="M-29 -6Q-35 -21 -27 -31Q-20 -35 -16 -28Q-12 -20 -16 -6Z"/>'
        '<path d="M-15 -6Q-17 -25 -5 -26Q7 -25 5 -6Z"/>'
        '<circle cx="-5" cy="-31" r="5.5"/>'
        '<path d="M-11 -33Q-6 -44 5 -41L7 -37Q0 -37 -1 -32Z"/><circle cx="8" cy="-37" r="2.2"/>'
        f'<path d="M3 -19Q40 -12 70 -12M92 -14Q118 -18 140 -18" fill="none" stroke="{INK}" stroke-width=".9"/>'
        + deer(72, -8, 0) + deer(140, -13, 1) +
        '</g></g></g>'
    )
    if with_santa:
        parts.append(santa)

    # ---------- snow, three depths ----------
    layers = [  # count, r range, duration range, sway, fill, opacity
        (40, (1.2, 2.2), (22, 32), (5, 8), 'fk', (.45, .7)),
        (32, (2.4, 3.8), (13, 19), (4, 6), 'fk', (.7, .9)),
        (10, (7, 12), (8, 12), (3, 5), 'bk', (.5, .8)),
    ]
    snow = []
    for (n, rr, dd, ss, fill, oo) in layers:
        for i in range(n):
            x = random.uniform(0, W)
            y = random.uniform(0, H)  # resting position for reduced motion
            r = random.uniform(*rr)
            dur = random.uniform(*dd)
            delay = random.uniform(0, dur)
            sdur = random.uniform(*ss)
            sdel = random.uniform(0, sdur)
            o = random.uniform(*oo)
            snow.append(
                f'<g class="fa" style="--a:{f(-y-20)}px;animation-duration:{f(dur)}s;animation-delay:-{f(delay)}s">'
                f'<circle class="sw" cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="url(#{fill})" opacity="{f(o)}" style="animation-duration:{f(sdur)}s;animation-delay:-{f(sdel)}s"/></g>'
            )
    parts.append(''.join(snow))

    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMaxYMax slice">'
           + ''.join(parts) + '</svg>')
    assert '`' not in svg and '${' not in svg and '<image' not in svg
    return svg


scenes = {
    'FESTIVE_SCENE': build(with_tree=True, with_santa=True),
    'SNOW_SCENE': build(with_tree=False, with_santa=False),
}
lines = ['// Generated by scripts/build-scenes.py. Edit that script, not this file.', '']
for name, svg in scenes.items():
    lines.append(f'export const {name} = `{svg}`')
    lines.append('')
root = pathlib.Path(__file__).resolve().parent.parent
(root / 'hooks' / 'scenes.ts').write_text('\n'.join(lines))
for name, svg in scenes.items():
    print(name, len(svg), 'characters')
