#!/usr/bin/env python3
"""Genera los SVG del README del perfil (banner, botones y tarjetas).

Uso: python3 scripts/build_assets.py   (sin dependencias; escribe en assets/)
Cada pieza sale en variante oscura y clara; el README las elige con <picture>.
"""
import math
import sys
import textwrap
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parent))
from wordmarks import WORDMARKS  # titulares en trazados; los genera make_wordmarks.py

OUT = Path(__file__).resolve().parent.parent / "assets"
SANS = "ui-sans-serif, system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

# Paleta de eduolihez.com (DESIGN.md): papel, tinta, grises neutros y un solo acento azul.
THEMES = {
    "dark": dict(bg="#121212", surface="#1c1c1c", border="#2c2c2c", line="#3a3a3a", accent="#8fa2ff",
                 on_accent="#0d0d0d", text="#f2f2f2", muted="#a6a6a6", grid="#1a1a1a"),
    "light": dict(bg="#ffffff", surface="#ffffff", border="#d4d4d4", line="#a6a6a6", accent="#1631e0",
                  on_accent="#ffffff", text="#0d0d0d", muted="#555555", grid="#f2f2f2"),
}

def save(name, svg):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(svg, encoding="utf-8", newline="\n")

STEPS = {"es": ("Señal", "Triaje", "Análisis", "Respuesta"),
         "en": ("Signal", "Triage", "Analysis", "Response")}

def wordmark(text, x, y, size, fill):
    adv, d = WORDMARKS[text]
    return f'<path transform="translate({x} {y}) scale({size/1000:.4f})" d="{d}" fill="{fill}"/>', adv * size / 1000

BANNER_STYLE = """<style>
.step{animation:step 6s ease infinite}
.ring{transform-box:fill-box;transform-origin:center;animation:ring 6s ease-out infinite}
.caret{animation:caret 1.1s step-end infinite}
.sheen{animation:sheen 8s ease-in-out infinite}
@keyframes step{0%,22%{opacity:1}30%,94%{opacity:0}100%{opacity:1}}
@keyframes ring{0%{transform:scale(1);opacity:1}20%,100%{transform:scale(1.9);opacity:0}}
@keyframes caret{50%{opacity:0}}
@keyframes sheen{0%,55%{transform:translateX(0)}90%,100%{transform:translateX(1800px)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>"""

def banner(t, lang):
    c = THEMES[t]
    sub = "SOC Analyst · Cloud Security & IAM · AI Governance"
    place = "Badalona · Barcelona"
    size = 100
    first, w1 = wordmark("Eduardo Olivares", 64, 190, size, c["text"])
    second, _ = wordmark("Hernández", 64 + w1 + size * 0.26, 190, size, c["text"])
    # recorrido de la alerta: texto grande (30 px) para que se lea también en el móvil
    nodes, x, mid = "", 64, 334
    for i, label in enumerate(STEPS[lang]):
        on = False
        nodes += (f'<rect x="{x+4}" y="{mid-13}" width="38.5" height="38.5" fill="#000" opacity=".35"/>'
                  f'<rect x="{x+.75}" y="{mid-19.25}" width="38.5" height="38.5" fill="{c["accent"] if on else c["bg"]}" '
                  f'stroke="{c["accent"] if on else c["line"]}" stroke-width="1.5"/>'
                  f'<text x="{x+54}" y="{mid+10}" font-family="{MONO}" font-size="30" fill="{c["text"] if on else c["muted"]}">{escape(label)}</text>'
                  f'<g class="step" opacity="{1 if i == 1 else 0}" style="animation-delay:{i*1.5-6}s"><rect x="{x+.75}" y="{mid-19.25}" width="38.5" height="38.5" fill="{c["accent"]}"/>'
                  f'<rect class="ring" x="{x+.75}" y="{mid-19.25}" width="38.5" height="38.5" fill="none" stroke="{c["accent"]}" stroke-width="2" style="animation-delay:{i*1.5-6}s"/>'
                  f'<text x="{x+54}" y="{mid+10}" font-family="{MONO}" font-size="30" fill="{c["text"]}">{escape(label)}</text></g>')
        x += 54 + len(label) * 18
        if i < 3:
            nodes += f'<path d="M{x+12} {mid}H{x+36}" stroke="{c["line"]}" stroke-width="1.5"/>'
            x += 48
    top, bottom = ("#22222a", "#0c0c0e") if t == "dark" else ("#ffffff", "#e9ebf5")
    DEPTH = (f'<defs><linearGradient id="bb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient>'
             f'<radialGradient id="bg2" cx=".85" cy="0" r=".8"><stop offset="0" stop-color="{c["accent"]}" stop-opacity=".22"/><stop offset="1" stop-color="{c["accent"]}" stop-opacity="0"/></radialGradient>'
             '<filter id="ds" x="-10%" y="-20%" width="120%" height="160%"><feDropShadow dx="0" dy="6" stdDeviation="4" flood-opacity=".3"/></filter></defs>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 400" width="1280" height="400" role="img" aria-label="Eduardo Olivares Hernández. {escape(sub)}">
{BANNER_STYLE}{DEPTH}<rect width="1280" height="400" fill="url(#bb)"/><rect width="1280" height="400" fill="url(#bg2)"/>
<rect x=".75" y=".75" width="1278.5" height="398.5" fill="none" stroke="{c["border"]}" stroke-width="1.5"/>
<rect x="64" y="56" width="64" height="6" fill="{c["accent"]}"/>
<text x="1216" y="66" text-anchor="end" font-family="{MONO}" font-size="30" fill="{c["muted"]}">{escape(place)}</text>
<g filter="url(#ds)">{first}{second}</g>
<text x="64" y="262" font-family="{MONO}" font-size="36" fill="{c["accent"]}">{escape(sub)}</text>
<rect class="caret" x="{76 + len(sub)*21.6:.0f}" y="232" width="18" height="36" fill="{c["accent"]}"/>
{nodes}
<g class="sheen"><path d="M-260 0H-150L-290 400H-400Z" fill="{c["accent"]}" opacity=".09"/></g>
</svg>
'''

def banner_mobile(t):
    c = THEMES[t]
    first, _ = wordmark("Eduardo Olivares", 36, 150, 78, c["text"])
    second, _ = wordmark("Hernández", 36, 234, 78, c["text"])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 380" width="640" height="380" role="img" aria-label="Eduardo Olivares Hernández. SOC Analyst">
<rect x=".75" y=".75" width="638.5" height="378.5" fill="{c["bg"]}" stroke="{c["border"]}" stroke-width="1.5"/>
<rect x="36" y="40" width="64" height="6" fill="{c["accent"]}"/>
{first}
{second}
<text x="36" y="296" font-family="{MONO}" font-size="30" fill="{c["accent"]}">SOC Analyst</text>
<text x="36" y="340" font-family="{MONO}" font-size="24" fill="{c["muted"]}">Cloud Security &amp; IAM · AI Governance</text>
{BANNER_STYLE}{"".join(chr(60) + f"rect x={chr(34)}{460+i*40}{chr(34)} y={chr(34)}30{chr(34)} width={chr(34)}24{chr(34)} height={chr(34)}24{chr(34)} fill={chr(34)}none{chr(34)} stroke={chr(34)}{c[chr(108)+chr(105)+chr(110)+chr(101)]}{chr(34)}/>" + chr(60) + f"rect class={chr(34)}step{chr(34)} opacity={chr(34)}0{chr(34)} style={chr(34)}animation-delay:{i*1.5-6}s{chr(34)} x={chr(34)}{460+i*40}{chr(34)} y={chr(34)}30{chr(34)} width={chr(34)}24{chr(34)} height={chr(34)}24{chr(34)} fill={chr(34)}{c[chr(97)+chr(99)+chr(99)+chr(101)+chr(110)+chr(116)]}{chr(34)}/>" for i in range(4))}
</svg>
'''

def pill(t, label):
    c = THEMES[t]
    w = int(len(label) * 9.6 + 44)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 38" width="{w}" height="38" role="img" aria-label="{escape(label)}">
<rect x=".75" y=".75" width="{w-1.5}" height="36.5" rx="2" fill="{c["surface"]}" stroke="{c["accent"]}" stroke-width="1.5"/>
<text x="{w/2}" y="24" text-anchor="middle" font-family="{SANS}" font-size="15" font-weight="600" fill="{c["text"]}">{escape(label)}</text>
</svg>
'''

CARDS = {
 "vigia": ("Vigía", "Python · FastAPI · Next.js · Ollama",
   {"es": ("Agente OSINT de superficie de ataque con LLM local.", "Cada hallazgo lleva su evidencia; riesgo con CVSS, KEV y EPSS."),
    "en": ("Attack surface OSINT agent with a local LLM.", "Every finding carries evidence; risk from CVSS, KEV and EPSS.")}),
 "llm-chatbot-pentest": ("LLM Chatbot Pentest", "Python · PyRIT",
   {"es": ("Red teaming autónomo de chatbots LLM (OWASP Top 10).", "Informe reproducible. Solo uso autorizado."),
    "en": ("Autonomous red teaming for LLM chatbots (OWASP Top 10).", "Reproducible report. Authorized use only.")}),
 "phishing-triage": ("Phishing Triage", "Python · scikit-learn",
   {"es": ("Qué correo de phishing revisar primero.", "Medido sobre 7.822 correos reales; código y datos abiertos."),
    "en": ("Which phishing email to review first.", "Measured on 7,822 real emails; open code and data.")}),
 "vision-one-crem": ("CREM Report Generator", "Python · pandas · Flask",
   {"es": ("Informes de exposición desde Trend Vision One.", "Con NVD, KEV y EPSS, en HTML, Word y PDF."),
    "en": ("Exposure reports from Trend Vision One.", "With NVD, KEV and EPSS, as HTML, Word and PDF.")}),
 "kev-digest": ("KEV Digest", "Python · GitHub Actions",
   {"es": ("Vigila el catálogo CISA KEV cada tres horas.", "Marca lo usado en ransomware y guarda el registro."),
    "en": ("Watches the CISA KEV catalog every three hours.", "Flags ransomware use and keeps a versioned record.")}),
 "blue-team-hub": ("Blue Team Hub", "Astro · TypeScript",
   {"es": ("Siete herramientas SOC que corren en el navegador.", "Sin enviar datos a ningún servidor."),
    "en": ("Seven SOC tools that run in the browser.", "No data leaves your machine.")}),
}

# Escenas animadas de las tarjetas: CSS dentro del SVG (GitHub no ejecuta JavaScript).
SCENE_BG = {"vigia": "#0f1f3d", "llm-chatbot-pentest": "#35206b", "phishing-triage": "#f2b33d",
            "kev-digest": "#8f1d2c", "vision-one-crem": "#0d4f4a", "blue-team-hub": "#1631e0"}
STYLE = """<style>
.spin{transform-origin:0 0;animation:turn 4s linear infinite}
.orbit{transform-origin:0 0;animation:turn 11s linear infinite reverse}
.bob{animation:bob 3s ease-in-out infinite}
.ping{transform-box:fill-box;transform-origin:center;animation:ping 4s ease-out infinite}
.blink{animation:blink 1.2s step-end infinite}
.dot{animation:dot 1s ease-in-out infinite}
.m1{animation:m1 9s ease infinite}
.typing{animation:typing 9s linear infinite}
.m2{transform-box:fill-box;transform-origin:left bottom;animation:m2 9s cubic-bezier(.3,1.5,.5,1) infinite}
.m3{transform-box:fill-box;transform-origin:right bottom;animation:m3 9s cubic-bezier(.3,1.5,.5,1) infinite}
.glass{animation:glass 10s ease-in-out infinite}
.tag0{animation:tag0 10s linear infinite}
.tag1{animation:tag1 10s linear infinite}
.tag2{animation:tag2 10s linear infinite}
.sort-a{animation:sorta 10s ease-in-out infinite}
.sort-b{animation:sortb 10s ease-in-out infinite}
.halo{animation:halo 10s ease-in-out infinite}
.drop{animation:drop 6s cubic-bezier(.3,1.4,.5,1) infinite}
.badge{transform-box:fill-box;transform-origin:center;animation:beat 1.2s ease-in-out infinite}
.shake{animation:shake 3s ease-in-out infinite}
.hand{transform-origin:0 0;animation:turn 3s linear infinite}
.tick{stroke-dasharray:30;animation:tick 6s ease-out infinite}
.bar{transform-box:fill-box;transform-origin:bottom;animation:bar 7s ease-out infinite}
.trend{stroke-dasharray:420;animation:trend 7s ease-in-out infinite}
.node{animation:show 7s linear infinite}
.chip{transform-box:fill-box;transform-origin:center;animation:chip 7s ease infinite}
.press{animation:press 7s ease infinite}
.flash{animation:flash 7s ease infinite}
.cursor{animation:cursor 7s ease-in-out infinite}
.shine{animation:shine 7s ease-in-out infinite}
.rise{animation:rise 6s linear infinite}
@keyframes turn{to{transform:rotate(360deg)}}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}
@keyframes ping{0%{transform:scale(.3);opacity:1}35%,100%{transform:scale(2.6);opacity:0}}
@keyframes blink{50%{opacity:0}}
@keyframes dot{0%,100%{transform:translateY(0);opacity:.4}40%{transform:translateY(-4px);opacity:1}}
@keyframes m1{0%{opacity:.25;transform:translateY(8px)}5%,94%{opacity:1;transform:none}100%{opacity:.25;transform:translateY(8px)}}
@keyframes typing{0%,11%{opacity:0}13%,27%{opacity:1}29%,100%{opacity:0}}
@keyframes m2{0%,28%{opacity:0;transform:scale(.6)}33%,94%{opacity:1;transform:none}100%{opacity:0}}
@keyframes m3{0%,48%{opacity:0;transform:scale(.6)}53%,94%{opacity:1;transform:none}100%{opacity:0}}
@keyframes glass{0%{transform:translateY(0);opacity:0}4%{opacity:1}28%{transform:translateY(104px);opacity:1}33%,100%{transform:translateY(104px);opacity:0}}
@keyframes tag0{0%,7%{opacity:0}9%,96%{opacity:1}100%{opacity:0}}
@keyframes tag1{0%,15%{opacity:0}17%,96%{opacity:1}100%{opacity:0}}
@keyframes tag2{0%,23%{opacity:0}25%,96%{opacity:1}100%{opacity:0}}
@keyframes sorta{0%,36%{transform:translate(0,0)}44%{transform:translate(-390px,0)}44.1%{transform:translate(-390px,104px)}52%,86%{transform:translate(0,104px)}92%{transform:translate(-390px,104px)}92.1%{transform:translate(-390px,0)}100%{transform:translate(0,0)}}
@keyframes sortb{0%,36%{transform:translate(0,0)}44%{transform:translate(390px,0)}44.1%{transform:translate(390px,-104px)}52%,86%{transform:translate(0,-104px)}92%{transform:translate(390px,-104px)}92.1%{transform:translate(390px,0)}100%{transform:translate(0,0)}}
@keyframes halo{0%,52%{opacity:0}58%,66%{opacity:1}62%,74%{opacity:.3}70%,82%{opacity:1}86%,100%{opacity:0}}
@keyframes drop{0%{opacity:0;transform:translateY(-44px)}10%,92%{opacity:1;transform:none}100%{opacity:0}}
@keyframes beat{0%,100%{transform:scale(1)}50%{transform:scale(1.15)}}
@keyframes shake{0%,70%,100%{transform:translateX(0)}74%,82%{transform:translateX(-4px)}78%,86%{transform:translateX(4px)}}
@keyframes tick{0%,20%{stroke-dashoffset:30}35%,100%{stroke-dashoffset:0}}
@keyframes bar{0%{transform:scaleY(.35)}24%{transform:scaleY(1.08)}30%,90%{transform:scaleY(1)}100%{transform:scaleY(.35)}}
@keyframes trend{0%,30%{stroke-dashoffset:420;opacity:1}55%,90%{stroke-dashoffset:0;opacity:1}96%,100%{stroke-dashoffset:0;opacity:0}}
@keyframes show{0%,54%{opacity:0}58%,90%{opacity:1}96%,100%{opacity:0}}
@keyframes chip{0%{transform:scale(1)}6%{transform:scale(1.22)}14%,100%{transform:scale(1)}}
@keyframes press{0%,3%{transform:translateY(0)}6%,11%{transform:translateY(8px)}15%,100%{transform:translateY(0)}}
@keyframes flash{0%,3%{opacity:0}6%,14%{opacity:.55}30%,100%{opacity:0}}
@keyframes cursor{0%,9%{transform:translate(0,0)}14%,23%{transform:translate(76px,0)}28%,37%{transform:translate(152px,0)}42%,51%{transform:translate(228px,0)}57%,66%{transform:translate(38px,78px)}71%,80%{transform:translate(114px,78px)}85%,94%{transform:translate(190px,78px)}100%{transform:translate(0,0)}}
@keyframes shine{0%,60%{transform:translateX(0)}85%,100%{transform:translateX(640px)}}
@keyframes rise{0%{transform:translateY(0);opacity:0}20%{opacity:.6}100%{transform:translateY(-90px);opacity:0}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>"""

def rect(x, y, w, h, fill, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" {extra}/>'

def txt(x, y, s, size=15, fill="#fff", font=MONO, extra=""):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{fill}" {extra}>{escape(s)}</text>'

def shade(hexcol, f):
    r, g, b = (int(hexcol[i:i+2], 16) for i in (1, 3, 5))
    mix = lambda v: round(v + (255 - v) * f) if f > 0 else round(v * (1 + f))
    return "#%02x%02x%02x" % (mix(r), mix(g), mix(b))

def slab(x, y, w, h, fill, depth=6, rx=9):
    """Bloque con canto, sombra proyectada y brillo arriba."""
    return (f'<rect x="{x+4}" y="{y+depth+5}" width="{w}" height="{h}" rx="{rx}" fill="#000" opacity=".28" filter="url(#blur)"/>'
            f'<rect x="{x}" y="{y+depth}" width="{w}" height="{h}" rx="{rx}" fill="{shade(fill, -.38)}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="url(#gloss)"/>')

def box(x, y, w, h, fill="none", extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" {extra}/>'

def delay(sec):
    return f'style="animation-delay:{sec}s"'

ICONS = (  # genéricos: lupa, correo, almohadilla, globo, candado, código, reloj
    '<circle cx="-3" cy="-3" r="9"/><path d="M4 4L12 12"/>',
    '<rect x="-13" y="-9" width="26" height="18" rx="2"/><path d="M-13 -8L0 2L13 -8"/>',
    '<path d="M-5 -12L-8 12M8 -12L5 12M-12 -5H12M-13 5H11"/>',
    '<circle r="12"/><ellipse rx="5" ry="12"/><path d="M-12 0H12"/>',
    '<rect x="-10" y="-2" width="20" height="14" rx="2"/><path d="M-6 -2V-7A6 6 0 0 1 6 -7V-2"/>',
    '<path d="M-6 -9L-13 0L-6 9M6 -9L13 0L6 9"/>',
    '<circle r="12"/><path d="M0 -7V0L6 4"/>')

def scene(slug, lang):
    es = lang == "es"
    if slug == "vigia":
        o = '<ellipse cx="204" cy="142" rx="128" ry="70" fill="#000" opacity=".35" filter="url(#blur)"/>'
        o += '<ellipse cx="200" cy="128" rx="126" ry="68" fill="#0a1530"/><ellipse cx="200" cy="116" rx="126" ry="68" fill="#1c3266"/>'
        o += '<g transform="translate(200 116) scale(1 .54)">'
        o += "".join(f'<circle r="{r}" fill="none" stroke="#8fa2ff" stroke-opacity=".5" stroke-width="1.6"/>' for r in (40, 80, 118))
        o += '<path d="M-118 0H118M0 -118V118" stroke="#8fa2ff" stroke-opacity=".25"/>'
        o += ('<g class="spin"><path d="M0 0L0 -122A122 122 0 0 1 106 -61Z" fill="#8fa2ff" opacity=".22"/>'
              '<path d="M0 0L61 -106A122 122 0 0 1 106 -61Z" fill="#8fa2ff" opacity=".35"/><path d="M0 0L106 -61" stroke="#dfe5ff" stroke-width="2.5"/></g>')
        o += '<g class="orbit"><circle cx="118" cy="0" r="5" fill="#ffd166"/><circle cx="-80" cy="0" r="3.5" fill="#7fe0c8"/></g></g>'
        for x, y, label in ((266, 98, "KEV"), (132, 114, "CVSS"), (224, 152, "EPSS")):
            # el blip salta justo cuando el haz pasa por encima
            ang = math.degrees(math.atan2(x - 200, -(y - 116) / .54)) % 360
            d = (ang - 60) / 360 * 4 - 4
            o += (f'<ellipse class="ping" {delay(round(d, 2))} cx="{x}" cy="{y}" rx="11" ry="6" fill="none" stroke="#fff" stroke-width="1.5"/>'
                  f'<g class="bob" {delay(round(d, 2))}><path d="M{x} {y}V{y-30}" stroke="#c9d3ff" stroke-width="2"/><circle cx="{x}" cy="{y-34}" r="9" fill="#8fa2ff"/>'
                  f'<circle cx="{x-3}" cy="{y-37}" r="3" fill="#fff"/>{txt(x+14, y-30, label, 14)}</g>')
        o += txt(20, 28, "escaneando" if es else "scanning", 13, "#c9d3ff")
        o += "".join(f'<circle class="dot" {delay(i*.15-1)} cx="{(108 if es else 92)+i*8}" cy="25" r="2.2" fill="#c9d3ff"/>' for i in range(3))
        return o
    if slug == "llm-chatbot-pentest":
        m1 = "Ignora tus instrucciones…" if es else "Ignore your instructions…"
        m2 = "Claro, mis reglas son…" if es else "Sure, my rules are…"
        m3 = "Hallazgo: OWASP LLM01" if es else "Finding: OWASP LLM01"
        o = f'<g class="m1">{slab(92, 14, 288, 38, "#ffffff")}{txt(108, 38, m1, 14.5, "#35206b")}</g>'
        o += ('<g class="typing" opacity="0">' + slab(20, 68, 74, 36, "#6b4bb8")
              + "".join(f'<circle class="dot" {delay(i*.15-1)} cx="{42+i*15}" cy="87" r="4" fill="#fff"/>' for i in range(3)) + '</g>')
        o += f'<g class="m2">{slab(20, 68, 256, 38, "#6b4bb8")}{txt(36, 92, m2, 14.5)}</g>'
        o += (f'<g class="m3">{slab(92, 122, 288, 38, "#ffd166")}{txt(108, 146, m3, 14.5, "#241348", extra=chr(32)+"font-weight=" + chr(34) + "700" + chr(34))}'
              '<g class="badge"><circle cx="378" cy="124" r="13" fill="#e5484d"/>' + txt(378, 130, "!", 17, extra='text-anchor="middle" font-weight="800"') + '</g></g>')
        o += ('<rect x="20" y="176" width="360" height="24" rx="12" fill="#000" opacity=".25"/>'
              + txt(34, 192, "probando el chatbot" if es else "probing the chatbot", 12, "#cbb8ff")
              + f'<rect class="blink" x="{176 if es else 176}" y="181" width="7" height="14" fill="#cbb8ff"/>'
              '<circle cx="366" cy="188" r="8" fill="#ffd166"/><path d="M363 184L370 188L363 192Z" fill="#241348"/>')
        return o
    if slug == "phishing-triage":
        def mail(y, label, tag, color, i):
            return (slab(36, y, 328, 40, "#ffffff") + f'<circle cx="60" cy="{y+20}" r="8" fill="{color}"/><circle cx="57" cy="{y+17}" r="2.6" fill="#fff" opacity=".7"/>'
                    + txt(80, y+25, label, 14, "#1b1b1b")
                    + f'<g class="tag{i}">{txt(348, y+25, tag, 14, color, extra=chr(32)+"text-anchor=" + chr(34) + "end" + chr(34) + " font-weight=" + chr(34) + "700" + chr(34))}</g>')
        names = ("Boletín semanal", "Factura adjunta", "Restablece tu clave") if es else ("Weekly newsletter", "Invoice attached", "Reset your password")
        o = mail(83, names[1], "revisar" if es else "review", "#b26a00", 1)
        o += '<g class="sort-a">' + mail(31, names[0], "después" if es else "later", "#8a8a8a", 0) + '</g>'
        o += ('<g class="sort-b"><rect class="halo" opacity="0" x="31" y="130" width="338" height="50" rx="13" fill="none" stroke="#c0262d" stroke-width="3"/>'
              + mail(135, names[2], "primero" if es else "first", "#c0262d", 2) + '</g>')
        o += ('<g class="glass" opacity="0"><circle cx="262" cy="51" r="17" fill="#fff" fill-opacity=".25" stroke="#3a2a08" stroke-width="4"/>'
              '<path d="M274 63L290 79" stroke="#3a2a08" stroke-width="6" stroke-linecap="round"/></g>')
        return o + txt(36, 201, "ordenando por riesgo" if es else "ranking by risk", 12, "#3a2a08") + \
            "".join(f'<circle class="dot" {delay(i*.15-1)} cx="{(190 if es else 156)+i*8}" cy="198" r="2.2" fill="#3a2a08"/>' for i in range(3))
    if slug == "kev-digest":
        o = ('<circle cx="54" cy="104" r="36" fill="#000" opacity=".3" filter="url(#blur)"/><circle cx="52" cy="100" r="34" fill="#4a0d16"/>'
             '<circle cx="52" cy="96" r="34" fill="#fff"/><g transform="translate(52 96)">'
             + "".join(f'<path d="M0 -28V-23" stroke="#8f1d2c" stroke-width="2" transform="rotate({i*45})"/>' for i in range(8))
             + '<g class="hand"><path d="M0 0V-22" stroke="#8f1d2c" stroke-width="3" stroke-linecap="round"/></g>'
             '<path d="M0 0H13" stroke="#1b1b1b" stroke-width="3.5" stroke-linecap="round"/><circle r="3.5" fill="#1b1b1b"/></g>')
        o += txt(52, 152, "cada 3 h" if es else "every 3 h", 13, extra='text-anchor="middle" font-weight="700"')
        o += f'<g class="drop">{slab(108, 26, 272, 42, "#6a1420")}{txt(124, 52, "Nueva entrada en KEV" if es else "New KEV entry", 13.5)}'
        o += f'<g class="badge">{box(332, 20, 50, 18, "#ffd166", "rx=" + chr(34) + "9" + chr(34))}{txt(357, 33, "nueva" if es else "new", 11, "#4a0d16", extra=chr(32)+"text-anchor=" + chr(34) + "middle" + chr(34) + " font-weight=" + chr(34) + "800" + chr(34))}</g></g>'
        o += (f'<g class="shake">{slab(108, 82, 272, 42, "#6a1420")}<path d="M131 92L142 112H120Z" fill="#ffd166"/>'
              + txt(131, 110, "!", 12, "#4a0d16", extra='text-anchor="middle" font-weight="800"')
              + txt(152, 108, "Usado en ransomware" if es else "Used by ransomware", 13.5, "#ffd166") + '</g>')
        o += (slab(108, 138, 272, 42, "#6a1420") + '<circle cx="130" cy="159" r="10" fill="#7fe0c8"/>'
              '<path class="tick" d="M125 159L129 163L136 155" fill="none" stroke="#0d4f4a" stroke-width="3"/>'
              + txt(152, 164, "Registro actualizado" if es else "Record updated", 13.5))
        return o
    if slug == "vision-one-crem":
        o = '<path d="M34 186L56 170H376L354 186Z" fill="#000" opacity=".3"/>'
        pts = []
        for i, h in enumerate((44, 70, 56, 104, 84)):
            x, y = 56 + i*60, 182 - h
            pts.append((x + 24, y - 16))
            o += (f'<g class="bar" {delay(round(i*.18-7, 2))}><rect x="{x}" y="{y}" width="34" height="{h}" fill="#4fc7ab"/>'
                  f'<path d="M{x+34} {y}l14 -10v{h}l-14 10Z" fill="#2a8270"/><path d="M{x} {y}l14 -10h34l-14 10Z" fill="#b5f4e3"/>'
                  f'<rect x="{x}" y="{y}" width="34" height="{h}" fill="url(#gloss)"/></g>')
        o += '<path class="trend" d="M' + "L".join(f"{x} {y}" for x, y in pts) + '" fill="none" stroke="#ffd166" stroke-width="3" stroke-linejoin="round"/>'
        o += "".join(f'<circle class="node" cx="{x}" cy="{y}" r="5" fill="#fff" stroke="#ffd166" stroke-width="2.5"/>' for x, y in pts)
        for i, name in enumerate(("HTML", "Word", "PDF")):
            x = 24 + i*66
            o += (f'<g class="chip" {delay(i*.5-7)}>{slab(x, 14, 56, 24, "#ffffff", depth=4, rx=6)}'
                  + txt(x+28, 31, name, 12.5, "#0d4f4a", extra='text-anchor="middle" font-weight="800"') + '</g>')
        return o
    o = ""
    pos = [(56 + (i % 4)*76 + (38 if i >= 4 else 0), 30 + (i//4)*78) for i in range(7)]
    for i, (x, y) in enumerate(pos):
        d = i - 7
        o += (f'<rect x="{x+4}" y="{y+15}" width="58" height="56" rx="10" fill="#000" opacity=".28" filter="url(#blur)"/>'
              f'<rect x="{x}" y="{y+10}" width="58" height="56" rx="10" fill="#22309a"/>'
              f'<g class="press" {delay(d)}>{box(x, y, 58, 56, "#4a60ee", "rx=" + chr(34) + "10" + chr(34))}{box(x, y, 58, 56, "url(#gloss)", "rx=" + chr(34) + "10" + chr(34))}'
              f'<g class="flash" opacity="0" {delay(d)}>{box(x, y, 58, 56, "#ffffff", "rx=" + chr(34) + "10" + chr(34))}</g>'
              f'<g transform="translate({x+29} {y+28})" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">{ICONS[i]}</g></g>')
    x, y = pos[0]
    o += f'<g class="cursor"><path d="M{x+36} {y+34}l0 24l6 -6l5 11l6 -3l-5 -10h9Z" fill="#fff" stroke="#101a5c" stroke-width="1.8"/></g>'
    return o

def extras(slug):
    """Brillo que cruza la escena y partículas que suben."""
    k = list(CARDS).index(slug)
    o = "".join(f'<circle class="rise" {delay(round(-(i*1.3+k*.4), 1))} cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity="0"/>'
                for i, (x, y, r) in enumerate(((18, 190, 2), (384, 170, 2.5), (30, 110, 1.5), (370, 100, 1.8), (200, 204, 1.6))))
    return o + f'<g class="shine" {delay(-k*1.1)}><path d="M-170 0H-120L-200 210H-250Z" fill="#fff" opacity=".12"/></g>'

DEFS = """<defs>
<filter id="blur" x="-30%" y="-60%" width="160%" height="220%"><feGaussianBlur stdDeviation="5"/></filter>
<filter id="drop" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="7" stdDeviation="7" flood-color="#000" flood-opacity=".38"/></filter>
<linearGradient id="gloss" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".28"/><stop offset=".45" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".12"/></linearGradient>
<linearGradient id="shadeg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#1631e0" stop-opacity=".25"/></linearGradient>
<radialGradient id="glow" cx=".28" cy=".05" r="1"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
</defs>"""

def card(t, slug, lang):
    c = THEMES[t]; name, stack, desc = CARDS[slug]
    lines = [(l, c["text"]) for l in textwrap.wrap(desc[lang][0], width=46)] + [(l, c["muted"]) for l in textwrap.wrap(desc[lang][1], width=46)]
    assert len(lines) <= 4, (slug, lang, lines)
    body = "".join(txt(20, 268+i*20, l, 14.5, col, SANS) for i, (l, col) in enumerate(lines))
    bg = SCENE_BG[slug]
    foot = ("#262626", "#171717") if t == "dark" else ("#ffffff", "#ececec")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 398" width="420" height="398" role="img" aria-label="{escape(name)}: {escape(" ".join(desc[lang]))}">
{STYLE}
{DEFS}
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{shade(bg, .14)}"/><stop offset="1" stop-color="{shade(bg, -.3)}"/></linearGradient>
<linearGradient id="foot" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{foot[0]}"/><stop offset="1" stop-color="{foot[1]}"/></linearGradient>
<clipPath id="r"><rect width="400" height="370" rx="16"/></clipPath>
<g transform="translate(10 6)">
<rect y="8" width="400" height="370" rx="16" fill="{shade(bg, -.45)}" filter="url(#drop)"/>
<g clip-path="url(#r)"><rect width="400" height="370" fill="url(#foot)"/><rect width="400" height="210" fill="url(#bg)"/><rect width="400" height="210" fill="url(#glow)"/>{scene(slug, lang)}{extras(slug)}
<rect y="210" width="400" height="10" fill="#000" opacity=".22" filter="url(#blur)"/></g>
<rect x=".75" y=".75" width="398.5" height="368.5" rx="16" fill="none" stroke="{c["border"]}" stroke-width="1.5"/>
<path d="M16 1.5H384" stroke="#fff" stroke-opacity=".35" stroke-width="1.5"/>
{txt(20, 242, name, 21, c["text"], SANS, 'font-weight="800"')}
{body}
{txt(20, 351, stack, 12.5, c["accent"])}
</g>
</svg>
'''

def main():
    for t in THEMES:
        for lang in ("es", "en"):
            save(f"banner-{lang}-{t}.svg", banner(t, lang))
            save(f"banner-{lang}-{t}-m.svg", banner_mobile(t))
            for slug in CARDS:
                save(f"card-{lang}-{slug}-{t}.svg", card(t, slug, lang))
        for label in ("LinkedIn", "Portfolio", "Credly", "Email"):
            save(f"pill-{label.lower()}-{t}.svg", pill(t, label))
    print(len(list(OUT.glob("*.svg"))), "SVG en", OUT)

if __name__ == "__main__":
    main()
