"""Draws the two original scenes into scenes/festive/ and scenes/snow/.

Run from the repository root:  python3 scripts/draw-original-scenes.py
Then compile every scene into the plugin:  python3 scripts/compile-scenes.py

"festive" has the tree and Santa's sleigh; "snow" is the same moonlit
night with only the snow, stars and hills.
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
        '<linearGradient id="mw" gradientUnits="userSpaceOnUse" x1="800" y1="253" x2="840" y2="367"><stop offset="0" stop-color="#cfe3ff" stop-opacity="0"/><stop offset=".5" stop-color="#cfe3ff" stop-opacity=".05"/><stop offset="1" stop-color="#cfe3ff" stop-opacity="0"/></linearGradient>'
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
        '.sw{animation:sway ease-in-out infinite alternate}.s1{animation-duration:4s}.s2{animation-duration:5.2s}.s3{animation-duration:6.4s}.s4{animation-duration:7.6s}.sf{fill:url(#fk)}.sb{fill:url(#bk)}'
        '@keyframes sway{from{transform:translateX(-14px)}to{transform:translateX(14px)}}'
        '.tw{animation:tw 3.2s ease-in-out infinite}'
        '@keyframes tw{50%{opacity:.35}}'
        '.fa2{animation:st 7s ease-in-out infinite}.st{animation:st 5s ease-in-out infinite}'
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
        stars.append(f'<circle{cls} cx="{f(x)}" cy="{f(y)}" r="{r}" opacity="{f(o)}"{d}/>')
    parts.append('<g fill="#fff">' + ''.join(stars) + '</g>')
    sr = random.Random(33)
    parts.append('<path d="M-40 560Q420 300 900 150T1700 -40L1700 60Q1100 190 640 380T-40 660Z" fill="url(#mw)"/>')
    parts.append('<g fill="#fff">' + ''.join(
        f'<circle cx="{f(sr.uniform(0, W))}" cy="{f(sr.uniform(0, 640))}" r=".5" opacity="{f(sr.uniform(.2, .6))}"/>' for _ in range(140)) + '</g>')
    big = []
    for (x, y, k) in [(210, 120, 7), (520, 70, 5), (760, 210, 6), (90, 330, 5), (950, 90, 8), (400, 250, 4)]:
        big.append(f'<g class="st" style="animation-delay:-{k/2}s"><path d="M{x} {y-k*2}L{x+.8} {y-.8}L{x+k*2} {y}L{x+.8} {y+.8}L{x} {y+k*2}L{x-.8} {y+.8}L{x-k*2} {y}L{x-.8} {y-.8}Z" fill="#fff" opacity=".85"/>'
                   f'<circle cx="{x}" cy="{y}" r="{k}" fill="url(#halo)" opacity=".35"/></g>')
    parts.append(''.join(big))

    # ---------- moon ----------
    MX, MY, MR = 1170, 290, 106
    parts.append(f'<circle cx="{MX}" cy="{MY}" r="{MR*3.2}" fill="url(#halo)"/>')
    parts.append(f'<circle cx="{MX}" cy="{MY}" r="{MR}" fill="url(#moon)"/>')
    moon = [f'<g transform="translate({MX} {MY})">']
    # maria: irregular dark patches
    for d in ('M-62 -44Q-44 -68 -16 -58Q4 -48 -10 -28Q-34 -14 -54 -24Q-68 -32 -62 -44Z',
              'M24 -8Q52 -18 64 6Q66 30 42 36Q22 32 16 12Z',
              'M-52 22Q-32 14 -18 34Q-22 56 -46 52Q-64 42 -52 22Z',
              'M30 -66Q48 -72 58 -54Q50 -42 34 -46Z'):
        moon.append(f'<path d="{d}" fill="#a99c74" opacity=".16"/>')
    # craters: a faint ring with a lit rim on the upper left
    for (x, y, r) in [(-20, 4, 9), (14, -34, 6), (46, 42, 8), (-70, 6, 5), (-6, 58, 7), (68, -26, 4), (-36, -6, 4)]:
        moon.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#9d9170" fill-opacity=".1" stroke="#8a7f5e" stroke-opacity=".28" stroke-width="1"/>'
                    f'<path d="M{x-r} {y}A{r} {r} 0 0 1 {x} {y-r}" fill="none" stroke="#fffbe6" stroke-opacity=".5" stroke-width="1.2"/>')
    mr = random.Random(8)
    for _ in range(30):
        a_, d_ = mr.uniform(0, 6.283), MR * .93 * mr.random() ** .5
        x, y, r = d_ * math.cos(a_), d_ * math.sin(a_), mr.uniform(1.2, 3.6)
        moon.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="#8a7f5e" fill-opacity=".14"/>'
                    f'<path d="M{f(x-r)} {f(y)}A{f(r)} {f(r)} 0 0 1 {f(x)} {f(y-r)}" fill="none" stroke="#fffbe6" stroke-opacity=".45" stroke-width=".7"/>')
    # rays from a bright young crater, and a soft shadow along the lower right limb
    moon.append('<path d="M46 -34L100 -70M46 -34L88 -8M46 -34L30 -100M46 -34L96 -52M46 -34L6 -96" stroke="#fffbe6" stroke-opacity=".14" stroke-width="1.4"/>'
                '<circle cx="46" cy="-34" r="4" fill="#fffbe6" fill-opacity=".5"/>')
    moon.append(f'<path d="M{MR*.55} {-MR*.84}A{MR} {MR} 0 0 1 {MR*.84} {MR*.55}A{MR*1.15} {MR*1.15} 0 0 0 {MR*.55} {-MR*.84}Z" fill="#6e6446" opacity=".16"/>')
    moon.append(f'<circle r="{MR-.8}" fill="none" stroke="#fff8dc" stroke-opacity=".3" stroke-width="1.6"/></g>')
    parts.append(''.join(moon))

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
    if with_tree:
        parts.append('<g transform="translate(250 812)"><path d="M-6 0V-9H-9L0 -19L9 -9H6V0Z" fill="#0c1f18"/><path d="M-9 -9L0 -19L9 -9Z" fill="#d9e6e8" opacity=".75"/>'
                     '<rect x="4" y="-21" width="3" height="6" fill="#0c1f18"/><rect x="-2.5" y="-6" width="4" height="4" fill="#ffc861"/>'
                     '<circle cx="-.5" cy="-4" r="10" fill="url(#warm)" opacity=".5"/>'
                     '<path class="fa2" d="M5.5 -23Q2 -30 7 -36T6 -50" fill="none" stroke="#cfe0e4" stroke-opacity=".28" stroke-width="3" stroke-linecap="round"/></g>')
    # distant pines standing behind the snowfield, which hides their bases
    prnd = random.Random(5)
    pine_path = []
    for i in range(24):
        x = 40 + i * 66 + prnd.uniform(-20, 20)
        if 1130 < x < 1520:
            continue
        h = prnd.uniform(46, 96)
        w0, w1, w2 = h * .2, h * .3, h * .4
        yb = 846
        pts = [(0, -h), (-w0, -h * .62), (-w0 * .5, -h * .62), (-w1, -h * .3), (-w1 * .5, -h * .3), (-w2, 0),
               (w2, 0), (w1 * .5, -h * .3), (w1, -h * .3), (w0 * .5, -h * .62), (w0, -h * .62)]
        pine_path.append('M' + 'L'.join(f'{round(x + dx)} {round(yb + dy)}' for dx, dy in pts) + 'Z')
    parts.append(f'<path d="{"".join(pine_path)}" fill="#10261f" opacity=".85"/>')
    parts.append(f'<path d="{ridge(835, 14, 9, 120)}" fill="url(#snowg)"/>')

    gr = random.Random(9)
    parts.append('<path d="M0 878Q300 860 620 880T1240 872T1600 884V900H0Z" fill="#a9bfc4" opacity=".35"/>')
    parts.append('<g fill="#fff" opacity=".85">' + ''.join(
        f'<path d="M{f(x)} {f(y-2)}L{f(x+.5)} {f(y-.5)}L{f(x+2)} {f(y)}L{f(x+.5)} {f(y+.5)}L{f(x)} {f(y+2)}L{f(x-.5)} {f(y+.5)}L{f(x-2)} {f(y)}L{f(x-.5)} {f(y-.5)}Z"/>'
        for x, y in ((gr.uniform(0, W), gr.uniform(862, 896)) for _ in range(30))) + '</g>')

    # ---------- tree ----------
    TX, TY = 1335, 470  # apex
    tree = [f'<g transform="translate({TX} {TY})">']
    tree.append('<circle cx="0" cy="185" r="230" fill="url(#warm)" opacity=".18"/>')
    # ground and shadows first, so the trunk and the presents stand on them
    tree.append('<ellipse cx="0" cy="384" rx="205" ry="11" fill="#dfe9eb" opacity=".85"/>'
                '<ellipse cx="0" cy="385" rx="130" ry="6" fill="#6f878c" opacity=".32"/>')
    tree.append('<path d="M-12 330L-15 385H15L12 330Z" fill="#3d2618"/><path d="M-4 330L-6 385H0L0 330Z" fill="#5a3a24" opacity=".7"/>')
    tiers = [(0, 70, 42), (38, 120, 70), (82, 170, 96), (128, 222, 122), (176, 278, 148), (224, 338, 172)]
    rnd = random.Random(21)

    def bez(p0, c, p1, t):
        u = 1 - t
        return (u * u * p0[0] + 2 * u * t * c[0] + t * t * p1[0], u * u * p0[1] + 2 * u * t * c[1] + t * t * p1[1])

    for (yt, yb, w) in tiers:
        n = max(3, int(w / 22))
        xs = [-w + (2 * w) * k / n for k in range(n + 1)]
        d = f'M0 {yt}Q{f(-w*.35)} {f(yt+(yb-yt)*.55)} {f(-w)} {f(yb)}'
        lit, shade = [], []
        for k in range(1, n + 1):
            p0 = (xs[k - 1], yb)
            p1 = (xs[k], yb + rnd.uniform(-3, 3))
            c = ((p0[0] + p1[0]) / 2, yb - rnd.uniform(9, 16))
            for j in range(1, 7):
                x, y = bez(p0, c, p1, j / 6)
                tip = j % 2 == 1
                d += f'L{f(x)} {f(y + (3.4 if tip else -1))}'
                if tip and rnd.random() < .6:  # a drooping needle spray under each tip
                    (lit if x < 0 else shade).append(f'M{f(x)} {f(y+3)}l{f(rnd.uniform(-3,3))} {f(rnd.uniform(5,8))}')
        d += f'Q{f(w*.35)} {f(yt+(yb-yt)*.55)} 0 {yt}Z'
        tree.append(f'<path d="{d}" fill="url(#pine)"/><path d="{d}" fill="url(#pineShade)"/>')
        # fronds: soft strokes running out and down from the trunk line
        fl, fd = [], []
        for k in range(int(w / 9)):
            side = -1 if k % 2 == 0 else 1
            y0 = yt + (yb - yt) * rnd.uniform(.2, .7)
            reach = w * (y0 - yt) / (yb - yt) * rnd.uniform(.5, .92)
            seg = f'M{f(side*reach*.12)} {f(y0)}Q{f(side*reach*.55)} {f(y0+2)} {f(side*reach)} {f(y0+(yb-y0)*rnd.uniform(.35,.6))}'
            (fl if side < 0 else fd).append(seg)
        tree.append(f'<path d="{"".join(fl)}" fill="none" stroke="#6fb88a" stroke-opacity=".2" stroke-width="1.3" stroke-linecap="round"/>'
                    f'<path d="{"".join(fd)}" fill="none" stroke="#06150e" stroke-opacity=".3" stroke-width="1.3" stroke-linecap="round"/>'
                    f'<path d="{"".join(lit)}" fill="none" stroke="#5aa876" stroke-width="1.2" stroke-linecap="round"/>'
                    f'<path d="{"".join(shade)}" fill="none" stroke="#0d2c1d" stroke-width="1.2" stroke-linecap="round"/>')
        # rim light down the sunlit left edge
        tree.append(f'<path d="M0 {yt}Q{f(-w*.35)} {f(yt+(yb-yt)*.55)} {f(-w)} {f(yb)}" fill="none" stroke="#8fd4a6" stroke-opacity=".3" stroke-width="1.4"/>')
        # snow settled on the boughs
        for k in range(1, n + 1):
            x0, x1 = xs[k - 1], xs[k]
            mid = (x0 + x1) / 2
            if rnd.random() < .6:
                a, b2 = x0 + rnd.uniform(4, 9), x1 - rnd.uniform(4, 9)
                tree.append(f'<path d="M{f(a)} {f(yb-6)}Q{f(mid)} {f(yb-15)} {f(b2)} {f(yb-6)}Q{f(mid)} {f(yb-10)} {f(a)} {f(yb-6)}Z" fill="#e8f1f3" opacity=".62"/>')

    # lights on drooping garlands, with the wire showing between the bulbs
    glows = ['warm', 'warm', 'red', 'warm', 'blue']
    li = 0
    for (yt, yb, w) in tiers[1:]:
        y0 = yt + (yb - yt) * .55
        wl = w * (y0 - 0) / yb * 1.02
        pts = []
        for k in range(9):
            t = k / 8
            pts.append((-wl * .9 + 1.8 * wl * .9 * t, y0 + 14 * math.sin(math.pi * t) + (t - .5) * 10))
        tree.append('<path d="M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in pts) + '" fill="none" stroke="#06150e" stroke-opacity=".7" stroke-width="1.1"/>')
        for (x, y) in pts:
            g = glows[li % len(glows)]
            delay = f(rnd.uniform(0, 3.2))
            tree.append(f'<g class="tw" style="animation-delay:-{delay}s"><circle cx="{f(x)}" cy="{f(y)}" r="11" fill="url(#{g})"/><circle cx="{f(x)}" cy="{f(y)}" r="2.2" fill="#fff8e1"/><circle cx="{f(x-.7)}" cy="{f(y-.7)}" r=".7" fill="#fff"/></g>')
            li += 1
    for (yt, yb, w) in tiers:
        cl = []
        for _ in range(int(w / 5)):
            yy = rnd.uniform(yb - (yb - yt) * .32, yb - 8)
            lim = w * (yy - yt) / (yb - yt) * .95
            x = rnd.uniform(-lim, lim)
            cl.append(f'M{f(x)} {f(yy)}l{f(rnd.uniform(-3,-1))} {f(rnd.uniform(3,5))}M{f(x)} {f(yy)}l0 {f(rnd.uniform(4,6))}M{f(x)} {f(yy)}l{f(rnd.uniform(1,3))} {f(rnd.uniform(3,5))}')
        tree.append(f'<path d="{"".join(cl)}" fill="none" stroke="#0a2517" stroke-opacity=".32" stroke-width=".8" stroke-linecap="round"/>')
    tree.append('<path d="M-9 335V384M-3 332V385M4 334V384M9 337V383" stroke="#24150c" stroke-opacity=".55" stroke-width="1"/>')
    for (x, y, c) in [(-62, 150, '#d6423a'), (48, 120, '#e7b94a'), (-96, 255, '#4a86c9'), (100, 232, '#d6423a'), (-30, 296, '#e7b94a'), (34, 300, '#4a86c9'), (-14, 190, '#4a86c9'), (14, 86, '#d6423a')]:
        tree.append(f'<circle cx="{x}" cy="{y+5}" r="7.5" fill="{c}"/>'
                    f'<path d="M{x-2} {y-2}h4v3h-4Z" fill="#c9a24a"/><circle cx="{x-2.6}" cy="{y+2.4}" r="2" fill="#fff" opacity=".55"/><path d="M{x-6} {y+8}A7 7 0 0 0 {x+6} {y+8}" fill="none" stroke="#000" stroke-opacity=".22" stroke-width="1.6"/>')
    # star, with a faint lens cross
    tree.append('<circle cx="0" cy="-4" r="60" fill="url(#starglow)"/>')
    tree.append('<path d="M0 -50V16M-48 -4H48" stroke="#fff3c4" stroke-opacity=".3" stroke-width=".8"/>')
    sp = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        r = 20 if k % 2 == 0 else 8.5
        sp.append(f'{f(r*math.cos(a))} {f(-4 + r*math.sin(a))}')
    tree.append(f'<path d="M{"L".join(sp)}Z" fill="url(#gold)" stroke="#fff4c8" stroke-width=".8"/>')
    # presents: a shadow, the box, a lit edge, ribbon and a bow with a knot
    def gift(x, y, w, h, fill, ribbon):
        cx = x + w / 2
        return (f'<ellipse cx="{cx}" cy="{y+h}" rx="{w*.62}" ry="3.5" fill="#1b2d31" opacity=".3"/>'
                f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="url(#{fill})"/>'
                f'<rect x="{x}" y="{y}" width="{w}" height="5" fill="#000" opacity=".14"/>'
                f'<rect x="{x}" y="{y}" width="2" height="{h}" fill="#fff" opacity=".16"/>'
                f'<path d="M{cx} {y}V{y+h}M{x} {y+h*.45}H{x+w}" stroke="{ribbon}" stroke-width="4"/>'
                f'<path d="M{cx} {y}q-13 -13 -15 -2q4 7 15 2q13 -13 15 -2q-4 7 -15 2Z" fill="{ribbon}"/>'
                f'<circle cx="{cx}" cy="{y}" r="2.4" fill="{ribbon}" stroke="#000" stroke-opacity=".18" stroke-width=".8"/>')
    tree.append(gift(-150, 340, 52, 40, 'boxR', '#f2c14e'))
    tree.append(gift(-92, 352, 40, 28, 'boxG', '#b8322b'))
    tree.append(gift(70, 336, 58, 44, 'boxB', '#eef5f6'))
    tree.append(gift(132, 356, 36, 24, 'boxR', '#eef5f6'))
    tree.append('</g>')
    if with_tree:
        parts.append(''.join(tree))

    # ---------- santa silhouette ----------
    INK = '#0a1712'

    def deer(x, y, lead, phase):
        # a galloping reindeer facing right, legs reaching out in front and behind
        legs = ('M12 2L26 10L34 8M7 3L20 14L27 14M-20 3L-32 11L-39 9M-14 5L-27 15L-34 15' if phase == 0 else
                'M12 2L28 7L36 3M7 3L24 12L31 11M-20 3L-30 13L-37 14M-14 5L-24 16L-31 17')
        nose = '<circle cx="40.5" cy="-19" r="2.3" fill="#e0443e"/>' if lead else ''
        return (f'<g transform="translate({x} {y})">'
                '<ellipse cx="-2" cy="-4" rx="22" ry="8"/><ellipse cx="-16" cy="-2" rx="10" ry="9"/>'
                '<path d="M12 -11Q20 -14 23 -21L27 -15Q22 -6 16 -2Z"/>'
                '<path d="M22 -20Q27 -26 34 -23L40 -20Q41 -17 37 -17L31 -16Q26 -13 22 -14Z"/>'
                '<path d="M26 -25L24 -32L30 -26Z"/><path d="M-24 -8L-31 -13L-27 -5Z"/>'
                f'<path d="{legs}" fill="none" stroke="{INK}" stroke-width="3.1" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<path d="M25 -24Q22 -34 29 -43M24 -31L18 -35M26 -37L21 -42M28 -41L33 -44M24 -24Q30 -30 37 -31M32 -29L36 -26" fill="none" stroke="{INK}" stroke-width="1.7" stroke-linecap="round"/>'
                f'<path d="M-12 -12Q0 -16 12 -12M-18 -4Q-6 -1 8 -4" fill="none" stroke="#2c4a3d" stroke-opacity=".5" stroke-width=".8"/>'
                '<circle cx="18" cy="-12" r="2" fill="#e7b94a"/><path d="M14 -13Q18 -16 22 -13" fill="none" stroke="#e7b94a" stroke-width=".8"/>'
                + nose + '</g>')

    santa = (
        f'<g transform="translate({MX-70} {MY+10})"><g class="fly"><g class="bob" fill="{INK}">'
        # sleigh: body with a high curled back, front scroll, runner and supports
        '<path d="M-46 -2Q-50 10 -40 15L22 15Q38 15 46 2Q49 -4 45 -9Q42 -13 38 -10Q37 -1 28 5L-31 5Q-39 5 -41 -3Z"/>'
        '<path d="M-47 -4Q-52 -14 -45 -19Q-40 -21 -39 -15Z"/>'
        f'<path d="M-56 25L38 25Q55 25 56 11Q57 3 49 1M-31 15L-33 25M1 15L1 25M27 15L29 25M40 -12Q48 -20 41 -23" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>'
        # the sack of presents, tied at the top and spilling gifts
        '<path d="M-49 -6Q-55 -24 -40 -31Q-27 -34 -26 -20L-26 -6Z"/><path d="M-44 -30L-38 -36L-34 -29Z"/>'
        '<rect x="-46" y="-39" width="9" height="8" transform="rotate(-14 -46 -39)"/><rect x="-37" y="-41" width="7" height="7" transform="rotate(10 -37 -41)"/>'
        # Santa: coat, arm on the reins, head, beard and a tasselled cap
        '<ellipse cx="-8" cy="-7" rx="12" ry="13"/>'
        f'<path d="M0 -12L13 -14L26 -9" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
        '<circle cx="-6" cy="-27" r="6.5"/><ellipse cx="-3" cy="-18" rx="5.5" ry="7"/>'
        '<path d="M-13 -30Q-9 -43 2 -40Q11 -38 16 -29L11 -27Q9 -34 1 -34Q-6 -34 -7 -29Z"/><circle cx="16" cy="-27" r="2.8"/>'
        f'<path d="M26 -9Q60 -10 78 -14M100 -14Q140 -14 156 -20" fill="none" stroke="{INK}" stroke-width=".9"/>'
        '<g class="fa2" fill="#fff8dc"><circle cx="-62" cy="22" r="2" opacity=".6"/><circle cx="-74" cy="26" r="1.5" opacity=".5"/><circle cx="-88" cy="20" r="1.8" opacity=".4"/><circle cx="-102" cy="25" r="1.2" opacity=".35"/><circle cx="-118" cy="21" r="1" opacity=".25"/></g>'
        + deer(84, -8, False, 0) + deer(166, -14, True, 1) +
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
                f'<circle class="sw s{random.randint(1,4)} {'sb' if fill == 'bk' else 'sf'}" cx="{f(x)}" cy="{f(y)}" r="{f(r)}" opacity="{f(o)}" style="animation-delay:-{f(sdel)}s"/></g>'
            )
    parts.append(''.join(snow))

    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMaxYMax slice">'
           + ''.join(parts) + '</svg>')
    assert '`' not in svg and '${' not in svg and '<image' not in svg
    return svg


root = pathlib.Path(__file__).resolve().parent.parent
for name, svg in {
    'festive': build(with_tree=True, with_santa=True),
    'snow': build(with_tree=False, with_santa=False),
}.items():
    folder = root / 'scenes' / name
    folder.mkdir(parents=True, exist_ok=True)
    (folder / 'scene.svg').write_text(svg)
    print(f'scenes/{name}/scene.svg', len(svg), 'characters')
