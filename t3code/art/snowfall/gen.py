import random, math, sys
W, H = 2560, 1600
OW, OH = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (W, H)
OUT = sys.argv[3] if len(sys.argv) > 3 else "/tmp/snow-art/snowfall.svg"
out = []
a = out.append

def ridge(base, amp, rough, seed, n=2**9):
    r = random.Random(seed)
    ys = [0.0]*(n+1); ys[0] = r.uniform(-1, 1); ys[n] = r.uniform(-1, 1)
    size, scale = n, 1.0
    while size > 1:
        half = size//2
        for i in range(half, n, size):
            ys[i] = (ys[i-half]+ys[i+half])/2 + r.uniform(-1, 1)*scale
        size = half; scale *= rough
    return [(-40 + i*(W+80)/n, base - (ys[i]*0.5+0.5)*amp) for i in range(n+1)]

def y_at(pts, x):
    for i in range(len(pts)-1):
        if pts[i][0] <= x <= pts[i+1][0]:
            t = (x-pts[i][0])/(pts[i+1][0]-pts[i][0]); return pts[i][1]*(1-t)+pts[i+1][1]*t
    return pts[-1][1]

def fill(pts, bottom):
    return f"M{pts[0][0]:.1f},{bottom} " + " ".join(f"L{x:.1f},{y:.1f}" for x, y in pts) + f" L{pts[-1][0]:.1f},{bottom} Z"

def snowy_pine(x, y, h, r, dark, snow, snow_op):
    """Pine as stacked tiers, each with a snow blanket on its upper slopes."""
    tiers = 4 if h > 40 else 3
    body, caps = [], []
    w = h*0.42
    trunk = f"M{x-w*0.05:.1f},{y:.1f} L{x+w*0.05:.1f},{y:.1f} L{x+w*0.05:.1f},{y-h*0.12:.1f} L{x-w*0.05:.1f},{y-h*0.12:.1f}Z"
    body.append(trunk)
    for t in range(tiers):
        f0 = t/tiers; f1 = (t+1)/tiers
        top = y - h + h*0.88*f0*0.92
        bot = y - h*0.10 - h*0.88*(1-f1)*0.55
        tw = w*(0.35+0.65*f1)/2
        lean = r.uniform(-0.04, 0.04)*w
        body.append(f"M{x:.1f},{top:.1f} L{x+tw+lean:.1f},{bot:.1f} L{x+tw*0.2:.1f},{bot-h*0.03:.1f} L{x-tw*0.2:.1f},{bot-h*0.03:.1f} L{x-tw+lean:.1f},{bot:.1f} Z")
        # snow blanket: hugging the upper slopes, droopy bottom edge
        sb = top + (bot-top)*r.uniform(0.45, 0.62)
        sw = tw*(sb-top)/(bot-top)
        mid = (top+sb)/2
        caps.append(f"M{x:.1f},{top-1:.1f} L{x+sw*1.05:.1f},{sb:.1f} Q{x+sw*0.55:.1f},{sb+h*0.035:.1f} {x+sw*0.25:.1f},{sb-h*0.01:.1f} Q{x:.1f},{sb+h*0.04:.1f} {x-sw*0.3:.1f},{sb-h*0.005:.1f} Q{x-sw*0.6:.1f},{sb+h*0.03:.1f} {x-sw*1.05:.1f},{sb:.1f} Z")
    return " ".join(body), " ".join(caps)

a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{OW}" height="{OH}" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMax slice">')
a('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#03050b"/><stop offset=".35" stop-color="#07101f"/><stop offset=".62" stop-color="#0d1c36"/><stop offset=".8" stop-color="#16294b"/><stop offset="1" stop-color="#1b3157"/>
</linearGradient>
<radialGradient id="moonglow" cx=".5" cy=".5" r=".5">
 <stop offset="0" stop-color="#e8f3ff" stop-opacity=".38"/><stop offset=".2" stop-color="#bcd8ff" stop-opacity=".14"/><stop offset=".55" stop-color="#8fb7ff" stop-opacity=".05"/><stop offset="1" stop-color="#8fb7ff" stop-opacity="0"/>
</radialGradient>
<filter id="clouds" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="0.0016 0.0045" numOctaves="5" seed="21"/>
 <feColorMatrix type="matrix" values="0 0 0 0 .62  0 0 0 0 .72  0 0 0 0 .88  1.5 0 0 0 -0.62"/>
</filter>
<linearGradient id="cloudfade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset=".55" stop-color="#fff" stop-opacity=".35"/><stop offset=".75" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="cloudmask"><rect width="100%" height="100%" fill="url(#cloudfade)"/></mask>
<linearGradient id="peak" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7f95bf"/><stop offset=".35" stop-color="#3c4f78"/><stop offset="1" stop-color="#1c2a48"/></linearGradient>
<linearGradient id="hill1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5d74a3"/><stop offset=".25" stop-color="#2c3d63"/><stop offset="1" stop-color="#18243f"/></linearGradient>
<linearGradient id="hill2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7c93c2"/><stop offset=".2" stop-color="#3a4d76"/><stop offset="1" stop-color="#1a2643"/></linearGradient>
<linearGradient id="field" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b7c8e8"/><stop offset=".12" stop-color="#8296c2"/><stop offset=".5" stop-color="#4d5f8c"/><stop offset="1" stop-color="#243256"/></linearGradient>
<linearGradient id="field2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d3e0f5"/><stop offset=".15" stop-color="#97abd3"/><stop offset=".6" stop-color="#55689a"/><stop offset="1" stop-color="#2a3a62"/></linearGradient>
<linearGradient id="fog" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fb8e6" stop-opacity="0"/><stop offset=".7" stop-color="#9fb8e6" stop-opacity=".12"/><stop offset="1" stop-color="#9fb8e6" stop-opacity=".04"/></linearGradient>
<radialGradient id="warm" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffb75e" stop-opacity=".55"/><stop offset=".35" stop-color="#ff9a3d" stop-opacity=".16"/><stop offset="1" stop-color="#ff9a3d" stop-opacity="0"/></radialGradient>
<radialGradient id="win" cx=".5" cy=".5" r=".6"><stop offset="0" stop-color="#ffe7a8"/><stop offset=".7" stop-color="#ffc061"/><stop offset="1" stop-color="#f29a3c"/></radialGradient>
<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2c1f22"/><stop offset="1" stop-color="#1a1216"/></linearGradient>
<filter id="blur2"><feGaussianBlur stdDeviation="2"/></filter>
<filter id="blur6" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="blur14" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
<filter id="smoke" x="-50%" y="-50%" width="200%" height="200%"><feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="2" seed="4" result="t"/><feDisplacementMap in="SourceGraphic" in2="t" scale="30"/><feGaussianBlur stdDeviation="7"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="9" stitchTiles="stitch"/><feColorMatrix type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .045 0"/></filter>
<radialGradient id="vignette" cx=".5" cy=".45" r=".78"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></radialGradient>
<radialGradient id="flake" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".5" stop-color="#eaf3ff" stop-opacity=".5"/><stop offset="1" stop-color="#eaf3ff" stop-opacity="0"/></radialGradient>
</defs>''')
a(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
# moon behind thin clouds
a('<circle cx="640" cy="300" r="460" fill="url(#moonglow)"/>')
a('<circle cx="640" cy="300" r="62" fill="#eef5ff" opacity=".92"/><circle cx="640" cy="300" r="62" fill="#c9dcf5" opacity=".25" filter="url(#blur6)"/>')
a('<g mask="url(#cloudmask)" opacity=".55"><rect width="100%" height="100%" filter="url(#clouds)"/></g>')
# faint stars in clear patches
rs = random.Random(5)
a('<g>' + "".join(f'<circle cx="{rs.uniform(0,W):.1f}" cy="{rs.uniform(0,700):.1f}" r="{rs.uniform(.3,1):.2f}" fill="#dfeaff" opacity="{rs.uniform(.15,.6):.2f}"/>' for _ in range(380)) + '</g>')

# distant snowy peaks
pk = ridge(1000, 430, .63, 77)
a(f'<path d="{fill(pk, 1300)}" fill="url(#peak)" opacity=".9"/>')
a('<path d="M' + " L".join(f"{x:.1f},{y:.1f}" for x, y in pk) + '" fill="none" stroke="#dce8ff" stroke-opacity=".35" stroke-width="2"/>')
a(f'<rect x="0" y="820" width="{W}" height="360" fill="url(#fog)"/>')

# rolling snow hills with forests
layers = [(1120, 170, .52, 88, "hill1", "#121d33", "#9fb2d6", .6, (22, 46), (8, 22)),
          (1230, 150, .5, 99, "hill2", "#0c1526", "#c4d3ee", .78, (40, 92), (12, 30))]
for base, amp, rough, seed, grad, dark, snow, sop, hr, gap in layers:
    pts = ridge(base, amp, rough, seed)
    a(f'<path d="{fill(pts, 1600)}" fill="url(#{grad})"/>')
    tr = random.Random(seed)
    bodies, caps = [], []
    x = -20
    while x < W + 20:
        dens = 0.5 + 0.5*math.sin(x*0.004 + seed)
        if tr.random() < 0.35 + 0.6*dens:
            y = y_at(pts, x) + tr.uniform(2, 14)
            b, c = snowy_pine(x, y, tr.uniform(*hr), tr, dark, snow, sop)
            bodies.append(b); caps.append(c)
        x += tr.uniform(*gap)
    a(f'<path d="{" ".join(bodies)}" fill="{dark}"/>')
    a(f'<path d="{" ".join(caps)}" fill="{snow}" opacity="{sop}"/>')
    a(f'<rect x="0" y="{base-120}" width="{W}" height="260" fill="url(#fog)"/>')

# foreground snow field
fld = ridge(1395, 70, .45, 111)
a(f'<path d="{fill(fld, 1600)}" fill="url(#field)"/>')

# cabin on the right
cx, cy = 1960, 1352
a(f'<ellipse cx="{cx+40}" cy="{cy+40}" rx="420" ry="120" fill="url(#warm)"/>')
a(f'<rect x="{cx-110}" y="{cy-120}" width="230" height="122" fill="url(#wood)"/>')
for i in range(6):
    a(f'<line x1="{cx-110}" y1="{cy-120+i*20+10}" x2="{cx+120}" y2="{cy-120+i*20+10}" stroke="#3a2a2c" stroke-width="2" opacity=".6"/>')
# chimney + smoke
a(f'<rect x="{cx+50}" y="{cy-215}" width="30" height="70" fill="#2a2024"/><rect x="{cx+44}" y="{cy-224}" width="42" height="14" rx="5" fill="#e9f1ff"/>')
a(f'<path d="M{cx+65},{cy-230} C{cx+40},{cy-300} {cx+110},{cy-340} {cx+80},{cy-420} C{cx+60},{cy-470} {cx+120},{cy-520} {cx+150},{cy-560}" stroke="#a9b8d4" stroke-opacity=".35" stroke-width="34" fill="none" stroke-linecap="round" filter="url(#smoke)"/>')
# roof with thick snow
a(f'<path d="M{cx-150},{cy-112} L{cx+5},{cy-215} L{cx+160},{cy-112} Z" fill="#241a1e"/>')
a(f'<path d="M{cx-165},{cy-108} Q{cx-150},{cy-126} {cx-138},{cy-130} L{cx+5},{cy-232} L{cx+150},{cy-130} Q{cx+165},{cy-124} {cx+172},{cy-106} Q{cx+150},{cy-96} {cx+128},{cy-104} Q{cx+100},{cy-92} {cx+72},{cy-104} Q{cx+30},{cy-94} {cx-10},{cy-104} Q{cx-50},{cy-92} {cx-88},{cy-104} Q{cx-125},{cy-94} {cx-165},{cy-108} Z" fill="#e8f0ff"/>')
a(f'<path d="M{cx-150},{cy-118} L{cx+5},{cy-224} L{cx+20},{cy-214}" stroke="#ffffff" stroke-width="3" fill="none" opacity=".7"/>')
# icicles
ir = random.Random(3)
ic = []
for k in range(18):
    x = cx - 150 + k*17 + ir.uniform(-3, 3); y = cy - 104 + ir.uniform(-3, 3); l = ir.uniform(8, 26)
    ic.append(f"M{x-2.5:.1f},{y:.1f} L{x+2.5:.1f},{y:.1f} L{x:.1f},{y+l:.1f} Z")
a(f'<path d="{" ".join(ic)}" fill="#dbe8ff" opacity=".8"/>')
# windows + door
for wx in (cx-80, cx+48):
    a(f'<rect x="{wx-8}" y="{cy-90}" width="60" height="50" rx="3" fill="#ffb54d" opacity=".35" filter="url(#blur14)"/>')
    a(f'<rect x="{wx}" y="{cy-82}" width="44" height="36" rx="2" fill="url(#win)"/>')
    a(f'<path d="M{wx+22},{cy-82} V{cy-46} M{wx},{cy-64} H{wx+44}" stroke="#3a2622" stroke-width="3"/>')
    a(f'<rect x="{wx-4}" y="{cy-48}" width="52" height="7" rx="3" fill="#eef4ff"/>')
a(f'<rect x="{cx-20}" y="{cy-72}" width="40" height="72" rx="3" fill="#1f1418"/><circle cx="{cx+12}" cy="{cy-36}" r="2.5" fill="#ffcf7a"/>')
# light spill on snow from windows
a(f'<path d="M{cx-90},{cy+2} L{cx-150},{cy+90} L{cx+10},{cy+90} L{cx-30},{cy+2} Z" fill="#ffc46b" opacity=".10" filter="url(#blur14)"/>')
a(f'<path d="M{cx+40},{cy+2} L{cx+20},{cy+90} L{cx+190},{cy+90} L{cx+100},{cy+2} Z" fill="#ffc46b" opacity=".10" filter="url(#blur14)"/>')
# snow bank in front of cabin
a(f'<linearGradient id="bank" gradientUnits="userSpaceOnUse" x1="0" y1="{cy-16}" x2="0" y2="{cy+110}"><stop offset="0" stop-color="#dde7f8"/><stop offset=".35" stop-color="#9fb2d8"/><stop offset="1" stop-color="#6a7eab"/></linearGradient>')
a(f'<path d="M{cx-420},{cy+60} Q{cx-260},{cy+6} {cx-140},{cy+6} Q{cx-60},{cy-12} {cx},{cy+4} Q{cx+120},{cy-16} {cx+240},{cy+6} Q{cx+360},{cy+14} {cx+480},{cy+70} L{cx+480},{H} L{cx-420},{H} Z" fill="url(#bank)"/>')
# lantern post with string lights to a tree
lx, ly = cx - 330, cy + 30
a(f'<rect x="{lx-3}" y="{ly-130}" width="6" height="130" fill="#141018"/><rect x="{lx-11}" y="{ly-150}" width="22" height="24" rx="4" fill="#ffcf7a"/><circle cx="{lx}" cy="{ly-138}" r="60" fill="url(#warm)"/>')
a(f'<path d="M{lx-11},{ly-152} L{lx},{ly-162} L{lx+11},{ly-152} Z" fill="#e8f0ff"/>')
cols = ["#ffcf7a", "#ff8f8f", "#9fe3ff", "#b6f5b0", "#ffcf7a"]
for k in range(13):
    t = k/12
    x = lx + (cx - 150 - lx)*t; y = (ly-140)*(1-t) + (cy-110)*t + 34*math.sin(math.pi*t)
    a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="{cols[k%5]}" opacity=".25" filter="url(#blur6)"/><circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="{cols[k%5]}"/>')
a(f'<path d="M{lx},{ly-140} Q{(lx+cx-150)/2},{(ly-140+cy-110)/2+68} {cx-150},{cy-110}" stroke="#0d0a10" stroke-width="1.5" fill="none" opacity=".8"/>')

# nearest drift
fr = ridge(1470, 60, .42, 222)
a(f'<path d="{fill(fr, 1600)}" fill="url(#field2)"/>')
bp = random.Random(55)
bodies, caps = [], []
for x, h in [(60, 380), (190, 300), (300, 230), (-30, 460), (400, 170), (2470, 400), (2370, 290), (2290, 210)]:
    y = y_at(fr, x) + 30
    b, c = snowy_pine(x, y, h, bp, "#0a1222", "#e6eefc", 1)
    bodies.append(b); caps.append(c)
a(f'<path d="{" ".join(bodies)}" fill="#0a1222"/>')
a(f'<path d="{" ".join(caps)}" fill="#e3ecfb"/>')
a('<path d="' + " ".join(caps) + '" fill="none" stroke="#ffffff" stroke-opacity=".5" stroke-width="1.2"/>')
# footprints toward the cabin
fp = random.Random(8)
for k in range(26):
    t = k/25
    x = 980 + (cx-60-980)*t + 40*math.sin(t*5); y = 1585 - (1585-(cy+40))*t
    s = 1 - t*0.7
    off = (-7 if k % 2 else 7)*s
    a(f'<ellipse cx="{x+off:.1f}" cy="{y:.1f}" rx="{6*s:.1f}" ry="{3.2*s:.1f}" fill="#3b4c78" opacity=".45"/>')
# snow sparkle
sp = random.Random(12)
a('<g>' + "".join(f'<circle cx="{sp.uniform(0,W):.1f}" cy="{sp.uniform(1400,1600):.1f}" r="{sp.uniform(.5,1.4):.2f}" fill="#fff" opacity="{sp.uniform(.3,.9):.2f}"/>' for _ in range(260)) + '</g>')
# falling snow, three depths
fs = random.Random(31)
a('<g>' + "".join(f'<circle cx="{fs.uniform(0,W):.1f}" cy="{fs.uniform(0,H):.1f}" r="{fs.uniform(.8,1.8):.2f}" fill="#eef5ff" opacity="{fs.uniform(.35,.8):.2f}"/>' for _ in range(700)) + '</g>')
a('<g>' + "".join(f'<circle cx="{fs.uniform(0,W):.1f}" cy="{fs.uniform(0,H):.1f}" r="{fs.uniform(2.2,3.6):.2f}" fill="url(#flake)"/>' for _ in range(160)) + '</g>')
a('<g filter="url(#blur6)">' + "".join(f'<circle cx="{fs.choice([fs.uniform(0,500), fs.uniform(2060,W)]):.1f}" cy="{fs.uniform(0,H):.1f}" r="{fs.uniform(7,14):.1f}" fill="#eef5ff" opacity="{fs.uniform(.12,.3):.2f}"/>' for _ in range(26)) + '</g>')
a(f'<rect width="{W}" height="{H}" fill="url(#vignette)"/>')
a(f'<rect width="{W}" height="{H}" filter="url(#grain)"/>')
a('</svg>')
open(OUT, "w").write("\n".join(out))
