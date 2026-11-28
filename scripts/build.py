#!/usr/bin/env python3
"""Regenerates assets/*.svg for the profile README.

Edit STACK (or the text constants) below, then run:  python3 scripts/build.py
"""
import html
import math
import random
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
CACHE = Path(__file__).resolve().parent / ".cache"

NAME = "Rahul L S"
HANDLE = "Rahul-8283"
ROLES = [
    ("Dev", "Software engineer"),
    ("AI", "AI systems builder"),
]
MOTTO = "building, breaking, becoming…"
PLAN = [
    "software engineer building AI systems end to end.",
    "RAG pipelines, multi-agent workflows and voice agents,",
    "served by FastAPI and Node.js backends on Postgres, Neo4j and Redis,",
    "and shipped through React, Flutter and Tauri clients.",
    "from the model call to the screen.",
]
AWARDS = [
    "Sambhaash AI, Namespace Hackathon:",
    "3rd place globally, Sarvam AI track: $200 in Sarvam AI credits",
    "for a high-fidelity conversational agent built on Bulbul v3.",
    "Top 50 globally, overall: $20 cash prize,",
    "Work, Finance & Digital Economy theme.",
]

# Icon ids come from skillicons.dev unless listed in SIMPLE or CUSTOM.
STACK = [
    ("Languages", ["cpp", "py", "js", "ts", "dart"]),
    ("Client-Side", ["react", "nextjs", "tailwind", "flutter", "tauri", "html", "css"]),
    ("Server-Side", ["nodejs", "express", "fastapi", "flask"]),
    ("Databases", ["postgres", "mongodb", "redis", "neo4j", "pinecone", "chroma",
                   "turso", "supabase", "firebase"]),
    ("AI-ML", ["sklearn", "pytorch", "tensorflow", "langchain", "langgraph"]),
    ("Others", ["git", "github", "postman", "cloudinary", "twilio", "docker", "aws", "gcp", "azure"]),
]

# simple-icons slug -> glyph colour, drawn on a skillicons-style dark tile.
SIMPLE = {
    "neo4j": "#5B9BD5",
    "turso": "#4FF8D2",
    "cloudinary": "#6C7FF2",
    "twilio": "#F22F46",
}

# Custom or pinned brand glyphs drawn on a 256 box.
CUSTOM = {
    "pinecone": (
        '<g fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M128 52v152"/><path d="M104 84l24-24 24 24"/>'
        '<path d="M88 132l40-34 40 34"/><path d="M96 178l32-30 32 30"/>'
        '<path d="M70 104l-14-6M186 104l14-6M62 156l-16 2M194 156l16 2"/></g>'
    ),
    "chroma": (
        '<clipPath id="lens"><circle cx="104" cy="128" r="54"/></clipPath>'
        '<circle cx="104" cy="128" r="54" fill="#327EFF"/>'
        '<circle cx="152" cy="128" r="54" fill="#FFDE2D"/>'
        '<circle cx="152" cy="128" r="54" fill="#FF6446" clip-path="url(#lens)"/>'
    ),
    "langchain": (
        '<path transform="translate(28 28) scale(8.3333)" fill="#7FC8FF" fill-rule="evenodd" '
        'd="M6.0988 5.9175C2.7359 5.9175 0 8.6462 0 12s2.736 6.0825 6.0988 6.0825h11.8024C21.2641 18.0825 '
        '24 15.3538 24 12s-2.736-6.0825-6.0988-6.0825ZM5.9774 7.851c.493.0124 1.02.2496 1.273.6228.3673.4592'
        '.4778 1.0668.8944 1.4932.5604.6118 1.199 1.1505 1.7161 1.802.4892.5954.8386 1.2937 1.1436 1.9975'
        '.1244.2335.1257.5202.31.7197.0908.1204.5346.4483.4383.5645.0555.1204.4702.286.3263.4027-.1944.04'
        '-.4129.0476-.5616-.1074-.0549.126-.183.0596-.2819.0432a4 4 0 0 0-.025.0736c-.3288.0219-.5754-.3126'
        '-.732-.565-.3111-.168-.6642-.2702-.982-.446-.0182.2895.0452.6485-.231.8353-.014.5565.8436.0656'
        '.9222.4804-.061.0067-.1286-.0095-.1774.0373-.2239.2172-.4805-.1645-.7385-.007-.3464.174-.3808.3161'
        '-.8096.352-.0237-.0359-.0143-.0592.0059-.0811.1207-.1399.1295-.3046.3356-.3643-.2122-.0334-.3899.0833'
        '-.5686.1757-.2323.095-.2304-.2141-.5878.0164-.0396-.0322-.0208-.0615.0018-.0864.0908-.1107.2102-.127'
        '.345-.1208-.663-.3686-.9751.4507-1.2813.0432-.092.0243-.1265.1068-.1845.1652-.05-.0548-.0123-.1212'
        '-.0099-.1857-.0598-.028-.1356-.041-.1179-.1366-.1171-.0395-.1988.0295-.286.0952-.0787-.0608.0532'
        '-.1492.0776-.2125.0702-.1216.23-.025.3111-.1126.2306-.1308.552.0814.8155.0455.203.0255.4544-.1825'
        '.3526-.39-.2171-.2767-.179-.6386-.1839-.9695-.0268-.1929-.491-.4382-.6252-.6462-.1659-.1873-.295'
        '-.4047-.4243-.6182-.4666-.9008-.3198-2.0584-.9077-2.8947-.266.1466-.6125.0774-.8418-.119-.1238.1125'
        '-.1292.2598-.139.4161-.297-.2962-.2593-.8559-.022-1.1855.0969-.1302.2127-.2373.342-.3316.0292-.0213'
        '.0391-.0419.0385-.0747.1174-.5267.5764-.7391 1.0694-.7267m12.4071.46c.5575 0 1.0806.2159 1.474.6082'
        's.61.9145.61 1.4704c0 .556-.2167 1.078-.61 1.4698v.0006l-.902.8995a2.08 2.08 0 0 1-.8597.5166'
        'l-.0164.0047-.0058.0164a2.05 2.05 0 0 1-.474.7308l-.9018.8995c-.3934.3924-.917.6083-1.4745.6083'
        's-1.0806-.216-1.474-.6083c-.813-.8107-.813-2.1294 0-2.9402l.9019-.8995a2.056 2.056 0 0 1 .858-.5143'
        'l.017-.0053.0058-.0158a2.07 2.07 0 0 1 .4752-.7337l.9018-.8995c.3934-.3924.9171-.6083 1.4745-.6083zm0 '
        '.8965a1.18 1.18 0 0 0-.8388.3462l-.9018.8995a1.181 1.181 0 0 0-.3427.9252l.0053.0572c.0323.2652'
        '.149.5044.3374.6917.13.1296.2733.2114.4471.2686a.9.9 0 0 1 .014.1582.884.884 0 0 1-.2609.6304'
        'l-.0554.0554c-.3013-.1028-.5525-.253-.7794-.4792a2.06 2.06 0 0 1-.5761-1.0968l-.0099-.0578'
        '-.0461.0368a1.1 1.1 0 0 0-.0876.0794l-.9024.8995c-.4623.461-.4623 1.212 0 1.673.2311.2305.535.346'
        '.8394.3461.3043 0 .6077-.1156.8388-.3462l.9019-.8995c.4623-.461.4623-1.2113 0-1.673a1.17 1.17 0 0 0'
        '-.4367-.2749 1 1 0 0 1-.014-.1611c0-.2591.1023-.505.2901-.6923.3019.1028.57.2694.7962.495.3007.2999'
        '.4994.679.5756 1.0968l.0105.0578.0455-.0373a1.1 1.1 0 0 0 .0887-.0794l.902-.8996c.4622-.461'
        '.4628-1.2124 0-1.6735a1.18 1.18 0 0 0-.8395-.3462Zm-9.973 5.1567-.0006.0006c-.0793.3078-.1048.8318'
        '-.506.847-.033.1776.1228.2445.2655.1874.141-.0645.2081.0508.2557.1657.2177.0317.5394-.0725.5516-.3298'
        '-.325-.1867-.4253-.5418-.5662-.8709"/>'
    ),
    "langgraph": (
        '<path transform="translate(28 28) scale(8.3333)" fill="#FFFFFF" fill-rule="evenodd" '
        'd="M6.099 5.88H17.9C21.264 5.88 24 8.625 24 12s-2.736 6.12-6.099 6.12H6.1C2.736 18.12 0 15.375 0 12'
        's2.736-6.12 6.099-6.12Zm5.419 9.487c.148.156.367.148.561.108h.002c.09-.073-.038-.166-.16-.254'
        '-.074-.054-.145-.105-.166-.15.068-.083-.132-.27-.289-.417a1.539 1.539 0 0 1-.15-.151c-.11-.12'
        '-.155-.273-.2-.427a1.575 1.575 0 0 0-.11-.297c-.304-.708-.653-1.41-1.143-2.01-.315-.398-.674-.755'
        '-1.033-1.112-.232-.23-.463-.46-.683-.701-.226-.234-.362-.521-.499-.81-.114-.24-.228-.482-.396-.693'
        '-.507-.75-2.107-.955-2.342.105 0 .033-.01.054-.039.075-.13.095-.245.203-.342.334-.238.332-.274.895'
        '.022 1.193l.001-.02c.01-.15.02-.29.139-.399.228.198.576.268.841.12.32.46.422 1.015.525 1.572'
        '.085.464.17.93.382 1.341l.014.022c.124.208.25.419.41.6.059.09.178.187.297.284.157.128.314.256'
        '.329.366v.146c-.001.29-.002.59.184.83.103.208-.15.418-.352.392a.989.989 0 0 1-.354-.043'
        'c-.165-.04-.329-.08-.462-.003-.038.04-.091.042-.145.043-.064.002-.129.004-.167.07a.29.29 0 0 1'
        '-.045.066c-.042.051-.087.107-.033.149l.015-.011c.082-.063.16-.123.27-.085-.014.082.039.103.092.125'
        'l.027.012a.357.357 0 0 1-.008.057c-.009.046-.017.09.018.13a.605.605 0 0 0 .046-.056c.037-.046'
        '.073-.094.139-.11.144.192.289.112.471.012.206-.114.459-.253.81-.056-.135-.007-.255.01-.345.121'
        '-.023.025-.042.054-.002.087.207-.135.294-.086.375-.04.06.032.115.063.212.024l.07-.037c.155-.084'
        '.314-.17.499-.14-.139.04-.188.127-.242.223-.026.047-.054.097-.094.143-.021.021-.03.046-.007.082'
        '.29-.024.4-.098.548-.197.07-.047.15-.1.261-.157.124-.076.248-.028.368.02.13.05.255.1.371-.013'
        '.037-.035.083-.035.129-.036.016 0 .033 0 .05-.002-.037-.194-.24-.191-.448-.189-.24.003-.483.005'
        '-.475-.295.222-.152.224-.415.226-.665 0-.06 0-.119.005-.176.163.092.336.163.508.234.162.066'
        '.323.133.474.215.157.254.404.59.732.568.008-.026.016-.048.026-.074.019.003.039.008.059.014'
        '.086.021.178.045.223-.057zm6.429-2.886a1.014 1.014 0 0 0 1.729-.715 1.01 1.01 0 0 0-1.013-1.01'
        'c-.126 0-.25.023-.364.068l-.58-.848-.405.278.583.851a1.009 1.009 0 0 0 .05 1.376zm-1.818-2.744'
        'a1.014 1.014 0 0 0 1.42-.615 1.008 1.008 0 0 0-.845-1.293 1.015 1.015 0 0 0-1.095.712 1.008 1.008 '
        '0 0 0 .52 1.196zm0 5.867a1.015 1.015 0 0 0 1.42-.615 1.008 1.008 0 0 0-.845-1.293 1.015 1.015 0 0 0'
        '-1.095.712 1.008 1.008 0 0 0 .52 1.196zm.932-3.586v-.503h-1.55a1.003 1.003 0 0 0-.218-.412l.583-.864'
        '-.424-.28-.583.863a1.014 1.014 0 0 0-.333-.06c-.268 0-.525.106-.714.294a1.002 1.002 0 0 0 1.047 1.655'
        'l.583.864.42-.281-.579-.864c.104-.119.178-.26.217-.412z"/>'
    ),
    "azure": (
        '<defs>'
        '<linearGradient id="g1" x1="-1032.17" x2="-1059.21" y1="145.31" y2="65.43" '
        'gradientTransform="matrix(1 0 0 -1 1075 158)" gradientUnits="userSpaceOnUse">'
        '<stop offset="0" stop-color="#114A8B"/><stop offset="1" stop-color="#0669BC"/></linearGradient>'
        '<linearGradient id="g2" x1="-1023.73" x2="-1029.98" y1="108.08" y2="105.97" '
        'gradientTransform="matrix(1 0 0 -1 1075 158)" gradientUnits="userSpaceOnUse">'
        '<stop offset="0" stop-opacity=".3"/><stop offset=".07" stop-opacity=".2"/>'
        '<stop offset=".32" stop-opacity=".1"/><stop offset=".62" stop-opacity=".05"/>'
        '<stop offset="1" stop-opacity="0"/></linearGradient>'
        '<linearGradient id="g3" x1="-1027.16" x2="-997.48" y1="147.64" y2="68.56" '
        'gradientTransform="matrix(1 0 0 -1 1075 158)" gradientUnits="userSpaceOnUse">'
        '<stop offset="0" stop-color="#3CCBF4"/><stop offset="1" stop-color="#2892DF"/></linearGradient>'
        '</defs>'
        '<g transform="translate(28 28) scale(2.0833)">'
        '<path fill="url(#g1)" d="M33.34 6.54h26.04l-27.03 80.1a4.15 4.15 0 0 1-3.94 2.81H8.15a4.14 4.14 0 0 1-3.93-5.47L29.4 9.38a4.15 4.15 0 0 1 3.94-2.83z"/>'
        '<path fill="#0078D4" d="M71.17 60.26H29.88a1.91 1.91 0 0 0-1.3 3.31l26.53 24.76a4.17 4.17 0 0 0 2.85 1.13h23.38z"/>'
        '<path fill="url(#g2)" d="M33.34 6.54a4.12 4.12 0 0 0-3.95 2.88L4.25 83.92a4.14 4.14 0 0 0 3.91 5.54h20.79a4.44 4.44 0 0 0 3.4-2.9l5.02-14.78 17.91 16.7a4.24 4.24 0 0 0 2.67.97h23.29L71.02 60.26H41.24L59.47 6.55z"/>'
        '<path fill="url(#g3)" d="M66.6 9.36a4.14 4.14 0 0 0-3.93-2.82H33.65a4.15 4.15 0 0 1 3.93 2.82l25.18 74.62a4.15 4.15 0 0 1-3.93 5.48h29.02a4.15 4.15 0 0 0 3.93-5.48z"/>'
        '</g>'
    ),
}

SANS = "-apple-system,BlinkMacSystemFont,'SF Pro Text','Helvetica Neue','Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,'SF Mono',SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
LIGHTS = (("#ff5f57", 0), ("#febc2e", 20), ("#28c840", 40))


def esc(s):
    return html.escape(s, quote=False)


def lights(x, y):
    return "".join(f'<circle cx="{x + dx}" cy="{y}" r="6" fill="{c}"/>' for c, dx in LIGHTS)


# ---------------------------------------------------------------- icons

def fetch(url, path):
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["curl", "-fsSL", url, "-o", str(path)], check=True)
    return path.read_text()


def scope(svg, prefix):
    for i in set(re.findall(r'\bid="([^"]+)"', svg)):
        svg = (svg.replace(f'id="{i}"', f'id="{prefix}-{i}"')
                  .replace(f"url(#{i})", f"url(#{prefix}-{i})")
                  .replace(f'href="#{i}"', f'href="#{prefix}-{i}"'))
    return svg


def tile(body):
    return f'<rect width="256" height="256" rx="60" fill="#242938"/>{body}'


def icon(name, x, y, size):
    if name in CUSTOM:
        body = tile(CUSTOM[name])
    elif name in SIMPLE:
        raw = fetch(f"https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/{name}.svg",
                    CACHE / f"simple-{name}.svg")
        d = re.search(r'<path d="([^"]+)"', raw).group(1)
        body = tile(f'<path transform="translate(56 56) scale(6)" fill="{SIMPLE[name]}" d="{d}"/>')
    else:
        raw = fetch(f"https://skillicons.dev/icons?i={name}&theme=dark", CACHE / f"skill-{name}.svg")
        body = re.search(r"<g[^>]*>\s*<svg[^>]*>(.*)</svg>\s*</g>", raw, re.S).group(1)
    return (f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="0 0 256 256" fill="none">'
            f"{scope(body, name)}</svg>")


# ---------------------------------------------------------------- wallpaper

W, H = 880, 560


def ridge(rng, base, amp, peaks=()):
    ph = [rng.uniform(0, math.tau) for _ in range(4)]
    pts = []
    for x in range(-12, W + 13, 6):
        y = base - amp * (0.55 * math.sin(x / 170 + ph[0]) + 0.28 * math.sin(x / 71 + ph[1])
                          + 0.12 * math.sin(x / 29 + ph[2]) + 0.05 * math.sin(x / 11 + ph[3]))
        for px, height, width in peaks:
            y -= height * math.exp(-(((x - px) / width) ** 2))
        pts.append(f"L{x},{y:.1f}")
    return f"M-12,{H + 12} {' '.join(pts)} L{W + 12},{H + 12}Z"


def conifer(rng, x, base, h):
    tiers = max(5, int(h / 8))
    left, right = [], []
    for i in range(1, tiers + 1):
        t = i / tiers
        y = base - h + h * 0.94 * t
        half = h * 0.2 * t * rng.uniform(0.8, 1.15)
        lift = h / tiers * 0.3
        left += [(x - half, y), (x - half * 0.42, y - lift)]
        right += [(x + half, y), (x + half * 0.42, y - lift)]
    pts = [(x, base - h)] + left[:-1] + [(x - 1.5, base), (x + 1.5, base)] + right[:-1][::-1]
    return "M" + " L".join(f"{px:.1f},{py:.1f}" for px, py in pts) + "Z"


def wallpaper():
    rng = random.Random(8283)
    layers = [
        ("r1", 338, 24, [(236, 52, 58), (300, 20, 30), (640, 30, 110)], "#a3b2bf", "#cfd6da"),
        ("r2", 380, 30, [(520, 26, 90)], "#8195a5", "#bcc7ce"),
        ("r3", 424, 32, [(120, 22, 80)], "#5b6f7f", "#9aa9b3"),
        ("r4", 474, 24, [(760, 30, 120)], "#34444d", "#5e6f77"),
    ]
    defs = [
        '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0" stop-color="#b4c0c9"/><stop offset=".55" stop-color="#d6dbdc"/>'
        '<stop offset="1" stop-color="#ebe6db"/></linearGradient>',
        '<radialGradient id="glow" cx=".3" cy=".34" r=".55">'
        '<stop offset="0" stop-color="#fff" stop-opacity=".55"/>'
        '<stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>',
    ]
    body = [f'<rect width="{W}" height="{H}" fill="url(#sky)"/>',
            f'<rect width="{W}" height="{H}" fill="url(#glow)"/>']
    for gid, base, amp, peaks, top, bottom in layers:
        defs.append(f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="0" y1="{base - 60}" '
                    f'x2="0" y2="{base + 70}"><stop offset="0" stop-color="{top}"/>'
                    f'<stop offset="1" stop-color="{bottom}"/></linearGradient>')
        body.append(f'<path d="{ridge(rng, base, amp, peaks)}" fill="url(#{gid})"/>')

    # Tree line: sparse on the left, tall and dense on the right, as in the photo.
    back, front = [], []
    x = -10
    while x < W + 10:
        back.append(conifer(rng, x, 520 + rng.uniform(-6, 6), rng.uniform(34, 62)))
        x += rng.uniform(9, 20)
    x = -6
    while x < W + 10:
        t = x / W
        tall = 40 + 26 * max(0, 1 - t * 4) + 120 * max(0, (t - 0.55) / 0.45) ** 1.4
        front.append(conifer(rng, x, 548 + rng.uniform(-4, 6), tall * rng.uniform(0.7, 1.15)))
        x += rng.uniform(13, 30)
    body.append(f'<path d="{" ".join(back)}" fill="#2a3a3c"/>')
    body.append(f'<path d="{ridge(rng, 532, 8)}" fill="#172120"/>')
    body.append(f'<g id="front"><path d="{" ".join(front)}" fill="#0f1716"/>'
                f'<rect y="{H - 10}" width="{W}" height="10" fill="#0f1716"/></g>')

    mist = "".join(
        f'<ellipse class="mist m{i}" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#fff" '
        f'opacity="{op}" filter="url(#soft)"/>'
        for i, (cx, cy, rx, ry, op) in enumerate(
            [(210, 398, 250, 16, .5), (640, 440, 300, 18, .42), (380, 492, 340, 14, .3)])
    )
    return defs, "".join(body), mist


# ---------------------------------------------------------------- desktop

def glass(wid, x, y, w, h, tint):
    """Dark vibrancy panel: blurred wallpaper, tint, hairline borders."""
    return (
        f'<clipPath id="{wid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="11"/></clipPath>'
        f'<rect x="{x}" y="{y + 10}" width="{w}" height="{h}" rx="11" fill="#0b1116" opacity=".55" '
        f'filter="url(#shadow)"/>'
        f'<g clip-path="url(#{wid})"><use href="#wp" filter="url(#vibrancy)"/>'
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{tint}"/></g>'
        f'<rect x="{x - .5}" y="{y - .5}" width="{w + 1}" height="{h + 1}" rx="11.5" fill="none" '
        f'stroke="#000" stroke-opacity=".45"/>'
        f'<rect x="{x + .5}" y="{y + .5}" width="{w - 1}" height="{h - 1}" rx="10.5" fill="none" '
        f'stroke="#fff" stroke-opacity=".16"/>'
    )


def menubar():
    items = "".join(f'<tspan dx="17">{m}</tspan>' for m in ["File", "Edit", "View", "Go", "Window", "Help"])
    return (
        f'<rect width="{W}" height="26" fill="#fff" opacity=".3"/>'
        '<path d="M16 18.5l5.2-9 2.9 4.6 1.7-2.4 4.2 6.8z" fill="#1c1f23"/>'
        f'<text x="40" y="17.5" class="ui" font-size="13" fill="#1c1f23">'
        f'<tspan font-weight="700">{esc(NAME)}</tspan>{items}</text>'
        # battery, wi-fi, control centre, clock
        '<g fill="none" stroke="#1c1f23" stroke-width="1.1">'
        '<rect x="733.5" y="7.5" width="22" height="11" rx="3" opacity=".5"/>'
        '<path d="M770.5 12.6a8.6 8.6 0 0111 0M772.7 15a5.2 5.2 0 016.6 0" stroke-linecap="round" stroke-width="1.5"/>'
        '<rect x="796.5" y="7.5" width="12" height="4.6" rx="2.3"/>'
        '<rect x="796.5" y="14" width="12" height="4.6" rx="2.3"/></g>'
        '<g fill="#1c1f23"><rect x="735" y="9" width="15" height="8" rx="1.7"/>'
        '<path d="M757 11.2c.9.2 1.4.9 1.4 1.8s-.5 1.6-1.4 1.8z" opacity=".5"/>'
        '<circle cx="776" cy="17.2" r="1.3"/>'
        '<circle cx="806.2" cy="9.8" r="1.5"/><circle cx="798.8" cy="16.3" r="1.5"/></g>'
        '<text x="864" y="17.5" class="ui" font-size="13" fill="#1c1f23" text-anchor="end">9:41 AM</text>'
    )


def about(x, y, w, h):
    cx = x + w / 2
    my = y + 72
    scale = 0.36
    out = [
        glass("aboutClip", x, y, w, h, "rgba(27,31,36,.72)"),
        lights(x + 18, y + 18),
        f'<clipPath id="medal"><circle cx="{cx}" cy="{my}" r="38"/></clipPath>',
        f'<g clip-path="url(#medal)"><use href="#wp" transform="translate({cx - 236 * scale:.1f} '
        f'{my - 330 * scale:.1f}) scale({scale})"/></g>',
        f'<circle cx="{cx}" cy="{my}" r="38" fill="none" stroke="#fff" stroke-opacity=".3" stroke-width="1.5"/>',
        f'<text x="{cx}" y="{y + 144}" class="ui" font-size="22" font-weight="700" fill="#f4f6f7" '
        f'text-anchor="middle">{esc(NAME)}</text>',
        f'<text x="{cx}" y="{y + 163}" class="ui" font-size="12" fill="#9da7b0" '
        f'text-anchor="middle">{esc(HANDLE)}</text>',
    ]
    for i, (label, value) in enumerate(ROLES):
        ry = y + 198 + i * 22
        out.append(f'<text x="{x + 92}" y="{ry}" class="ui" font-size="12.5" fill="#9da7b0" '
                   f'text-anchor="end">{esc(label)}</text>')
        out.append(f'<text x="{x + 102}" y="{ry}" class="ui" font-size="12.5" fill="#eef1f3">{esc(value)}</text>')
    return "".join(out)


CW, LH, DUR = 7.5, 19, 6.0
PROMPT = "rahul@github ~ %"


def mono(x, y, s, fill, extra=""):
    return (f'<text x="{x}" y="{y}" class="mono" font-size="12.5" fill="{fill}" '
            f'textLength="{len(s) * CW}" lengthAdjust="spacing"{extra}>{esc(s)}</text>')


def appear(t):
    return (f'<animate attributeName="opacity" dur="{DUR}s" fill="freeze" calcMode="discrete" '
            f'values="0;1" keyTimes="0;{t / DUR:.4f}"/>')


def terminal(x, y, w, h):
    session = [
        ("whoami", [[("rahul-ls", "#d9dee2", 0)]]),
        ("ls work/", [[(d, "#a3c2dc", i * 11) for i, d in enumerate(["web/", "mobile/", "desktop/", "ai/"])]]),
        ("cat .motto", [[(MOTTO, "#d9dee2", 0)]]),
    ]
    out = [
        glass("termClip", x, y, w, h, "rgba(18,21,25,.82)"),
        f'<g clip-path="url(#termClip)"><rect x="{x}" y="{y}" width="{w}" height="28" fill="#fff" opacity=".07"/></g>',
        f'<path d="M{x} {y + 28.5}h{w}" stroke="#000" stroke-opacity=".5"/>',
        lights(x + 18, y + 14),
        f'<text x="{x + w / 2}" y="{y + 18.5}" class="ui" font-size="12" font-weight="600" fill="#aab2ba" '
        f'text-anchor="middle">rahul — -zsh — 58×9</text>',
    ]
    return "".join(out) + typed(x + 16, y + 53, session)


def typed(tx, ty, session):
    """Prompt/command/output lines; commands type themselves once, then the cursor blinks."""
    cmd_x = tx + (len(PROMPT) + 1) * CW
    out = []
    cursor = [(0.0, cmd_x, ty)]
    t, line = 0.9, 0
    for n, (cmd, outputs) in enumerate(session):
        ly = ty + line * LH
        shown = "" if n == 0 else appear(prompt_at)
        out.append(f'<g>{shown}{mono(tx, ly, PROMPT, "#8d97a1")}</g>')
        if n:
            cursor.append((prompt_at, cmd_x, ly))
        widths, times = ["0"], ["0"]
        for k in range(1, len(cmd) + 1):
            widths.append(f"{k * CW}")
            times.append(f"{(t + (k - 1) * 0.075) / DUR:.4f}")
            cursor.append((t + (k - 1) * 0.075, cmd_x + k * CW, ly))
        t_end = t + len(cmd) * 0.075
        out.append(
            f'<clipPath id="type{n}"><rect x="{cmd_x}" y="{ly - 14}" width="{len(cmd) * CW}" height="20">'
            f'<animate attributeName="width" dur="{DUR}s" fill="freeze" calcMode="discrete" '
            f'values="{";".join(widths)}" keyTimes="{";".join(times)}"/></rect></clipPath>'
            f'<g clip-path="url(#type{n})">{mono(cmd_x, ly, cmd, "#f2f4f5")}</g>'
        )
        line += 1
        for row in outputs:
            cells = "".join(mono(tx + col * CW, ty + line * LH, s, fill) for s, fill, col in row)
            out.append(f"<g>{appear(t_end + 0.3)}{cells}</g>")
            line += 1
        prompt_at = t_end + 0.5
        t = t_end + 1.1
    ly = ty + line * LH
    out.append(f'<g>{appear(prompt_at)}{mono(tx, ly, PROMPT, "#8d97a1")}</g>')
    cursor.append((prompt_at, cmd_x, ly))
    times = ";".join(f"{c[0] / DUR:.4f}" for c in cursor)
    out.append(
        f'<rect x="{cmd_x}" y="{ly - 12}" width="{CW}" height="15" fill="#d9dee2">'
        f'<animate attributeName="x" dur="{DUR}s" fill="freeze" calcMode="discrete" '
        f'values="{";".join(f"{c[1]}" for c in cursor)}" keyTimes="{times}"/>'
        f'<animate attributeName="y" dur="{DUR}s" fill="freeze" calcMode="discrete" '
        f'values="{";".join(f"{c[2] - 12}" for c in cursor)}" keyTimes="{times}"/>'
        f'<animate attributeName="opacity" begin="{prompt_at}s" dur="1.1s" calcMode="discrete" '
        f'values="1;0" keyTimes="0;0.5" repeatCount="indefinite"/></rect>'
    )
    return "".join(out)


def desktop():
    defs, scene, mist = wallpaper()
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{esc(NAME)} — macOS desktop">
<style>
.ui{{font-family:{SANS}}}.mono{{font-family:{MONO}}}
.mist{{animation:drift 46s ease-in-out infinite alternate}}
.m1{{animation-duration:62s;animation-direction:alternate-reverse}}.m2{{animation-duration:54s}}
@keyframes drift{{from{{transform:translateX(-46px)}}to{{transform:translateX(46px)}}}}
@media (prefers-reduced-motion:reduce){{.mist{{animation:none}}}}
</style>
<defs>
{"".join(defs)}
<filter id="soft" x="-20%" y="-200%" width="140%" height="500%"><feGaussianBlur stdDeviation="16"/></filter>
<filter id="vibrancy" x="0" y="0" width="100%" height="100%"><feGaussianBlur stdDeviation="20"/><feColorMatrix type="saturate" values="1.4"/></filter>
<filter id="shadow" x="-20%" y="-20%" width="140%" height="150%"><feGaussianBlur stdDeviation="16"/></filter>
<clipPath id="screen"><rect width="{W}" height="{H}" rx="12"/></clipPath>
<g id="wp">{scene}</g>
</defs>
<g clip-path="url(#screen)">
<use href="#wp"/>
{mist}
<use href="#front"/>
{menubar()}
{about(44, 60, 290, 266)}
{terminal(388, 128, 452, 198)}
</g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="11.5" fill="none" stroke="#000" stroke-opacity=".35"/>
</svg>
'''


# ---------------------------------------------------------------- plan terminal

def plan():
    wx, wy, tw = 92, 14, 696
    session = [
        ("cat ~/.plan", [[(line, "#f2f4f5" if i == 0 else "#c3cad1", 0)] for i, line in enumerate(PLAN)]),
        ("cat ~/.awards", [[(line, "#f2f4f5" if i == 0 else "#c3cad1", 0)] for i, line in enumerate(AWARDS)]),
    ]
    lines = sum(1 + len(rows) for _, rows in session) + 1
    th = 53 + (lines - 1) * LH + 20
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 {wy + th + 42}" width="880" height="{wy + th + 42}" role="img" aria-label="Terminal: what {esc(NAME)} builds">
<style>.ui{{font-family:{SANS}}}.mono{{font-family:{MONO}}}</style>
<defs>
<filter id="shadow" x="-10%" y="-10%" width="120%" height="140%"><feGaussianBlur stdDeviation="14"/></filter>
<clipPath id="win"><rect x="{wx}" y="{wy}" width="{tw}" height="{th}" rx="11"/></clipPath>
</defs>
<rect x="{wx}" y="{wy + 12}" width="{tw}" height="{th}" rx="11" fill="#000" opacity=".4" filter="url(#shadow)"/>
<g clip-path="url(#win)">
<rect x="{wx}" y="{wy}" width="{tw}" height="{th}" fill="#16191d"/>
<rect x="{wx}" y="{wy}" width="{tw}" height="28" fill="#2a2d32"/>
<path d="M{wx} {wy + 28.5}h{tw}" stroke="#000" stroke-opacity=".5"/>
</g>
{lights(wx + 18, wy + 14)}
<text x="{wx + tw / 2}" y="{wy + 18.5}" class="ui" font-size="12" font-weight="600" fill="#aab2ba" text-anchor="middle">rahul — -zsh — 88×{lines}</text>
{typed(wx + 16, wy + 53, session)}
<rect x="{wx + .5}" y="{wy + .5}" width="{tw - 1}" height="{th - 1}" rx="10.5" fill="none" stroke="#fff" stroke-opacity=".15"/>
</svg>
'''


# ---------------------------------------------------------------- finder

def finder():
    fw, row_h, bar, head, status = 832, 54, 50, 24, 26
    wx, wy = 24, 14
    fh = bar + head + row_h * len(STACK) + status
    total = sum(len(items) for _, items in STACK)
    y0 = wy + bar + head
    right = wx + fw
    rows = []
    for i, (folder, items) in enumerate(STACK):
        y = y0 + i * row_h
        mid = y + row_h / 2
        if i % 2:
            rows.append(f'<rect x="{wx}" y="{y}" width="{fw}" height="{row_h}" fill="#fff" opacity=".035"/>')
        rows.append(
            f'<path d="M{wx + 16} {mid - 4}l4 4-4 4" fill="none" stroke="#8b9198" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'
            f'<g transform="translate({wx + 32} {mid - 8.5})">'
            '<path d="M0 2.4C0 1.1 1.1 0 2.4 0h4.2c.6 0 1.2.2 1.6.7l1 1h8.4C18.9 1.7 20 2.8 20 4.1v10.5'
            'c0 1.3-1.1 2.4-2.4 2.4H2.4C1.1 17 0 15.9 0 14.6z" fill="#2f8fe8"/>'
            '<path d="M0 5.8c0-1 .8-1.8 1.8-1.8h16.4c1 0 1.8.8 1.8 1.8v8.8c0 1.3-1.1 2.4-2.4 2.4H2.4'
            'C1.1 17 0 15.9 0 14.6z" fill="#5cb4ff"/></g>'
            f'<text x="{wx + 62}" y="{mid + 4.5}" class="ui" font-size="13" fill="#e8eaec">{esc(folder)}</text>'
            f'<text x="{right - 20}" y="{mid + 4}" class="ui" font-size="12" fill="#8b9198" '
            f'text-anchor="end">{len(items)} items</text>'
        )
        rows += [icon(name, wx + 196 + k * 46, y + 9, 36) for k, name in enumerate(items)]
    hy = wy + bar
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 880 {wy + fh + 42}" width="880" height="{wy + fh + 42}" role="img" aria-label="Finder window listing the tech stack">
<style>.ui{{font-family:{SANS}}}</style>
<defs>
<filter id="shadow" x="-10%" y="-10%" width="120%" height="130%"><feGaussianBlur stdDeviation="14"/></filter>
<clipPath id="win"><rect x="{wx}" y="{wy}" width="{fw}" height="{fh}" rx="11"/></clipPath>
</defs>
<rect x="{wx}" y="{wy + 12}" width="{fw}" height="{fh}" rx="11" fill="#000" opacity=".4" filter="url(#shadow)"/>
<g clip-path="url(#win)">
<rect x="{wx}" y="{wy}" width="{fw}" height="{fh}" fill="#1d1f23"/>
<rect x="{wx}" y="{wy}" width="{fw}" height="{bar}" fill="#2a2d32"/>
<rect x="{wx}" y="{wy + fh - status}" width="{fw}" height="{status}" fill="#25282c"/>
<path d="M{wx} {hy + .5}h{fw}M{wx} {hy + head + .5}h{fw}M{wx} {wy + fh - status + .5}h{fw}" stroke="#000" stroke-opacity=".45"/>
<path d="M{wx + 184} {hy + 5}v14M{right - 96} {hy + 5}v14" stroke="#fff" stroke-opacity=".1"/>
{"".join(rows)}
</g>
{lights(wx + 20, wy + 25)}
<g fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
<path d="M{wx + 96} {wy + 19}l-6 6 6 6" stroke="#b9bfc5"/><path d="M{wx + 118} {wy + 19}l6 6-6 6" stroke="#5d646b"/></g>
<text x="{wx + 146}" y="{wy + 30}" class="ui" font-size="14" font-weight="700" fill="#eef0f2">stack</text>
<g transform="translate({right - 286} {wy + 13})">
<rect width="90" height="24" rx="6" fill="#fff" opacity=".06"/><rect x="30" width="30" height="24" rx="6" fill="#fff" opacity=".14"/>
<g fill="#b9bfc5"><rect x="9" y="6.5" width="5" height="5" rx="1.2"/><rect x="16" y="6.5" width="5" height="5" rx="1.2"/><rect x="9" y="13.5" width="5" height="5" rx="1.2"/><rect x="16" y="13.5" width="5" height="5" rx="1.2"/>
<rect x="38" y="7" width="14" height="1.8" rx=".9"/><rect x="38" y="11.1" width="14" height="1.8" rx=".9"/><rect x="38" y="15.2" width="14" height="1.8" rx=".9"/>
<rect x="68" y="6.5" width="3.6" height="11" rx="1"/><rect x="73.2" y="6.5" width="3.6" height="11" rx="1"/><rect x="78.4" y="6.5" width="3.6" height="11" rx="1"/></g></g>
<g transform="translate({right - 180} {wy + 13})">
<rect width="164" height="24" rx="6" fill="#fff" opacity=".07"/>
<circle cx="13" cy="11" r="4.2" fill="none" stroke="#8b9198" stroke-width="1.5"/><path d="M16.2 14.2l3.4 3.4" stroke="#8b9198" stroke-width="1.5" stroke-linecap="round"/>
<text x="27" y="16.2" class="ui" font-size="12.5" fill="#8b9198">Search</text></g>
<g class="ui" font-size="11.5" font-weight="600" fill="#9aa0a6">
<text x="{wx + 32}" y="{hy + 16}">Name</text><text x="{wx + 196}" y="{hy + 16}">Contents</text>
<text x="{right - 20}" y="{hy + 16}" text-anchor="end">Size</text></g>
<text x="{wx + fw / 2}" y="{wy + fh - 9}" class="ui" font-size="11.5" fill="#9aa0a6" text-anchor="middle">{len(STACK)} folders, {total} items</text>
<rect x="{wx + .5}" y="{wy + .5}" width="{fw - 1}" height="{fh - 1}" rx="10.5" fill="none" stroke="#fff" stroke-opacity=".15"/>
</svg>
'''


# ---------------------------------------------------------------- dock

DOCK_APPS = {
    "portfolio": (
        '<linearGradient id="t" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fdfdfd"/>'
        '<stop offset="1" stop-color="#d5dade"/></linearGradient>'
        '<linearGradient id="c" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3ccbff"/>'
        '<stop offset="1" stop-color="#1566e0"/></linearGradient>'
        '<rect width="48" height="48" rx="11" fill="url(#t)"/><circle cx="24" cy="24" r="17.5" fill="url(#c)"/>'
        '<g stroke="#fff" stroke-opacity=".75" stroke-width="1.2" stroke-linecap="round">'
        '<path d="M24 8.6v2.6M24 36.8v2.6M8.6 24h2.6M36.8 24h2.6"/></g>'
        '<path d="M34.4 13.6L26.2 26.2 21.8 21.8z" fill="#ff4b3e"/>'
        '<path d="M13.6 34.4L26.2 26.2 21.8 21.8z" fill="#fff"/>'
    ),
    "linkedin": (
        '<rect width="48" height="48" rx="11" fill="#0a66c2"/>'
        '<circle cx="15.2" cy="14.6" r="3.3" fill="#fff"/><rect x="12.4" y="20.4" width="5.6" height="15.6" fill="#fff"/>'
        '<path d="M21.6 20.4h5.3v2.3c.9-1.6 2.9-2.8 5.5-2.8 4.3 0 6.4 2.7 6.4 7.4V36h-5.6v-7.6'
        'c0-2.3-.9-3.6-2.8-3.6-2 0-3.2 1.4-3.2 3.9V36h-5.6z" fill="#fff"/>'
    ),
    "mail": (
        '<linearGradient id="m" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5fd0ff"/>'
        '<stop offset="1" stop-color="#1a72ee"/></linearGradient>'
        '<rect width="48" height="48" rx="11" fill="url(#m)"/>'
        '<rect x="9" y="14" width="30" height="20" rx="3.4" fill="#fff"/>'
        '<path d="M10.6 16.4L24 26.6l13.4-10.2" fill="none" stroke="#2a86f0" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "instagram": (
        '<radialGradient id="i" cx=".28" cy="1.05" r="1.25"><stop offset="0" stop-color="#feda75"/>'
        '<stop offset=".25" stop-color="#fa7e1e"/><stop offset=".5" stop-color="#d62976"/>'
        '<stop offset=".75" stop-color="#962fbf"/><stop offset="1" stop-color="#4f5bd5"/></radialGradient>'
        '<rect width="48" height="48" rx="11" fill="url(#i)"/>'
        '<g fill="none" stroke="#fff" stroke-width="3"><rect x="11.5" y="11.5" width="25" height="25" rx="7.5"/>'
        '<circle cx="24" cy="24" r="6"/></g><circle cx="31.4" cy="16.6" r="1.8" fill="#fff"/>'
    ),
}
DOCK_H, DOCK_TILE, DOCK_CAP = 78, 68, 14
DOCK_SHELF = 'y="6.5" height="65" rx="19" fill="#7c8791" fill-opacity=".2" stroke="#8a96a0" stroke-opacity=".45"'


def dock_slice(width, shelf_x, shelf_w, body=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {DOCK_H}" width="{width}" '
            f'height="{DOCK_H}"><rect x="{shelf_x}" width="{shelf_w}" {DOCK_SHELF}/>{body}</svg>\n')


def dock():
    files = {
        "dock-left.svg": dock_slice(DOCK_CAP, 0.5, 80),
        "dock-right.svg": dock_slice(DOCK_CAP, DOCK_CAP - 80.5, 80),
    }
    for name, art in DOCK_APPS.items():
        body = (f'<g transform="translate(10 12)">{art}'
                '<rect x=".5" y=".5" width="47" height="47" rx="10.5" fill="none" stroke="#fff" stroke-opacity=".18"/></g>'
                '<circle cx="34" cy="66" r="1.7" fill="#8a96a0"/>')
        files[f"dock-{name}.svg"] = dock_slice(DOCK_TILE, -40, DOCK_TILE + 80, body)
    return files


def main():
    ASSETS.mkdir(exist_ok=True)
    files = {"desktop.svg": desktop(), "plan.svg": plan(), "stack.svg": finder(), **dock()}
    for name, content in files.items():
        (ASSETS / name).write_text(content)
        print(f"{name:20} {len(content) / 1024:6.1f} KB")


if __name__ == "__main__":
    main()
