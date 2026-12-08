"""Light-mode backdrop: a sunny snowy valley, kept small enough to inline in the theme CSS."""
import random, math, sys

W, H = 1600, 1000

def ridge(base, amp, rough, seed, n=64):
    r = random.Random(seed)
    ys = [0.0]*(n+1); ys[0] = r.uniform(-1, 1); ys[n] = r.uniform(-1, 1)
    size, scale = n, 1.0
    while size > 1:
        half = size//2
        for i in range(half, n, size):
            ys[i] = (ys[i-half]+ys[i+half])/2 + r.uniform(-1, 1)*scale
        size = half; scale *= rough
    return [(-20 + i*(W+40)/n, base - (ys[i]*0.5+0.5)*amp) for i in range(n+1)]

def y_at(pts, x):
    for i in range(len(pts)-1):
        if pts[i][0] <= x <= pts[i+1][0]:
            t = (x-pts[i][0])/(pts[i+1][0]-pts[i][0]); return pts[i][1]*(1-t)+pts[i+1][1]*t
    return pts[-1][1]

def poly(pts, bottom=H+10):
    return f"M{pts[0][0]:.0f} {bottom}" + "".join(f"L{x:.0f} {y:.0f}" for x, y in pts) + f"L{pts[-1][0]:.0f} {bottom}Z"

def pine_symbol(sid, seed):
    """Unit pine (height 100, base at 0,0): tiers with snow on the upper slopes."""
    r = random.Random(seed)
    body, caps = ["M-2 0L2 0L2 -12L-2 -12Z"], []
    tiers, h, w = 4, 100, 42
    for t in range(tiers):
        f0, f1 = t/tiers, (t+1)/tiers
        top = -h + h*.88*f0*.92
        bot = -h*.10 - h*.88*(1-f1)*.55
        tw = w*(.35+.65*f1)/2
        body.append(f"M0 {top:.0f}L{tw:.0f} {bot:.0f}L{tw*.2:.0f} {bot-3:.0f}L{-tw*.2:.0f} {bot-3:.0f}L{-tw:.0f} {bot:.0f}Z")
        sb = top + (bot-top)*r.uniform(.45, .62); sw = tw*(sb-top)/(bot-top)
        caps.append(f"M0 {top-1:.0f}L{sw*1.05:.0f} {sb:.0f}Q{sw*.5:.0f} {sb+4:.0f} {sw*.2:.0f} {sb-1:.0f}Q0 {sb+4:.0f} {-sw*.3:.0f} {sb:.0f}Q{-sw*.6:.0f} {sb+3:.0f} {-sw*1.05:.0f} {sb:.0f}Z")
    return f'<symbol id="{sid}" overflow="visible"><path d="{"".join(body)}"/><path d="{"".join(caps)}" fill="#ffffff"/></symbol>'

def scene():
    o = []; a = o.append
    a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMax slice">')
    a('<defs>'
      '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bcd3ee"/><stop offset=".45" stop-color="#dbe8f6"/><stop offset=".7" stop-color="#f3f7fc"/></linearGradient>'
      '<radialGradient id="sun" cx="1190" cy="210" r="330" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fffaf0"/><stop offset=".12" stop-color="#fff3da" stop-opacity=".95"/><stop offset=".4" stop-color="#ffeccc" stop-opacity=".35"/><stop offset="1" stop-color="#ffeccc" stop-opacity="0"/></radialGradient>'
      '<radialGradient id="cl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff" stop-opacity=".85"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
      '<linearGradient id="mt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".3" stop-color="#e3ecf7"/><stop offset="1" stop-color="#b3c6df"/></linearGradient>'
      '<linearGradient id="mt2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7faff"/><stop offset=".35" stop-color="#cfdcee"/><stop offset="1" stop-color="#9fb4d2"/></linearGradient>'
      '<linearGradient id="hl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#e8eff8"/><stop offset="1" stop-color="#d3dfee"/></linearGradient>'
      '<linearGradient id="fd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#e2eaf5"/></linearGradient>'
      + pine_symbol("p", 1) + pine_symbol("q", 2) +
      '</defs>')
    a(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
    a(f'<rect width="{W}" height="{H}" fill="url(#sun)"/><circle cx="1190" cy="210" r="40" fill="#fffdf6"/>')
    rc = random.Random(5)
    for cx, cy, rx, ry in [(300, 170, 230, 34), (520, 230, 180, 24), (900, 120, 260, 30), (1420, 330, 210, 26), (140, 300, 160, 20)]:
        a(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#cl)"/>')
    # far peaks, then a nearer range
    far = ridge(560, 300, .55, 11)
    a(f'<path d="{poly(far)}" fill="url(#mt)"/>')
    a('<path d="M' + "L".join(f"{x:.0f} {y:.0f}" for x, y in far) + '" fill="none" stroke="#ffffff" stroke-width="2"/>')
    near = ridge(650, 190, .5, 23)
    a(f'<path d="{poly(near)}" fill="url(#mt2)" opacity=".92"/>')
    # rolling hills with pine forests
    rp = random.Random(7)
    for base, amp, seed, col, sc, n, grad in [(730, 110, 31, "#7f97b8", (.28, .5), 60, "hl"), (820, 90, 41, "#5f7898", (.4, .75), 46, "hl")]:
        hill = ridge(base, amp, .45, seed, n=32)
        a(f'<path d="{poly(hill)}" fill="url(#{grad})"/>')
        uses = []
        for _ in range(n):
            x = rp.uniform(-20, W+20)
            if 420 < x < 1180 and rp.random() < .7: continue  # keep the middle open behind the text
            y = y_at(hill, x) + rp.uniform(4, 26); s = rp.uniform(*sc)
            uses.append((y, f'<use href="#{rp.choice("pq")}" transform="translate({x:.0f} {y:.0f}) scale({s:.2f})"/>'))
        a(f'<g fill="{col}">' + "".join(u for _, u in sorted(uses)) + '</g>')
    # foreground snow field with soft blue drifts
    field = ridge(900, 50, .4, 53, n=32)
    a(f'<path d="{poly(field)}" fill="url(#fd)"/>')
    for cx, cy, rx in [(250, 960, 300), (900, 985, 380), (1450, 955, 260)]:
        a(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="16" fill="#c9d7ea" opacity=".45"/>')
    # small cabin on the right, red roof under snow, warm window, chimney smoke
    cx, cy = 1330, 905
    a(f'<path d="M{cx+29} {cy-116}C{cx+15} {cy-150} {cx+55} {cy-170} {cx+40} {cy-205}C{cx+30} {cy-230} {cx+70} {cy-250} {cx+85} {cy-275}" stroke="#a9bad1" stroke-opacity=".3" stroke-width="12" fill="none" stroke-linecap="round"/>'
      f'<rect x="{cx+22}" y="{cy-114}" width="14" height="40" fill="#6e4535"/><rect x="{cx+19}" y="{cy-119}" width="20" height="6" rx="3" fill="#ffffff" stroke="#c3d1e4"/>'
      f'<rect x="{cx-58}" y="{cy-60}" width="116" height="60" fill="#8a5a44"/>'
      f'<path d="M{cx-58} {cy-40}H{cx+58}M{cx-58} {cy-20}H{cx+58}" stroke="#6e4535" stroke-width="2"/>'
      f'<path d="M{cx-74} {cy-55}L{cx} {cy-104}L{cx+74} {cy-55}Z" fill="#b8453f"/><path d="M{cx-74} {cy-55}H{cx+74}" stroke="#8e302c" stroke-width="3"/>'
      f'<path d="M{cx-50} {cy-70}L{cx} {cy-108}L{cx+50} {cy-70}Q{cx+34} {cy-63} {cx+18} {cy-69}Q{cx} {cy-61} {cx-18} {cy-68}Q{cx-36} {cy-62} {cx-50} {cy-70}Z" fill="#ffffff" stroke="#c3d1e4"/>'
      f'<rect x="{cx-40}" y="{cy-44}" width="26" height="22" rx="2" fill="#ffd27a"/><rect x="{cx+14}" y="{cy-44}" width="26" height="22" rx="2" fill="#ffd27a"/>'
      f'<path d="M{cx-27} {cy-44}V{cy-22}M{cx-40} {cy-33}H{cx-14}M{cx+27} {cy-44}V{cy-22}M{cx+14} {cy-33}H{cx+40}" stroke="#7a4a36" stroke-width="2"/>'
      f'<path d="M{cx-66} {cy}Q{cx} {cy-8} {cx+66} {cy}Z" fill="#ffffff"/>')
    # big framing pines on both edges
    for x, y, s in [(70, 990, 3.4), (175, 1000, 2.4), (1520, 1000, 3.1), (1440, 1010, 1.9), (20, 1000, 2.0)]:
        a(f'<use href="#{"p" if x % 2 else "q"}" transform="translate({x} {y}) scale({s})" fill="#4d6688"/>')
    a('</svg>')
    return "".join(o)

if __name__ == "__main__":
    svg = scene()
    open(sys.argv[1] if len(sys.argv) > 1 else "/tmp/snow-art/day.svg", "w").write(svg)
    print(len(svg))
