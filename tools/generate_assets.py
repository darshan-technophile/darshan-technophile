#!/usr/bin/env python3
"""Generate animated SVG assets for darshan-technophile's GitHub profile README.
All animation is CSS/SMIL inside the SVG so it runs when GitHub serves it as an <img>.
No external fonts/resources (blocked inside SVG-as-image) - system font stacks only.
"""
import json, math, os, random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")
os.makedirs(ASSETS, exist_ok=True)

SANS = "'Segoe UI', Ubuntu, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, 'Cascadia Code', Consolas, 'Liberation Mono', monospace"
BG = "#0d1117"

def write(name, svg):
    p = os.path.join(ASSETS, name)
    with open(p, "w") as f:
        f.write(svg)
    print(name, len(svg))

# ---------------------------------------------------------------- header
def header():
    roles = [
        "agentic AI · LLMs · computer vision",
        "Linux dev — systems tools &amp; input hacks",
        "building agents, tools &amp; games",
        "17 · Grade 12 · Chennai, India",
    ]
    role_texts = ""
    for i, r in enumerate(roles):
        role_texts += f'<text class="role r{i}" x="106" y="196" font-family="{MONO}" font-size="25" fill="#c9d1d9">{r}</text>\n'
    # ticker content repeated for seamless marquee
    tick = "KAICLAW ✦ STILLPAD ✦ BIOVERSE HUB ✦ UNWALLED ✦ SIGHTLINE ✦ F90M DECK ✦ VOXEL MAYHEM ✦ "
    stars = ""
    random.seed(7)
    for _ in range(46):
        x, y = random.randint(10, 1190), random.randint(8, 300)
        r = random.choice([1, 1.4, 1.8, 2.4])
        d = round(random.uniform(0, 4), 2)
        stars += f'<circle class="tw" style="animation-delay:{d}s" cx="{x}" cy="{y}" r="{r}" fill="#e6edf3"/>\n'
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="360" viewBox="0 0 1200 360" role="img" aria-label="Darshan Saravanan — building apps, games and AI tools">
<style>
  .orb1 {{ animation: drift1 14s ease-in-out infinite alternate; }}
  .orb2 {{ animation: drift2 18s ease-in-out infinite alternate; }}
  .orb3 {{ animation: drift1 22s ease-in-out infinite alternate-reverse; }}
  @keyframes drift1 {{ from {{ transform: translate(0,0); }} to {{ transform: translate(90px,36px); }} }}
  @keyframes drift2 {{ from {{ transform: translate(0,0); }} to {{ transform: translate(-110px,-28px); }} }}
  .tw {{ animation: twinkle 3.2s ease-in-out infinite; opacity:.25; }}
  @keyframes twinkle {{ 0%,100% {{ opacity:.15; }} 50% {{ opacity:.95; }} }}
  .name {{ animation: hue 9s linear infinite; }}
  @keyframes hue {{ 0% {{ filter: hue-rotate(0deg); }} 100% {{ filter: hue-rotate(360deg); }} }}
  .role {{ opacity:0; animation: cycle 16s ease-in-out infinite; }}
  .r0 {{ animation-delay:0s; }} .r1 {{ animation-delay:4s; }} .r2 {{ animation-delay:8s; }} .r3 {{ animation-delay:12s; }}
  @keyframes cycle {{ 0% {{ opacity:0; transform: translateY(14px); }} 4% {{ opacity:1; transform: translateY(0); }}
    21% {{ opacity:1; transform: translateY(0); }} 25% {{ opacity:0; transform: translateY(-14px); }} 100% {{ opacity:0; }} }}
  .cursor {{ animation: blink 1.05s steps(1) infinite; }}
  @keyframes blink {{ 0%,49% {{ opacity:1; }} 50%,100% {{ opacity:0; }} }}
  .ring {{ transform-origin: 1018px 150px; animation: spin 26s linear infinite; }}
  .ring2 {{ transform-origin: 1018px 150px; animation: spinr 17s linear infinite; }}
  @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
  @keyframes spinr {{ to {{ transform: rotate(-360deg); }} }}
  .pulse {{ transform-origin: 1018px 150px; animation: pulse 3.4s ease-in-out infinite; }}
  @keyframes pulse {{ 0%,100% {{ transform: scale(1); }} 50% {{ transform: scale(1.055); }} }}
  .ticker {{ animation: marquee 32s linear infinite; }}
  @keyframes marquee {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-1344px); }} }}
  .scan {{ animation: scan 7s ease-in-out infinite alternate; }}
  @keyframes scan {{ from {{ transform: translateX(-260px); }} to {{ transform: translateX(1300px); }} }}
  .eq {{ transform-box: fill-box; transform-origin: 50% 100%; animation: eq 1.1s ease-in-out infinite alternate; }}
  @keyframes eq {{ from {{ transform: scaleY(.25); }} to {{ transform: scaleY(1); }} }}
</style>
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#0d1117"/><stop offset=".55" stop-color="#101827"/><stop offset="1" stop-color="#160f24"/>
  </linearGradient>
  <linearGradient id="nameg" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#22d3ee"/><stop offset=".45" stop-color="#a78bfa"/><stop offset=".8" stop-color="#f472b6"/><stop offset="1" stop-color="#facc15"/>
  </linearGradient>
  <radialGradient id="o1"><stop offset="0" stop-color="#22d3ee" stop-opacity=".5"/><stop offset="1" stop-color="#22d3ee" stop-opacity="0"/></radialGradient>
  <radialGradient id="o2"><stop offset="0" stop-color="#a855f7" stop-opacity=".5"/><stop offset="1" stop-color="#a855f7" stop-opacity="0"/></radialGradient>
  <radialGradient id="o3"><stop offset="0" stop-color="#ec4899" stop-opacity=".42"/><stop offset="1" stop-color="#ec4899" stop-opacity="0"/></radialGradient>
  <linearGradient id="scan" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#ffffff" stop-opacity="0"/><stop offset=".5" stop-color="#ffffff" stop-opacity=".07"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/>
  </linearGradient>
  <pattern id="grid" width="34" height="34" patternUnits="userSpaceOnUse">
    <path d="M34 0H0V34" fill="none" stroke="#ffffff" stroke-opacity=".045"/>
  </pattern>
  <clipPath id="clip"><rect width="1200" height="360" rx="18"/></clipPath>
</defs>
<g clip-path="url(#clip)">
  <rect width="1200" height="360" fill="url(#bg)"/>
  <rect width="1200" height="360" fill="url(#grid)"/>
  <circle class="orb1" cx="180" cy="60" r="270" fill="url(#o1)"/>
  <circle class="orb2" cx="1030" cy="40" r="300" fill="url(#o2)"/>
  <circle class="orb3" cx="760" cy="360" r="280" fill="url(#o3)"/>
  {stars}
  <rect class="scan" x="0" y="0" width="240" height="360" fill="url(#scan)"/>

  <text x="72" y="78" font-family="{MONO}" font-size="19" letter-spacing="4" fill="#22d3ee">$ whoami</text>
  <text class="name" x="68" y="152" font-family="{SANS}" font-size="65" font-weight="800" letter-spacing="1" fill="url(#nameg)">DARSHAN SARAVANAN</text>
  <text x="72" y="196" font-family="{MONO}" font-size="25" fill="#58a6ff">&gt;</text>
  {role_texts}
  <rect class="cursor" x="72" y="216" width="13" height="26" fill="#22d3ee"/>
  <text x="96" y="238" font-family="{MONO}" font-size="20" fill="#8b949e">currently: agentic AI 🦞 · LLMs · computer vision 👁️ · Linux dev 🐧</text>

  <!-- monogram core -->
  <circle class="ring" cx="1018" cy="150" r="104" fill="none" stroke="#22d3ee" stroke-opacity=".55" stroke-width="2" stroke-dasharray="10 14"/>
  <circle class="ring2" cx="1018" cy="150" r="86" fill="none" stroke="#f472b6" stroke-opacity=".6" stroke-width="2" stroke-dasharray="4 10"/>
  <g class="pulse">
    <polygon points="1018,82 1077,116 1077,184 1018,218 959,184 959,116" fill="#0d1117" fill-opacity=".72" stroke="url(#nameg)" stroke-width="3"/>
    <text x="1018" y="166" text-anchor="middle" font-family="{SANS}" font-size="52" font-weight="800" fill="#e6edf3">DS</text>
  </g>
  <g fill="#22d3ee">
    <rect class="eq" style="animation-delay:0s"    x="964"  y="248" width="9" height="34" rx="3"/>
    <rect class="eq" style="animation-delay:.15s"  x="981"  y="248" width="9" height="34" rx="3" fill="#a78bfa"/>
    <rect class="eq" style="animation-delay:.3s"   x="998"  y="248" width="9" height="34" rx="3" fill="#f472b6"/>
    <rect class="eq" style="animation-delay:.45s"  x="1015" y="248" width="9" height="34" rx="3" fill="#facc15"/>
    <rect class="eq" style="animation-delay:.6s"   x="1032" y="248" width="9" height="34" rx="3" fill="#34d399"/>
    <rect class="eq" style="animation-delay:.75s"  x="1049" y="248" width="9" height="34" rx="3"/>
  </g>

  <!-- ticker -->
  <rect x="0" y="308" width="1200" height="52" fill="#000000" fill-opacity=".38"/>
  <line x1="0" y1="308" x2="1200" y2="308" stroke="url(#nameg)" stroke-width="2"/>
  <g class="ticker" font-family="{MONO}" font-size="21" letter-spacing="3" fill="#c9d1d9">
    <text x="1344" y="342">{tick}</text>
    <text x="1344" y="342">{tick}</text>
  </g>
</g>
<rect width="1198" height="358" x="1" y="1" rx="18" fill="none" stroke="#30363d"/>
</svg>'''
    write("header.svg", svg)

# ---------------------------------------------------------------- divider
def divider():
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="42" viewBox="0 0 1200 42" role="img" aria-label="">
<style>
  .wave {{ animation: slide 5s linear infinite; }}
  @keyframes slide {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-200px); }} }}
  .dot {{ animation: travel 6s ease-in-out infinite alternate; }}
  @keyframes travel {{ from {{ transform: translateX(0); }} to {{ transform: translateX(1120px); }} }}
</style>
<defs>
  <linearGradient id="g" x1="0" x2="1">
    <stop offset="0" stop-color="#22d3ee"/><stop offset=".5" stop-color="#a78bfa"/><stop offset="1" stop-color="#f472b6"/>
  </linearGradient>
  <clipPath id="c"><rect width="1200" height="42"/></clipPath>
</defs>
<g clip-path="url(#c)">
  <g class="wave" fill="none" stroke="url(#g)" stroke-width="3" stroke-linecap="round" opacity=".9">
    <path d="M0 21 Q50 2 100 21 T200 21 T300 21 T400 21 T500 21 T600 21 T700 21 T800 21 T900 21 T1000 21 T1100 21 T1200 21 T1300 21 T1400 21"/>
  </g>
  <circle class="dot" cx="40" cy="21" r="6" fill="#facc15"/>
  <circle class="dot" cx="40" cy="21" r="13" fill="#facc15" opacity=".25"/>
</g>
</svg>'''
    write("divider.svg", svg)

# ---------------------------------------------------------------- project cards
CARDS = [
    # file, title, tagline lines, tech, accent1, accent2, motif, badge
    ("card-unwalled.svg", "🎧 UNWALLED", ["Music without paywalls.", "Premium features — free. Android,", "Linux &amp; Raspberry Pi."],
     "Kotlin · Tauri · TypeScript", "#22d3ee", "#34d399", "eq", "● LIVE"),
    ("card-kaiclaw.svg", "🦞 KAICLAW", ["An AI agent that lives on a", "keypad phone — voice, vision,", "schedules &amp; tools on KaiOS."],
     "KaiOS · ES5 · Cloudflare Workers AI", "#fb923c", "#ef4444", "claw", "● NEW"),
    ("card-stillpad.svg", "🖱️ STILLPAD", ["Your Magic Mouse, stationary —", "a full touchpad on Linux.", "Taps, swipes &amp; pinch zoom."],
     "Python · evdev · uinput · GTK", "#58a6ff", "#34d399", "pad", "● NEW"),
    ("card-f90mdeck.svg", "📟 F90M DECK", ["A desk deck for the Jio F90M —", "GIF drop, live PC stats,", "shared todos &amp; remote control."],
     "KaiOS · GerdaOS · Python", "#facc15", "#fb923c", "phone", "● NEW"),
    ("card-sidescreen.svg", "🖥️ F90M SIDESCREEN", ["Your Jio F90M is now a second", "monitor for any Linux PC —", "extend, mirror, keypad mouse."],
     "GerdaOS · Python · xrandr · ffmpeg", "#2ee6a8", "#22d3ee", "monitor", "● NEW"),
    ("card-bioverse.svg", "🧬 BIOVERSE HUB", ["NCERT Biology, Classes 10–12 —", "38 labelled 3D models, notes", "for all 37 chapters."],
     "React · 3D models · Smartboard Mode", "#34d399", "#a78bfa", "dna", "● CO-CREATED"),
    ("card-voxel.svg", "🧊 VOXEL MAYHEM", ["Neon City Chaos — a cyberpunk", "GTA-style voxel sandbox in", "the browser. Drive. Rampage."],
     "JavaScript · Canvas · Web Audio", "#f472b6", "#facc15", "cubes", "● PLAYABLE"),
    ("card-neonwallball.svg", "🏐 NEON WALL BALL", ["AR browser game — draw neon", "targets on your webcam feed,", "then physically hit them."],
     "JavaScript · Webcam · Motion tracking", "#facc15", "#fb923c", "target", "● AR GAME"),
    ("card-auranav.svg", "👁️ AURANAV", ["“Digital eyes” for the visually", "impaired — LLMs + RAG +", "computer vision assistive AI."],
     "LLMs · RAG · MediaPipe · CV", "#a78bfa", "#22d3ee", "radar", "● ACCESSIBILITY"),
    ("card-sana.svg", "🤖 PROJEKT S.A.N.A", ["Secure, Autonomous, Non-intrusive", "Assistant — privacy-first open-", "source virtual assistant."],
     "Python · Streamlit · AI", "#34d399", "#22d3ee", "orb", "● OPEN SOURCE"),
    ("card-sightline.svg", "🛰️ SIGHTLINE", ["Local peer-to-peer screen share,", "file share &amp; messaging.", "No middleman."],
     "TypeScript · WebRTC · P2P", "#58a6ff", "#a78bfa", "nodes", "● P2P"),
    ("card-penwarriors.svg", "🖊️ PEN WARRIORS", ["The classroom pen fight,", "digitised — cyberpunk arena.", "Ring them out or break them."],
     "HTML · Canvas · Physics", "#f472b6", "#22d3ee", "pens", "● GAME"),
    ("card-dartboard.svg", "🎯 AR DARTBOARD", ["A dartboard that lives in", "augmented reality.", "Aim carefully."],
     "TypeScript · AR · Web", "#ef4444", "#facc15", "dart", "● AR GAME"),
    ("card-invaders.svg", "👾 VOXEL INVADERS", ["Voxel space invaders,", "rebuilt for the browser.", "Defend the grid."],
     "TypeScript · Firebase · Game", "#34d399", "#a78bfa", "invader", "● GAME"),
    ("card-portal.svg", "🌀 AR PORTAL THINGY", ["Portals to otherworldly", "dimensions, in AR.", "Step through."],
     "JavaScript · Vite · AR", "#a78bfa", "#f472b6", "portal", "● AR"),
    ("card-camstride.svg", "🏃 CAMSTRIDE", ["3D cardio endless runner", "controlled by real-time", "MediaPipe pose tracking."],
     "Three.js · MediaPipe · React", "#34d399", "#22d3ee", "runner", "● MEDIAPIPE"),
    ("card-spacegame.svg", "🚀 SPACEGAME", ["Steer a spaceship with your", "arms — pose estimation is", "the controller."],
     "MediaPipe.js · Pose · Webcam", "#58a6ff", "#22d3ee", "rocket", "● PLAYABLE"),
    ("card-boxing.svg", "🥊 BOXING GAME", ["Punch the bags with your", "actual arms. MediaPipe", "tracks every swing."],
     "MediaPipe.js · Pose · Webcam", "#fb923c", "#ef4444", "boxing", "● PLAYABLE"),
]

def motif(kind, a, b):
    if kind == "eq":
        bars = ""
        for i in range(7):
            bars += f'<rect class="eq" style="animation-delay:{i*0.13:.2f}s" x="{430+i*16}" y="128" width="9" height="62" rx="4" fill="{a if i%2==0 else b}"/>'
        return bars
    if kind == "cubes":
        cubes = ""
        for i, (x, y, s, d) in enumerate([(438,120,34,0),(486,158,26,.6),(452,176,20,1.1),(508,112,18,.3)]):
            cubes += (f'<g class="float" style="animation-delay:{d}s">'
                      f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="5" fill="none" stroke="{a if i%2==0 else b}" stroke-width="3"/>'
                      f'<rect x="{x+7}" y="{y-7}" width="{s}" height="{s}" rx="5" fill="none" stroke="{b if i%2==0 else a}" stroke-width="2" opacity=".55"/></g>')
        return cubes
    if kind == "flow":
        lines = ""
        for i, y in enumerate([122, 146, 170, 194]):
            lines += f'<path class="flow" style="animation-delay:{i*0.35:.2f}s" d="M420 {y} C 465 {y-22}, 490 {y+22}, 540 {y}" fill="none" stroke="{a if i%2==0 else b}" stroke-width="3" stroke-dasharray="7 9" stroke-linecap="round"/>'
        return lines + f'<circle cx="428" cy="158" r="7" fill="{b}"><animate attributeName="r" values="5;9;5" dur="2s" repeatCount="indefinite"/></circle>'
    if kind == "radar":
        rings = ""
        for i, d in enumerate([0, 1, 2]):
            rings += f'<circle class="radar" style="animation-delay:{d}s" cx="482" cy="158" r="14" fill="none" stroke="{a}" stroke-width="2.5"/>'
        return rings + f'<circle cx="482" cy="158" r="11" fill="{b}"/><circle cx="482" cy="158" r="4.5" fill="#0d1117"/>'
    if kind == "orb":
        return (f'<circle class="spin-slow" cx="482" cy="158" r="42" fill="none" stroke="{a}" stroke-width="2" stroke-dasharray="6 10"/>'
                f'<circle class="spin-rev" cx="482" cy="158" r="30" fill="none" stroke="{b}" stroke-width="2" stroke-dasharray="3 7"/>'
                f'<circle cx="482" cy="158" r="15" fill="{a}"><animate attributeName="r" values="12;17;12" dur="2.6s" repeatCount="indefinite"/></circle>')

    if kind == "target":
        rings = "".join(
            f'<circle cx="482" cy="158" r="{r}" fill="none" stroke="{a if i%2==0 else b}" stroke-width="3" opacity="{1-i*0.22:.2f}"/>'
            for i, r in enumerate([52, 38, 24]))
        ball = (f'<circle r="10" fill="{b}"><animateMotion dur="3.2s" repeatCount="indefinite" '
                f'path="M420,205 Q460,105 500,158 T545,120"/></circle>'
                f'<circle r="17" fill="{b}" opacity=".25"><animateMotion dur="3.2s" repeatCount="indefinite" '
                f'path="M420,205 Q460,105 500,158 T545,120"/></circle>')
        return rings + f'<circle cx="482" cy="158" r="8" fill="{a}"/>' + ball

    if kind == "pens":
        return (f'<g class="float"><rect x="448" y="118" width="14" height="92" rx="7" fill="{a}" transform="rotate(28 455 164)"/>'
                f'<polygon points="486,196 498,222 474,208" fill="{b}"/></g>'
                f'<g class="float" style="animation-delay:.7s"><rect x="500" y="118" width="14" height="92" rx="7" fill="{b}" transform="rotate(-28 507 164)"/>'
                f'<polygon points="476,196 464,222 488,208" fill="{a}"/></g>'
                f'<text x="482" y="128" text-anchor="middle" font-size="30" fill="#facc15">✦</text>')
    if kind == "dart":
        rings = "".join(f'<circle cx="482" cy="158" r="{r}" fill="none" stroke="{a if i%2==0 else b}" stroke-width="5" opacity="{1-i*0.18:.2f}"/>'
                        for i, r in enumerate([54, 40, 26, 13]))
        return rings + (f'<g class="float"><line x1="482" y1="158" x2="540" y2="104" stroke="#e6edf3" stroke-width="4" stroke-linecap="round"/>'
                        f'<polygon points="540,104 522,104 540,122" fill="{b}"/></g>')
    if kind == "invader":
        rows = ["00100000100","00010001000","00111111100","01101110110","11111111111","10111111101","10100000101","00011011000"]
        px = ""
        for r, row in enumerate(rows):
            for c, ch in enumerate(row):
                if ch == "1":
                    px += f'<rect x="{428+c*10}" y="{112+r*10}" width="9" height="9" rx="2" fill="{a if r%2==0 else b}"/>'
        return f'<g class="float">{px}</g>'
    if kind == "portal":
        return (f'<ellipse class="spin-slow" cx="482" cy="158" rx="42" ry="58" fill="none" stroke="{a}" stroke-width="4" stroke-dasharray="12 9"/>'
                f'<ellipse class="spin-rev" cx="482" cy="158" rx="28" ry="44" fill="none" stroke="{b}" stroke-width="3" stroke-dasharray="5 8"/>'
                f'<ellipse cx="482" cy="158" rx="15" ry="30" fill="{a}" opacity=".55">'
                f'<animate attributeName="opacity" values=".3;.75;.3" dur="2.4s" repeatCount="indefinite"/></ellipse>')
    if kind == "rocket":
        stars = "".join(f'<circle class="tw2" style="animation-delay:{i*0.4:.1f}s" cx="{x}" cy="{y}" r="2.6" fill="#e6edf3"/>'
                        for i, (x, y) in enumerate([(432,116),(528,122),(446,200),(532,196),(482,104)]))
        return stars + (f'<g class="float"><polygon points="482,104 508,168 456,168" fill="{a}"/>'
                        f'<circle cx="482" cy="142" r="11" fill="#0d1117"/><circle cx="482" cy="142" r="7" fill="{b}"/>'
                        f'<polygon points="456,168 436,196 462,182" fill="{b}"/><polygon points="508,168 528,196 502,182" fill="{b}"/>'
                        f'<polygon class="flame" points="470,172 494,172 482,212" fill="#fb923c"/></g>')
    if kind == "boxing":
        return (f'<g class="swing"><line x1="500" y1="100" x2="500" y2="122" stroke="#8b949e" stroke-width="4"/>'
                f'<rect x="478" y="122" width="44" height="82" rx="20" fill="{a}"/>'
                f'<rect x="478" y="146" width="44" height="10" fill="{b}"/></g>'
                f'<g class="punch"><circle cx="442" cy="158" r="24" fill="{b}"/>'
                f'<rect x="414" y="146" width="18" height="24" rx="6" fill="{a}"/></g>')
    if kind == "claw":
        return (f'<g class="float"><circle cx="482" cy="168" r="30" fill="{a}"/>'
                f'<circle cx="470" cy="158" r="5" fill="#0d1117"/><circle cx="494" cy="158" r="5" fill="#0d1117"/>'
                f'<path d="M452 150 Q414 128 424 100 Q448 104 456 128" fill="none" stroke="{b}" stroke-width="9" stroke-linecap="round"/>'
                f'<path d="M512 150 Q550 128 540 100 Q516 104 508 128" fill="none" stroke="{b}" stroke-width="9" stroke-linecap="round"/>'
                f'<path d="M462 140 Q452 112 438 104 M502 140 Q512 112 526 104" fill="none" stroke="{a}" stroke-width="4" stroke-linecap="round"/></g>')
    if kind == "pad":
        trail = "".join(f'<circle cx="{452+i*17}" cy="{196-i*13}" r="{4+i}" fill="{b}" opacity="{0.35+i*0.16:.2f}"/>' for i in range(4))
        return (f'<rect x="428" y="104" width="112" height="104" rx="52" fill="none" stroke="{a}" stroke-width="4"/>'
                f'<path class="flow" d="M448 192 C 472 150, 496 168, 520 128" fill="none" stroke="{b}" stroke-width="3.5" stroke-dasharray="6 8" stroke-linecap="round"/>'
                + trail)
    if kind == "monitor":
        return (f'<g class="float"><rect x="416" y="104" width="78" height="56" rx="8" fill="none" stroke="{a}" stroke-width="4"/>'
                f'<rect x="426" y="114" width="58" height="36" rx="4" fill="{a}" opacity=".35"/>'
                f'<path d="M455 160 v14 M438 178 h34" stroke="{a}" stroke-width="4" stroke-linecap="round"/>'
                f'<path d="M500 128 h14" stroke="{b}" stroke-width="4" stroke-linecap="round" stroke-dasharray="2 7"/>'
                f'<rect x="520" y="100" width="34" height="66" rx="9" fill="none" stroke="{b}" stroke-width="4"/>'
                f'<rect x="527" y="110" width="20" height="26" rx="3" fill="{b}" opacity=".8"/>'
                f'<circle cx="537" cy="152" r="4" fill="{b}"/></g>')
    if kind == "phone":
        keys = "".join(f'<circle cx="{462+c*20}" cy="{168+r*17}" r="5" fill="{a if (r+c)%2==0 else b}"/>' for r in range(3) for c in range(3))
        return (f'<g class="float"><rect x="444" y="96" width="76" height="122" rx="14" fill="none" stroke="{a}" stroke-width="4"/>'
                f'<rect x="456" y="110" width="52" height="38" rx="6" fill="{b}" opacity=".75"/>'
                + keys + '</g>')
    if kind == "dna":
        rungs = "".join(f'<line x1="{462+ (18 if i%2 else -2)}" y1="{108+i*17}" x2="{502-(18 if i%2 else -2)}" y2="{108+i*17}" stroke="{b}" stroke-width="3" opacity=".8"/>' for i in range(6))
        return (f'<path class="flow" d="M462 100 C 512 128, 452 158, 502 190" fill="none" stroke="{a}" stroke-width="4" stroke-linecap="round"/>'
                f'<path class="flow" d="M502 100 C 452 128, 512 158, 462 190" fill="none" stroke="{b}" stroke-width="4" stroke-linecap="round"/>'
                + rungs)
    if kind == "runner":
        track = "".join(f'<line class="flow" x1="{424+i*6}" y1="206" x2="{452+i*22}" y2="206" stroke="{a}" stroke-width="4" stroke-linecap="round"/>' for i in range(4))
        return (track + f'<g class="float"><circle cx="492" cy="112" r="13" fill="{b}"/>'
                f'<path d="M488 126 L472 158 L448 176 M472 158 L500 172 L522 158 M484 136 L456 150 M484 136 L514 128" fill="none" stroke="{a}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></g>')
    if kind == "nodes":
        pts = [(438,128),(512,116),(482,168),(528,192),(446,196)]
        links = "".join(f'<line class="flow" x1="{pts[i][0]}" y1="{pts[i][1]}" x2="{pts[j][0]}" y2="{pts[j][1]}" stroke="{a}" stroke-width="2" stroke-dasharray="5 7" opacity=".8"/>'
                        for i, j in [(0,1),(0,2),(1,2),(2,3),(2,4),(4,3)])
        dots = "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="{b if i%2 else a}"><animate attributeName="r" values="6;9;6" dur="{1.8+i*0.3:.1f}s" repeatCount="indefinite"/></circle>'
                       for i, (x, y) in enumerate(pts))
        return links + dots
    return ""

def card(fname, title, lines, tech, a, b, kind, badge):
    body = ""
    for i, ln in enumerate(lines):
        body += f'<text x="34" y="{104+i*27}" font-family="{SANS}" font-size="19" fill="#c9d1d9">{ln}</text>\n'
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="560" height="248" viewBox="0 0 560 248" role="img" aria-label="{title}">
<style>
  .border {{ stroke-dasharray: 150 42; animation: march 3.6s linear infinite; }}
  @keyframes march {{ to {{ stroke-dashoffset: -384; }} }}
  .eq {{ transform-box: fill-box; transform-origin: 50% 100%; animation: eq 1s ease-in-out infinite alternate; }}
  @keyframes eq {{ from {{ transform: scaleY(.22); }} to {{ transform: scaleY(1); }} }}
  .float {{ animation: float 3.4s ease-in-out infinite alternate; }}
  @keyframes float {{ from {{ transform: translateY(0) rotate(0deg); }} to {{ transform: translateY(-13px) rotate(4deg); }} }}
  .flow {{ animation: flow 1.5s linear infinite; }}
  @keyframes flow {{ to {{ stroke-dashoffset: -32; }} }}
  .radar {{ transform-box: fill-box; transform-origin: center; animation: radar 3s ease-out infinite; opacity:0; }}
  @keyframes radar {{ 0% {{ transform: scale(.4); opacity:.95; }} 100% {{ transform: scale(3.1); opacity:0; }} }}
  .spin-slow {{ transform-box: fill-box; transform-origin: center; animation: spin 14s linear infinite; }}
  .spin-rev {{ transform-box: fill-box; transform-origin: center; animation: spinr 9s linear infinite; }}
  @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
  @keyframes spinr {{ to {{ transform: rotate(-360deg); }} }}
  .glow {{ animation: glow 4.5s ease-in-out infinite alternate; }}
  .swing {{ transform-box: fill-box; transform-origin: 50% 0%; animation: swing 2.2s ease-in-out infinite alternate; }}
  @keyframes swing {{ from {{ transform: rotate(-9deg); }} to {{ transform: rotate(9deg); }} }}
  .punch {{ animation: punch 1.15s ease-in-out infinite alternate; }}
  @keyframes punch {{ from {{ transform: translateX(0); }} to {{ transform: translateX(26px); }} }}
  .flame {{ transform-box: fill-box; transform-origin: 50% 0%; animation: flame .32s ease-in-out infinite alternate; }}
  @keyframes flame {{ from {{ transform: scaleY(.72); }} to {{ transform: scaleY(1.18); }} }}
  .tw2 {{ animation: tw2 1.8s ease-in-out infinite; }}
  @keyframes tw2 {{ 0%,100% {{ opacity:.25; }} 50% {{ opacity:1; }} }}
  @keyframes glow {{ from {{ opacity:.45; }} to {{ opacity:.95; }} }}
</style>
<defs>
  <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/>
  </linearGradient>
  <radialGradient id="halo"><stop offset="0" stop-color="{a}" stop-opacity=".34"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient>
  <clipPath id="c"><rect width="560" height="248" rx="16"/></clipPath>
</defs>
<g clip-path="url(#c)">
  <rect width="560" height="248" fill="#0d1117"/>
  <circle class="glow" cx="500" cy="30" r="210" fill="url(#halo)"/>
  <rect x="0" y="0" width="7" height="248" fill="url(#g)"/>
  {motif(kind, a, b)}
  <text x="34" y="58" font-family="{SANS}" font-size="31" font-weight="800" letter-spacing=".5" fill="#e6edf3">{title}</text>
  {body}
  <text x="34" y="222" font-family="{MONO}" font-size="16.5" fill="{a}">{tech}</text>
  <text x="526" y="44" text-anchor="end" font-family="{MONO}" font-size="14" letter-spacing="2" fill="{b}">{badge}</text>
</g>
<rect x="1.5" y="1.5" width="557" height="245" rx="16" fill="none" stroke="#30363d" stroke-width="2"/><rect class="border" x="1.5" y="1.5" width="557" height="245" rx="16" fill="none" stroke="url(#g)" stroke-width="2.5"/>
</svg>'''
    write(fname, svg)

# ---------------------------------------------------------------- contributions heatmap + snake dot
def heatmap():
    data = json.load(open(os.path.join(ROOT, "tools", "contributions.json")))
    contribs = data["contributions"]
    total = data["total"]["lastYear"]
    colors = ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"]
    cell, gap = 17, 4
    step = cell + gap
    x0, y0 = 46, 78
    # align: first date weekday (Mon=0 in python; GitHub rows Sun..Sat)
    import datetime
    first = datetime.date.fromisoformat(contribs[0]["date"])
    start_row = (first.weekday() + 1) % 7  # Sunday=0
    cells = ""
    max_col = 0
    for i, c in enumerate(contribs):
        pos = i + start_row
        col, row = pos // 7, pos % 7
        max_col = max(max_col, col)
        delay = round(col * 0.045, 2)
        cells += (f'<rect class="cell" style="animation-delay:{delay}s" x="{x0+col*step}" y="{y0+row*step}" '
                  f'width="{cell}" height="{cell}" rx="4" fill="{colors[c["level"]]}">'
                  f'<title>{c["date"]}: {c["count"]} contributions</title></rect>\n')
    width = x0 + (max_col + 1) * step + 30
    height = y0 + 7 * step + 46
    # serpentine path for the travelling glow dot (row by row)
    pts = []
    for row in range(7):
        cols = range(max_col + 1) if row % 2 == 0 else range(max_col, -1, -1)
        for col in cols:
            pts.append(f"{x0+col*step+cell/2},{y0+row*step+cell/2}")
    path = "M" + " L".join(pts)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{total} contributions in the last year">
<style>
  .cell {{ opacity:.8; animation: wave 5.5s ease-in-out infinite; }}
  @keyframes wave {{ 0%,100% {{ opacity:.72; }} 12% {{ opacity:1; }} 30% {{ opacity:.85; }} }}
</style>
<defs>
  <linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#22d3ee"/><stop offset=".5" stop-color="#39d353"/><stop offset="1" stop-color="#f472b6"/></linearGradient>
  <clipPath id="c"><rect width="{width}" height="{height}" rx="16"/></clipPath>
</defs>
<g clip-path="url(#c)">
  <rect width="{width}" height="{height}" fill="#0d1117"/>
  <text x="46" y="44" font-family="{MONO}" font-size="21" fill="#e6edf3">🐍 <tspan fill="#39d353" font-weight="700">{total} contributions</tspan> in the last year — the snake is always hungry</text>
  {cells}
  <circle r="17" fill="#39d353" opacity=".22">
    <animateMotion dur="34s" repeatCount="indefinite" path="{path}"/>
  </circle>
  <circle r="7.5" fill="#facc15" stroke="#0d1117" stroke-width="2">
    <animateMotion dur="34s" repeatCount="indefinite" path="{path}"/>
  </circle>
  <text x="46" y="{height-14}" font-family="{MONO}" font-size="14" fill="#8b949e">less</text>
  {''.join(f'<rect x="{92+i*21}" y="{height-27}" width="15" height="15" rx="3.5" fill="{colors[i]}"/>' for i in range(5))}
  <text x="{92+5*21+6}" y="{height-14}" font-family="{MONO}" font-size="14" fill="#8b949e">more</text>
  <text x="{width-30}" y="{height-14}" text-anchor="end" font-family="{MONO}" font-size="14" fill="#8b949e">@darshan-technophile</text>
</g>
<rect x="1" y="1" width="{width-2}" height="{height-2}" rx="16" fill="none" stroke="#30363d"/>
</svg>'''
    write("contributions.svg", svg)

# ---------------------------------------------------------------- footer
def footer():
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="150" viewBox="0 0 1200 150" role="img" aria-label="Thanks for stopping by">
<style>
  .w1 {{ animation: slide 7s linear infinite; }}
  .w2 {{ animation: slide 11s linear infinite reverse; }}
  @keyframes slide {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-300px); }} }}
  .bob {{ animation: bob 2.6s ease-in-out infinite alternate; }}
  @keyframes bob {{ from {{ transform: translateY(0); }} to {{ transform: translateY(-8px); }} }}
</style>
<defs>
  <linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#22d3ee"/><stop offset=".5" stop-color="#a78bfa"/><stop offset="1" stop-color="#f472b6"/></linearGradient>
  <clipPath id="c"><rect width="1200" height="150" rx="16"/></clipPath>
</defs>
<g clip-path="url(#c)">
  <rect width="1200" height="150" fill="#0d1117"/>
  <g class="w2" fill="url(#g)" opacity=".22">
    <path d="M0 96 Q75 62 150 96 T300 96 T450 96 T600 96 T750 96 T900 96 T1050 96 T1200 96 T1350 96 T1500 96 V150 H0 Z"/>
  </g>
  <g class="w1" fill="url(#g)" opacity=".38">
    <path d="M0 112 Q75 82 150 112 T300 112 T450 112 T600 112 T750 112 T900 112 T1050 112 T1200 112 T1350 112 T1500 112 V150 H0 Z"/>
  </g>
  <text class="bob" x="600" y="58" text-anchor="middle" font-family="{SANS}" font-size="30" font-weight="700" fill="#e6edf3">⭐ star something · 🍴 fork something · 💬 say hi</text>
  <text x="600" y="86" text-anchor="middle" font-family="{MONO}" font-size="17" fill="#8b949e">old bio said “too lazy to add stuff” — so I automated the stuff.</text>
</g>
<rect x="1" y="1" width="1198" height="148" rx="16" fill="none" stroke="#30363d"/>
</svg>'''
    write("footer.svg", svg)

if __name__ == "__main__":
    header(); divider()
    for c in CARDS:
        card(*c)
    heatmap(); footer()
