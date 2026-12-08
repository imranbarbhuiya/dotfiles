import json, math, random, urllib.parse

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

# --- little snowplow, facing right, with spray in front of the blade
plow = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 72 36">
<g fill="#fff" opacity=".95"><circle cx="66" cy="10" r="2.2"/><circle cx="69" cy="16" r="1.6"/><circle cx="63" cy="5" r="1.5"/><circle cx="70" cy="7" r="1.1"/><circle cx="60" cy="2" r="1"/></g>
<rect x="6" y="11" width="30" height="14" rx="3" fill="#f59e0b"/>
<rect x="8" y="13" width="12" height="7" rx="1.5" fill="#2b3a55"/><rect x="9" y="14" width="10" height="5" rx="1" fill="#9fd3ff" opacity=".85"/>
<rect x="22" y="5" width="13" height="10" rx="2" fill="#f59e0b"/><rect x="24" y="7" width="9" height="6" rx="1" fill="#9fd3ff" opacity=".9"/>
<rect x="27" y="2" width="4" height="3" rx="1" fill="#ef4444"/>
<rect x="36" y="18" width="8" height="3" fill="#6b7280"/>
<path d="M44 9 Q53 17 44 29 L49 29 Q57 17 49 9 Z" fill="#d1d5db"/><path d="M44 9 Q53 17 44 29" stroke="#9ca3af" stroke-width="1.2" fill="none"/>
<circle cx="13" cy="27" r="5" fill="#1f2937"/><circle cx="13" cy="27" r="2" fill="#9ca3af"/>
<circle cx="31" cy="27" r="5" fill="#1f2937"/><circle cx="31" cy="27" r="2" fill="#9ca3af"/>
<rect x="4" y="21" width="34" height="2" fill="#b45309"/>
</svg>'''

# --- frost crystals growing from a corner
def frost(seed):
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
    body = "".join(f'<path d="{"".join(f"M{a:.0f} {b:.0f}L{c:.0f} {d:.0f}" for a, b, c, d, q in lines if q == dp)}" stroke-width="{.35+dp*.18:.2f}" stroke-opacity="{.05+dp*.035:.2f}"/>' for dp in range(1, 6))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 240"><g stroke="#e6f1ff" stroke-linecap="round" fill="none">{body}</g></svg>'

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
CAP = uri(cap); PLOW = uri(plow)

bulbs = ["255,95,109", "255,207,122", "142,203,255", "134,239,172", "216,180,254"]
bulb_layers = ",".join(f"radial-gradient(circle at {18+i*36}px 5px, rgba({c},1) 0 2.2px, rgba({c},.35) 3px, rgba({c},0) 6px)" for i, c in enumerate(bulbs))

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
  background: radial-gradient(1200px 600px at 80% -10%, rgba(142,203,255,.18), transparent 60%), linear-gradient(180deg, #f3f7fc, #e9f0f9) !important;
}}
.messages-timeline-scroll {{ background: transparent !important; }}

/* Falling snow: two depths that drift and sway, faded behind the text */
[data-workspace-area="conversation"]::before,
[data-workspace-area="conversation"]::after {{
  content: ""; position: absolute; inset: -40px; z-index: -1; pointer-events: none;
  -webkit-mask-image: linear-gradient(90deg, #000 0%, #000 18%, rgba(0,0,0,.35) 34%, rgba(0,0,0,.35) 66%, #000 82%, #000 100%);
  mask-image: linear-gradient(90deg, #000 0%, #000 18%, rgba(0,0,0,.35) 34%, rgba(0,0,0,.35) 66%, #000 82%, #000 100%);
}}
[data-workspace-area="conversation"]::before {{
  background-image: {near_d}; background-size: 320px 320px;
  animation: sf-fall-near 11s linear infinite, sf-sway 6s ease-in-out infinite alternate;
}}
[data-workspace-area="conversation"]::after {{
  background-image: {far_d}; background-size: 220px 220px;
  animation: sf-fall-far 19s linear infinite, sf-sway 8s ease-in-out -3s infinite alternate;
}}
:root:not(.dark) [data-workspace-area="conversation"]::before {{ background-image: {near_l}; }}
:root:not(.dark) [data-workspace-area="conversation"]::after {{ background-image: {far_l}; }}
@keyframes sf-fall-near {{ from {{ background-position: 0 0; }} to {{ background-position: 0 320px; }} }}
@keyframes sf-fall-far {{ from {{ background-position: 0 0; }} to {{ background-position: 220px 220px; }} }}
@keyframes sf-sway {{ from {{ transform: translateX(-14px); }} to {{ transform: translateX(14px); }} }}

/* Snow piled on the composer, cleared now and then by a little plow */
[data-chat-composer-main-surface="true"] {{ position: relative; }}
[data-chat-composer-main-surface="true"]::before {{
  content: ""; position: absolute; left: 10px; right: 10px; top: -16px; height: 22px; z-index: 40; pointer-events: none;
  background: {CAP} center / 100% 100% no-repeat;
  filter: drop-shadow(0 2px 2px rgba(0,0,0,.3));
  animation: sf-cap 42s linear infinite;
}}
[data-chat-composer-main-surface="true"]::after {{
  content: "" !important; display: block !important; position: absolute !important; top: -25px !important; right: auto !important; bottom: auto !important; left: -80px; width: 56px; height: 28px; z-index: 41 !important; pointer-events: none;
  border: 0 !important; border-radius: 0 !important; box-shadow: none !important;
  background: {PLOW} center / contain no-repeat;
  filter: drop-shadow(0 2px 3px rgba(0,0,0,.45));
  opacity: 0;
  animation: sf-plow 42s linear infinite;
}}
@keyframes sf-cap {{
  0%, 58% {{ clip-path: inset(-20px 0 0 0); opacity: 1; }}
  80% {{ clip-path: inset(-20px 0 0 100%); opacity: 1; }}
  88% {{ clip-path: inset(-20px 0 0 100%); opacity: 0; }}
  88.1% {{ clip-path: inset(-20px 0 0 0); opacity: 0; }}
  100% {{ clip-path: inset(-20px 0 0 0); opacity: 1; }}
}}
@keyframes sf-plow {{
  0%, 57.9% {{ left: -80px; opacity: 0; }}
  58% {{ left: -40px; opacity: 1; }}
  80% {{ left: calc(100% - 40px); opacity: 1; }}
  84% {{ left: calc(100% + 6px); opacity: 0; }}
  100% {{ left: calc(100% + 6px); opacity: 0; }}
}}
@media (prefers-reduced-motion: reduce) {{
  [data-workspace-area="conversation"]::before, [data-workspace-area="conversation"]::after,
  [data-chat-composer-main-surface="true"]::before {{ animation: none !important; }}
  [data-chat-composer-main-surface="true"]::after {{ display: none !important; }}
}}

/* Frosted composer */
[data-slot="composer-host"] {{ border-radius: 18px !important; transition: box-shadow .2s ease; }}
.dark [data-slot="composer-host"] {{
  background: {FROST_TL} left top / 230px 230px no-repeat, {FROST_BR} right bottom / 230px 230px no-repeat, rgba(13,19,31,.74) !important;
  backdrop-filter: blur(18px) saturate(150%);
  box-shadow: 0 0 0 1px rgba(170,210,255,.16), 0 14px 40px rgba(0,0,0,.45) !important;
}}
.dark [data-slot="composer-host"]:focus-within {{ box-shadow: 0 0 0 1px rgba(142,203,255,.5), 0 0 50px rgba(142,203,255,.12), 0 14px 40px rgba(0,0,0,.45) !important; }}
:root:not(.dark) [data-slot="composer-host"] {{ box-shadow: 0 0 0 1px #d6e2f1, 0 10px 28px rgba(40,70,120,.08) !important; }}

/* Header: frosted glass with a string of holiday lights */
.dark [data-chat-header] {{
  background: {bulb_layers}, rgba(7,11,18,.6) !important;
  background-size: 180px 10px, 180px 10px, 180px 10px, 180px 10px, 180px 10px, auto !important;
  background-position: left bottom !important;
  background-repeat: repeat-x, repeat-x, repeat-x, repeat-x, repeat-x, no-repeat !important;
  backdrop-filter: blur(14px) saturate(140%);
  border-bottom: 1px solid rgba(170,210,255,.08) !important;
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
.dark .chat-markdown .chat-markdown-table-container > :first-child {{ background: linear-gradient(180deg, rgba(18,27,43,.88), rgba(11,17,28,.88)) !important; border: 1px solid rgba(170,210,255,.16) !important; box-shadow: 0 10px 30px rgba(0,0,0,.32), inset 0 1px 0 rgba(255,255,255,.04) !important; backdrop-filter: blur(10px); }}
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
.dark .chat-markdown-codeblock {{ background: rgba(9,14,23,.9) !important; box-shadow: 0 8px 28px rgba(0,0,0,.3); backdrop-filter: blur(10px); }}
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
  "variants": {"light": {"canvas": "#f3f7fc", "chrome": "#f3f7fc", "toolbar": "#f3f7fc", "surface": "#ffffff", "surfaceRaised": "#ffffff",
    "text": "#16202e", "textMuted": "#5d6b80", "border": "#d9e4f2", "accent": "#2b6cb0", "accentForeground": "#ffffff", "focus": "#2b6cb0",
    "messageSurface": "#e3effc", "messageForeground": "#16202e", "codeBackground": "#eef3f9", "sidebar": "#eaf1f9",
    "sidebarRowHover": "#e0e9f4", "sidebarRowSelected": "#d7e6f7", "sidebarBorder": "#d9e4f2"}},
  "css": css,
}
json.dump(theme, open("/tmp/snow-art/snowfall.json", "w"), indent=2)
open("/tmp/snow-art/snowfall.css", "w").write(css)
print(len(css))
