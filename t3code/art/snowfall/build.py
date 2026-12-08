import json, math, os, random, sys, urllib.parse

def uri(svg):
    return 'url("data:image/svg+xml,' + urllib.parse.quote(svg, safe=" =:/,;-.") + '")'

# --- snow cap: soft drift with lumpy top and droopy lip
r = random.Random(4)
top = []
for i in range(0, 401, 10):
    env = math.sin(math.pi*i/400)**0.35
    top.append((i, 21 - env*(13 + 3.2*math.sin(i*0.045) + 1.6*math.sin(i*0.13+1) + r.uniform(-.7, .7))))
lip = []
for i in range(400, -1, -16):
    lip.append((i, 19 + (2.6 if (i//16) % 3 == 0 else 0) + r.uniform(-.4, .6)))
pts = top + lip
d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"
cap = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 26" preserveAspectRatio="none">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".55" stop-color="#eef4ff"/><stop offset="1" stop-color="#c9d8f2"/></linearGradient></defs>
<path d="{d}" fill="url(#g)"/>
<path d="M{" L".join(f"{x:.1f},{y+1.2:.1f}" for x, y in top)}" fill="none" stroke="#ffffff" stroke-width="1.4" opacity=".9"/>
</svg>'''

# --- snowplow sprites (64x30, facing right): amber cab, low hood, beacon, hollow wheels, curved blade
plow = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 30">
<defs><linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffc24a"/><stop offset="1" stop-color="#e48a12"/></linearGradient>
<linearGradient id="m" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9aa6b8"/><stop offset=".45" stop-color="#f4f7fb"/><stop offset="1" stop-color="#ffffff"/></linearGradient></defs>
<circle cx="15.5" cy="4.2" r="4" fill="#ff8a3d" opacity=".28"/>
<rect x="13" y="2.2" width="5" height="3.6" rx="1.2" fill="#ff7a3d"/>
<rect x="5" y="5.5" width="22" height="15" rx="2.2" fill="url(#b)"/>
<rect x="8.5" y="8.5" width="13" height="6.5" rx="1.2" fill="#3a4a66"/><rect x="9.5" y="9.4" width="11" height="4.8" rx=".8" fill="#8fcaf2"/>
<path d="M10.5 9.4h3.2l-2.2 4.8h-2z" fill="#d7efff" opacity=".7"/>
<rect x="25" y="11" width="18" height="9.5" rx="1.6" fill="url(#b)"/>
<rect x="25" y="11" width="18" height="1.6" rx=".8" fill="#ffd77a" opacity=".8"/>
<rect x="3" y="19.5" width="42" height="3" rx="1" fill="#4a3216"/>
<rect x="42" y="15.5" width="7" height="2.6" fill="#59606c"/>
<path d="M47 4 Q58 15 47 28.5 L51.5 28.5 Q62.5 15 51.5 4 Z" fill="url(#m)"/>
<path d="M47 4 Q58 15 47 28.5" fill="none" stroke="#7d899c" stroke-width="1.1"/>
<g fill="#141922" stroke="#97a1b2" stroke-width="1.7"><circle cx="12" cy="24.5" r="4.6"/><circle cx="35" cy="24.5" r="4.6"/></g>
<g fill="#3b4352"><circle cx="12" cy="24.5" r="1.4"/><circle cx="35" cy="24.5" r="1.4"/></g>
</svg>"""

# snow heaped against the blade, sloping down into the drift ahead
mound = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 42 28">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".6" stop-color="#e6eefb"/><stop offset="1" stop-color="#c9d8f2"/></linearGradient>
<linearGradient id="f" x1="0" y1="0" x2="1" y2="0"><stop offset=".62" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="k"><rect width="42" height="28" fill="url(#f)"/></mask></defs>
<g mask="url(#k)"><path d="M4 24.5 Q0 23 0 15 L0 6 Q1.5 0 6.5 1 Q11 2 15 5 Q22 9.5 30 11 Q36 12 42 12.5 L42 26 Q31 27.5 21 25.5 Q12 24.2 4 24.5 Z" fill="url(#g)"/>
<path d="M0 6 Q1.5 0 6.5 1 Q11 2 15 5 Q22 9.5 30 11 Q36 12 42 12.5" fill="none" stroke="#ffffff" stroke-width="1.2"/></g>
</svg>"""

def spray(seed):
    fr = random.Random(seed)
    dots = "".join(f'<circle cx="{fr.uniform(2, 26):.1f}" cy="{fr.uniform(2, 18):.1f}" r="{fr.uniform(.7, 1.7):.1f}" opacity="{fr.uniform(.55, 1):.2f}"/>' for _ in range(9))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 28 22">
<path d="M2 22 Q6 6 26 2 Q16 10 14 22 Z" fill="#e8f0ff" opacity=".16"/><g fill="#ffffff">{dots}</g></svg>"""

# chunks thrown off the end: lumpy blobs and loose powder
def blob(w, h, seed):
    fr = random.Random(seed)
    pts = []
    for k in range(10):
        an = k / 10 * 2 * math.pi
        rr = fr.uniform(.82, 1)
        pts.append((w/2 + math.cos(an)*w/2*rr, h/2 + math.sin(an)*h/2*rr))
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><path d="{d}" fill="#f4f8ff" stroke="#c9d6ec" stroke-width=".8" stroke-linejoin="round"/></svg>"""

def powder(seed):
    fr = random.Random(seed)
    dots = "".join(f'<circle cx="{fr.uniform(1.5, 16.5):.1f}" cy="{fr.uniform(1.5, 16.5):.1f}" r="{fr.uniform(.6, 1.4):.1f}"/>' for _ in range(7))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 18 18"><g fill="#ffffff">{dots}</g></svg>'

# --- frost crystals growing from a corner
def frost(seed, color="#e6f1ff", op=1.0):
    fr = random.Random(seed)
    lines = []
    def branch(x, y, ang, length, depth):
        if depth == 0 or length < 3: return
        x2, y2 = x + math.cos(ang)*length, y + math.sin(ang)*length
        lines.append((x, y, x2, y2, depth))
        n = 2
        for k in range(n):
            t = fr.uniform(.35, .9)
            bx, by = x + (x2-x)*t, y + (y2-y)*t
            side = 1 if k % 2 else -1
            branch(bx, by, ang + side*fr.uniform(.5, 1.0), length*fr.uniform(.35, .55), depth-1)
        branch(x2, y2, ang + fr.uniform(-.25, .25), length*fr.uniform(.55, .75), depth-1)
    for k in range(6):
        branch(0, 0, math.radians(fr.uniform(5, 85)), fr.uniform(60, 120), 4)
    body = "".join(f'<path d="{"".join(f"M{a:.0f} {b:.0f}L{c:.0f} {d:.0f}" for a, b, c, d, q in lines if q == dp)}" stroke-width="{.35+dp*.18:.2f}" stroke-opacity="{(.05+dp*.035)*op:.2f}"/>' for dp in range(1, 6))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 240"><g stroke="{color}" stroke-linecap="round" fill="none">{body}</g></svg>'

def flakes(seed, n, tile, rmin, rmax, color, amin, amax):
    fr = random.Random(seed)
    out = []
    for _ in range(n):
        x, y = fr.uniform(0, tile), fr.uniform(0, tile)
        rr = fr.uniform(rmin, rmax); al = fr.uniform(amin, amax)
        out.append(f"radial-gradient(circle at {x:.0f}px {y:.0f}px, rgba({color},{al:.2f}) 0 {rr:.1f}px, rgba({color},0) {rr+1.2:.1f}px)")
    return ",".join(out)

near_d = flakes(1, 9, 320, 1.6, 2.6, "255,255,255", .55, .9)
far_d = flakes(2, 16, 220, .8, 1.4, "225,236,255", .35, .7)
near_l = flakes(1, 9, 320, 1.6, 2.6, "120,146,190", .45, .7)
far_l = flakes(2, 16, 220, .8, 1.4, "140,164,204", .3, .55)

FROST_TL = uri(frost(7))
FROST_BR = uri(frost(9).replace('<g ', '<g transform="rotate(180 120 120)" '))
FROST_TL_L = uri(frost(7, "#5d82b4", 1.6))
FROST_BR_L = uri(frost(9, "#5d82b4", 1.6).replace('<g ', '<g transform="rotate(180 120 120)" '))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import day
DAY = uri(day.scene())
CAP = uri(cap); PLOW = uri(plow); MOUND = uri(mound); SPRAY_A = uri(spray(3)); SPRAY_B = uri(spray(5))

bulbs = ["255,95,109", "255,207,122", "142,203,255", "134,239,172", "216,180,254"]
bulb_layers = ",".join(f"radial-gradient(circle at {18+i*36}px 5px, rgba({c},1) 0 2.2px, rgba({c},.35) 3px, rgba({c},0) 6px)" for i, c in enumerate(bulbs))


# --- motion: snow layers move by transform only (GPU), plow drives by transform, cap clears by clip-path
def sway_frames(name, amp, tile, cycles, phase, n=24):
    ks = []
    for k in range(n + 1):
        t = k / n
        x = amp * math.sin(2 * math.pi * cycles * t + phase)
        ks.append(f"{t*100:.2f}% {{ transform: translate3d({x:.2f}px, {tile*t:.2f}px, 0); }}")
    return f"@keyframes {name} {{ " + " ".join(ks) + " }"

# plow drive: p goes 0..1 between 58% and 80% of the 42s loop
D0, D1, END = 58.0, 80.0, 84.0
SPRAY_ON, OFF = "58px 0px", "58px -60px"
spray_ks = [f"0% {{ background-position: {OFF}, {OFF}, 0px 14px, 60px 22px; }}"]
t, flip = D0, 0
while t < D1:
    a_, b_ = (SPRAY_ON, OFF) if flip == 0 else (OFF, SPRAY_ON)
    spray_ks.append(f"{t:.2f}% {{ background-position: {a_}, {b_}, 0px 14px, 60px 22px; }}")
    t += 0.4; flip ^= 1
spray_ks.append(f"{D1:.2f}% {{ background-position: {OFF}, {OFF}, 0px 14px, 60px 22px; }}")
spray_kf = "@keyframes sf-spray { " + " ".join(spray_ks) + " }"

# chunks thrown off the end of the composer, falling under gravity
# cap element extends 100px past the drift's right end; x is measured from the drift's end
chunks = [  # svg, w, h, x0, y0, vx, vy
    (blob(14, 9, 1), 14, 9, -12, 6, 40, -24),
    (blob(10, 7, 2), 10, 7, -6, 8, 58, -14),
    (blob(8, 6, 3), 8, 6, -14, 10, 26, -6),
    (blob(11, 8, 4), 11, 8, -2, 4, 70, -30),
    (powder(11), 18, 18, -8, 0, 64, -34),
    (powder(12), 18, 18, -4, 4, 44, -20),
    (powder(13), 18, 18, -10, 2, 82, -10),
]
G = 105.0
HIDE = "right 0px top -80px"
T = (END - D1) / 100 * 42
chunk_layers = ", ".join(f"{uri(c[0])} no-repeat" for c in chunks)
chunk_sizes = ", ".join(f"{c[1]}px {c[2]}px" for c in chunks)
def chunk_pos(tt):
    out = []
    for _, w, h, x0, y0, vx, vy in chunks:
        x = x0 + vx*tt; y = y0 + vy*tt + .5*G*tt*tt
        out.append(f"right {100 - x - w:.1f}px top {y:.1f}px")
    return ", ".join(out)
hide_all = ", ".join([HIDE]*len(chunks))
cap_ks = [f"0%, {D1-.01:.2f}% {{ background-position: left 0px top 0px, {hide_all}; }}"]
n = 16
for k in range(n + 1):
    tt = T * k / n
    cap_ks.append(f"{D1 + (END-D1)*k/n:.2f}% {{ background-position: left 0px top 0px, {chunk_pos(tt)}; }}")
cap_ks.append(f"{END+.01:.2f}%, 100% {{ background-position: left 0px top 0px, {hide_all}; }}")
cap_ks += [
    f"0%, {D0}% {{ clip-path: inset(-20px 0 0 0); opacity: 1; }}",
    f"{D1}% {{ clip-path: inset(-20px 0 0 calc(100% - 100px)); opacity: 1; }}",
    f"{END-1.2:.2f}% {{ opacity: 1; }}",
    f"{END}% {{ opacity: 0; }}",
    "88% { clip-path: inset(-20px 0 0 calc(100% - 100px)); opacity: 0; }",
    "88.1% { clip-path: inset(-20px 0 0 0); opacity: 0; }",
    "100% { clip-path: inset(-20px 0 0 0); opacity: 1; }",
]
cap_kf = "@keyframes sf-cap { " + " ".join(cap_ks) + " }"

SIZES_ON = "28px 22px, 28px 22px, 64px 30px, 42px 28px"
SIZES_OFF = "28px 22px, 28px 22px, 64px 30px, 0px 0px"
plow_kf = f"""@keyframes sf-plow {{
  0%, {D0-.01:.2f}% {{ transform: translateX(-66px); opacity: 0; background-size: {SIZES_ON}; }}
  {D0}% {{ transform: translateX(-66px); opacity: 0; }}
  {D0+.6:.2f}% {{ opacity: 1; }}
  {D1}% {{ transform: translateX(calc(100% - 86px)); opacity: 1; background-size: {SIZES_ON}; }}
  {D1+.01:.2f}% {{ background-size: {SIZES_OFF}; }}
  {END}% {{ transform: translateX(calc(100% - 16px)); opacity: 0; }}
  100% {{ transform: translateX(calc(100% - 16px)); opacity: 0; background-size: {SIZES_OFF}; }}
}}"""

MOTION = f"""/* Falling snow: two depths that drift and sway, faded behind the text.
   Only transform animates, so the GPU moves the layers without repainting them. */
[data-workspace-area="conversation"]::before,
[data-workspace-area="conversation"]::after {{
  content: ""; position: absolute; left: -40px; right: -40px; bottom: -40px; z-index: -1; pointer-events: none; will-change: transform;
  -webkit-mask-image: linear-gradient(90deg, #000 0%, #000 18%, rgba(0,0,0,.35) 34%, rgba(0,0,0,.35) 66%, #000 82%, #000 100%);
  mask-image: linear-gradient(90deg, #000 0%, #000 18%, rgba(0,0,0,.35) 34%, rgba(0,0,0,.35) 66%, #000 82%, #000 100%);
}}
[data-workspace-area="conversation"]::before {{
  top: -360px; background-image: {near_d}; background-size: 320px 320px;
  animation: sf-near 11s linear infinite;
}}
[data-workspace-area="conversation"]::after {{
  top: -260px; background-image: {far_d}; background-size: 220px 220px;
  animation: sf-far 19s linear infinite;
}}
:root:not(.dark) [data-workspace-area="conversation"]::before {{ background-image: {near_l}; }}
:root:not(.dark) [data-workspace-area="conversation"]::after {{ background-image: {far_l}; }}
{sway_frames("sf-near", 14, 320, 1, 0)}
{sway_frames("sf-far", 12, 220, 2, 1)}

/* Snow piled on the composer; a plow pushes it along and throws it off the end */
[data-chat-composer-main-surface="true"] {{ position: relative; }}
[data-chat-composer-main-surface="true"]::before {{
  content: ""; position: absolute; left: 10px; right: -100px; top: -16px; height: 140px; z-index: 40; pointer-events: none;
  background: {CAP} no-repeat, {chunk_layers};
  background-size: calc(100% - 100px) 22px, {chunk_sizes};
  background-position: left 0px top 0px, {hide_all};
  filter: drop-shadow(0 2px 2px rgba(0,0,0,.3));
  animation: sf-cap 42s linear infinite;
}}
[data-chat-composer-main-surface="true"]::after {{
  content: "" !important; display: block !important; position: absolute !important; top: -44px !important; left: 0 !important; right: auto !important; bottom: auto !important;
  width: 100%; height: 52px; z-index: 41 !important; pointer-events: none;
  border: 0 !important; border-radius: 0 !important; box-shadow: none !important;
  background: {SPRAY_A} no-repeat, {SPRAY_B} no-repeat, {PLOW} no-repeat, {MOUND} no-repeat;
  background-size: {SIZES_ON};
  background-position: {OFF}, {OFF}, 0px 14px, 60px 22px;
  filter: drop-shadow(0 2px 3px rgba(0,0,0,.45));
  opacity: 0; transform: translateX(-66px);
  animation: sf-plow 42s linear infinite, sf-spray 42s step-end infinite;
}}
{cap_kf}
{plow_kf}
{spray_kf}
@media (prefers-reduced-motion: reduce) {{
  [data-workspace-area="conversation"]::before, [data-workspace-area="conversation"]::after,
  [data-chat-composer-main-surface="true"]::before {{ animation: none !important; }}
  [data-chat-composer-main-surface="true"]::after {{ display: none !important; }}
}}
"""

css = f"""svg.lucide {{ stroke-width: 1.75; }}
::selection {{ background: rgba(142,203,255,.3); }}

/* Chat backdrop: moonlit snowy valley, dark only behind the reading column */
.dark [data-workspace-area="conversation"] {{
  position: relative; isolation: isolate; overflow: hidden;
  background:
    radial-gradient(ellipse 40% 85% at 50% 42%, rgba(6,9,15,.8) 0%, rgba(6,9,15,.72) 58%, rgba(6,9,15,.26) 100%),
    linear-gradient(180deg, rgba(6,9,15,.2) 0%, rgba(6,9,15,0) 30%, rgba(6,9,15,0) 80%, rgba(6,9,15,.12) 100%),
    var(--theme-background-image) center bottom / cover no-repeat,
    #070b12 !important;
}}
:root:not(.dark) [data-workspace-area="conversation"] {{
  position: relative; isolation: isolate; overflow: hidden;
  background:
    radial-gradient(ellipse 40% 85% at 50% 42%, rgba(246,249,253,.9) 0%, rgba(246,249,253,.8) 58%, rgba(246,249,253,.3) 100%),
    {DAY} center bottom / cover no-repeat,
    #eef3f9 !important;
}}
.messages-timeline-scroll {{ background: transparent !important; }}

{MOTION}
/* Frosted composer (no backdrop blur: blurring moving snow every frame is what costs GPU) */
[data-slot="composer-host"] {{ border-radius: 18px !important; transition: box-shadow .2s ease; }}
.dark [data-slot="composer-host"] {{
  background: {FROST_TL} left top / 230px 230px no-repeat, {FROST_BR} right bottom / 230px 230px no-repeat, rgba(13,19,31,.9) !important;
  box-shadow: 0 0 0 1px rgba(170,210,255,.16), 0 14px 40px rgba(0,0,0,.45) !important;
}}
.dark [data-slot="composer-host"]:focus-within {{ box-shadow: 0 0 0 1px rgba(142,203,255,.5), 0 0 50px rgba(142,203,255,.12), 0 14px 40px rgba(0,0,0,.45) !important; }}
:root:not(.dark) [data-slot="composer-host"] {{
  background: {FROST_TL_L} left top / 230px 230px no-repeat, {FROST_BR_L} right bottom / 230px 230px no-repeat, rgba(255,255,255,.94) !important;
  box-shadow: 0 0 0 1px #cddbeb, 0 12px 32px rgba(40,70,120,.12) !important;
}}
:root:not(.dark) [data-slot="composer-host"]:focus-within {{ box-shadow: 0 0 0 1px rgba(47,116,192,.55), 0 0 40px rgba(47,116,192,.1), 0 12px 32px rgba(40,70,120,.12) !important; }}
:root:not(.dark) [data-chat-composer-main-surface="true"]::before {{ filter: drop-shadow(0 1px 1px rgba(50,80,130,.45)) drop-shadow(0 0 3px rgba(80,110,160,.25)); }}

/* Header: frosted glass with a string of holiday lights */
.dark [data-chat-header] {{
  background: {bulb_layers}, rgba(7,11,18,.88) !important;
  background-size: 180px 10px, 180px 10px, 180px 10px, 180px 10px, 180px 10px, auto !important;
  background-position: left bottom !important;
  background-repeat: repeat-x, repeat-x, repeat-x, repeat-x, repeat-x, no-repeat !important;
  border-bottom: 1px solid rgba(170,210,255,.08) !important;
}}

:root:not(.dark) [data-chat-header] {{
  background: {bulb_layers}, rgba(243,247,252,.92) !important;
  background-size: 180px 10px, 180px 10px, 180px 10px, 180px 10px, 180px 10px, auto !important;
  background-position: left bottom !important;
  background-repeat: repeat-x, repeat-x, repeat-x, repeat-x, repeat-x, no-repeat !important;
  border-bottom: 1px solid #d6e1ee !important;
}}

/* Messages */
[data-user-message-bubble] {{ border-radius: 16px 16px 4px 16px !important; }}
.dark [data-user-message-bubble] {{
  background: linear-gradient(180deg, rgba(28,42,66,.94), rgba(20,31,50,.94)) !important;
  border: 1px solid rgba(170,210,255,.2) !important;
  box-shadow: 0 6px 24px rgba(0,0,0,.25), inset 0 1px 0 rgba(255,255,255,.06);
}}
.chat-markdown {{ line-height: 1.68; }}
.dark .chat-markdown {{ text-shadow: 0 1px 14px rgba(6,9,15,.85), 0 0 2px rgba(6,9,15,.6); }}
.dark .chat-markdown pre, .dark .chat-markdown-codeblock, .dark .chat-markdown code, .chat-markdown .chat-markdown-table-container table {{ text-shadow: none; }}
.chat-markdown a {{ text-underline-offset: 3px; }}
.dark .chat-markdown a {{ color: #9fd5ff !important; text-decoration-color: rgba(142,203,255,.45) !important; }}
.dark .chat-markdown a:hover {{ color: #ffcf7a !important; text-decoration-color: rgba(255,207,122,.6) !important; }}
.dark .chat-markdown :not(pre) > code {{ background: rgba(142,203,255,.11) !important; color: #cfe8ff !important; border: 1px solid rgba(142,203,255,.16) !important; border-radius: 6px !important; padding: .08em .38em !important; }}
.dark .chat-markdown strong {{ color: #f3f7fd; }}
.chat-markdown blockquote {{ border-left: 3px solid #8ecbff !important; padding-left: .9em; opacity: .9; }}
.dark .chat-markdown hr {{ border: 0 !important; height: 1px; background: linear-gradient(90deg, transparent, rgba(142,203,255,.45), rgba(255,207,122,.35), transparent) !important; }}

/* Tables: frosted card */
.chat-markdown .chat-markdown-table-container > :first-child {{ border-radius: 12px !important; overflow: hidden !important; }}
.dark .chat-markdown .chat-markdown-table-container > :first-child {{ background: linear-gradient(180deg, rgba(18,27,43,.95), rgba(11,17,28,.95)) !important; border: 1px solid rgba(170,210,255,.16) !important; box-shadow: 0 10px 30px rgba(0,0,0,.32), inset 0 1px 0 rgba(255,255,255,.04) !important; }}
:root:not(.dark) .chat-markdown .chat-markdown-table-container > :first-child {{ background: #fff !important; border: 1px solid #d9e4f2 !important; box-shadow: 0 6px 18px rgba(40,70,120,.06) !important; }}
.chat-markdown .chat-markdown-table-container :is(th,td) {{ padding: .6rem .9rem !important; border: 0 !important; }}
.chat-markdown .chat-markdown-table-container :is(th,td):first-child {{ padding-inline-start: 1rem !important; }}
.chat-markdown .chat-markdown-table-container :is(th,td):last-child {{ padding-inline-end: 1rem !important; }}
.chat-markdown .chat-markdown-table-container thead th {{ font-size: .72rem; font-weight: 600; letter-spacing: .06em; text-transform: uppercase; padding-block: .65rem !important; }}
.dark .chat-markdown .chat-markdown-table-container thead th {{ background: rgba(142,203,255,.09) !important; color: #b9ddff !important; border-bottom: 1px solid rgba(142,203,255,.2) !important; }}
:root:not(.dark) .chat-markdown .chat-markdown-table-container thead th {{ background: #f0f5fb !important; color: #3f5677 !important; border-bottom: 1px solid #d9e4f2 !important; }}
.dark .chat-markdown .chat-markdown-table-container tbody tr + tr td {{ border-top: 1px solid rgba(142,203,255,.08) !important; }}
:root:not(.dark) .chat-markdown .chat-markdown-table-container tbody tr + tr td {{ border-top: 1px solid #e6edf6 !important; }}
.dark .chat-markdown .chat-markdown-table-container tbody tr:hover {{ background: rgba(142,203,255,.06); }}
:root:not(.dark) .chat-markdown .chat-markdown-table-container tbody tr:hover {{ background: #f5f9fd; }}
.dark .chat-markdown .chat-markdown-table-container td:first-child {{ color: #eef4fb; font-weight: 500; }}

.chat-markdown-codeblock {{ border-radius: 12px !important; border: 1px solid rgba(170,210,255,.14) !important; }}
.dark .chat-markdown-codeblock {{ background: rgba(9,14,23,.95) !important; box-shadow: 0 8px 28px rgba(0,0,0,.3); }}
:root:not(.dark) .chat-markdown-codeblock {{ border-color: #d9e4f2 !important; }}

/* Sidebar: a moonlit wash, and a candy-cane pill on the selected thread */
.dark [data-slot="sidebar-inner"] {{
  background: radial-gradient(380px 260px at 0% 0%, rgba(170,210,255,.07), transparent 70%), radial-gradient(420px 320px at 100% 100%, rgba(255,207,122,.05), transparent 70%), #0a0f18 !important;
}}
[data-thread-item] {{ border-radius: 10px !important; }}
[data-thread-item] [data-sidebar-row] {{ border-radius: 10px !important; transition: background-color .15s ease; }}
[data-thread-item] [aria-current]:not([aria-current="false"]) {{ position: relative; }}
.dark [data-thread-item] [aria-current]:not([aria-current="false"]) {{
  background: linear-gradient(90deg, rgba(142,203,255,.13) 0%, rgba(142,203,255,.05) 65%, rgba(142,203,255,.03) 100%) !important;
  box-shadow: inset 0 0 0 1px rgba(170,210,255,.13) !important;
}}
[data-thread-item] [aria-current]:not([aria-current="false"])::after {{
  content: ""; position: absolute; left: 3px; top: 50%; transform: translateY(-50%);
  width: 4px; height: 46%; border-radius: 4px; pointer-events: none;
  background: repeating-linear-gradient(135deg, #ff5f6d 0 4px, #ffffff 4px 8px);
  box-shadow: 0 0 8px rgba(255,95,109,.45);
}}

/* Controls and popups */
[data-slot="button"] {{ border-radius: 10px !important; transition: background-color .15s ease, box-shadow .15s ease, transform .1s ease; }}
[data-slot="button"]:active {{ transform: scale(.97); }}
[data-slot="input"], [data-slot="select-trigger"] {{ border-radius: 10px !important; }}
.dark [data-slot="input"]:focus-visible {{ box-shadow: 0 0 0 3px rgba(142,203,255,.22) !important; }}
[data-slot="dialog-popup"], [data-slot="popover-popup"], [data-slot="menu-popup"] {{ border-radius: 14px !important; }}
.dark [data-slot="dialog-popup"], .dark [data-slot="popover-popup"], .dark [data-slot="menu-popup"] {{ background: rgba(15,22,35,.92) !important; backdrop-filter: blur(20px) saturate(150%); box-shadow: 0 0 0 1px rgba(170,210,255,.14), 0 24px 60px rgba(0,0,0,.55) !important; }}
.dark [data-slot="tooltip-popup"] {{ background: #16213a !important; color: #eef4fb !important; border: 1px solid rgba(170,210,255,.18) !important; border-radius: 8px !important; }}
.dark [data-thread-terminal-drawer] {{ border-top: 1px solid rgba(142,203,255,.2) !important; box-shadow: 0 -10px 30px rgba(0,0,0,.35); }}

::-webkit-scrollbar {{ width: 8px; height: 8px; }}
::-webkit-scrollbar-track {{ background: transparent; }}
::-webkit-scrollbar-thumb {{ background: rgba(170,210,255,.18); border-radius: 8px; }}
::-webkit-scrollbar-thumb:hover {{ background: rgba(170,210,255,.34); }}
[data-slot="scroll-area-thumb"] {{ background: rgba(170,210,255,.22) !important; }}
"""

theme = {
  "version": 1, "name": "Snowfall", "appearance": "dark", "canvas": "#070b12", "accent": "#8ecbff",
  "colors": {"canvas": "#070b12", "chrome": "#070b12", "toolbar": "#070b12", "toolbarBorder": "#141c2a",
    "surface": "#0e1420", "surfaceRaised": "#131a28", "surfaceOverlay": "#172031", "text": "#e9eff7", "textMuted": "#8b98ad",
    "border": "#1c2638", "input": "#121a27", "focus": "#8ecbff", "accent": "#8ecbff", "accentForeground": "#06121f",
    "accentSurface": "#14233a", "accentSurfaceForeground": "#cfe8ff", "messageSurface": "#152036", "messageForeground": "#eaf1fa",
    "codeBackground": "#0b111b", "codeForeground": "#d8e3f0", "sidebar": "#0a0f18", "sidebarForeground": "#cbd5e3",
    "sidebarMutedForeground": "#66748b", "sidebarControlSurface": "#111927", "sidebarRowHover": "#111a29", "sidebarRowActive": "#16223a",
    "sidebarRowSelected": "#172540", "sidebarBorder": "#141c2a", "placeholder": "#5a677c", "iconMuted": "#6a7890",
    "searchMatchBackground": "#2e4a6e", "searchMatchActiveBackground": "#8ecbff", "searchMatchActiveForeground": "#06121f",
    "terminalBackground": "#060910", "terminalForeground": "#d8e3f0", "terminalCursor": "#8ecbff", "terminalSelection": "#22395a",
    "error": "#ff6b7d", "warning": "#ffcf7a"},
  "variants": {"light": {
    "canvas": "#f2f6fb", "chrome": "#eef3f9", "toolbar": "#eef3f9", "toolbarForeground": "#1a2433", "toolbarBorder": "#d6e1ee",
    "toolbarControl": "#e3ebf5", "toolbarControlForeground": "#2c3a4f", "toolbarControlHover": "#d8e3f0",
    "surface": "#ffffff", "surfaceRaised": "#ffffff", "surfaceOverlay": "#ffffff", "text": "#16202e", "textMuted": "#5b6a80",
    "border": "#d6e1ee", "input": "#ffffff", "focus": "#2f74c0", "accent": "#2f74c0", "accentForeground": "#ffffff",
    "secondary": "#e6eef8", "secondaryForeground": "#1f2d42", "muted": "#eaf0f7", "mutedForeground": "#5f6e84",
    "placeholder": "#8b98ab", "secondaryLabel": "#5b6a80", "iconMuted": "#7a889c",
    "error": "#d63a4e", "errorForeground": "#ffffff", "errorSurface": "#fdecef",
    "warning": "#b7791f", "warningForeground": "#ffffff", "warningSurface": "#fdf3e1",
    "update": "#2f74c0", "updateForeground": "#ffffff", "updateSurface": "#e4effb",
    "accentSurface": "#e1edfa", "accentSurfaceForeground": "#1d4f8a",
    "messageSurface": "#e3effc", "messageForeground": "#16202e", "messageAction": "#e6eef8", "messageActionForeground": "#2c3a4f", "messageActionHover": "#d8e3f0",
    "codeBackground": "#eef3f9", "codeForeground": "#1f2d42",
    "searchMatchBackground": "#cfe2f8", "searchMatchForeground": "#16202e", "searchMatchActiveBackground": "#2f74c0", "searchMatchActiveForeground": "#ffffff",
    "sidebar": "#eaf1f9", "sidebarForeground": "#1f2a3a", "sidebarMutedForeground": "#6a7890", "sidebarControlSurface": "#e0e9f4",
    "sidebarRowHover": "#e0e9f4", "sidebarRowActive": "#d7e6f7", "sidebarRowSelected": "#d7e6f7", "sidebarBorder": "#d6e1ee",
    "terminalBackground": "#f7f9fc", "terminalForeground": "#1f2d42", "terminalCursor": "#2f74c0", "terminalSelection": "#cfe2f8",
    "terminalScrollbar": "#c9d6e6", "terminalScrollbarHover": "#aebfd6"}},
  "css": css,
}
json.dump(theme, open("/tmp/snow-art/snowfall.json", "w"), indent=2)
open("/tmp/snow-art/snowfall.css", "w").write(css)
print(len(css))
