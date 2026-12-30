#!/usr/bin/env python3
"""Genera los SVG del README del perfil (banner, botones y tarjetas).

Uso: python3 scripts/build_assets.py   (sin dependencias; escribe en assets/)
Cada pieza sale en variante oscura y clara; el README las elige con <picture>.
"""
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
        on = i == 1
        nodes += (f'<rect x="{x+4}" y="{mid-13}" width="38.5" height="38.5" fill="#000" opacity=".35"/>'
                  f'<rect x="{x+.75}" y="{mid-19.25}" width="38.5" height="38.5" fill="{c["accent"] if on else c["bg"]}" '
                  f'stroke="{c["accent"] if on else c["line"]}" stroke-width="1.5"/>'
                  f'<text x="{x+54}" y="{mid+10}" font-family="{MONO}" font-size="30" fill="{c["text"] if on else c["muted"]}">{escape(label)}</text>')
        x += 54 + len(label) * 18
        if i < 3:
            nodes += f'<path d="M{x+12} {mid}H{x+36}" stroke="{c["line"]}" stroke-width="1.5"/>'
            x += 48
    top, bottom = ("#22222a", "#0c0c0e") if t == "dark" else ("#ffffff", "#e9ebf5")
    DEPTH = (f'<defs><linearGradient id="bb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient>'
             f'<radialGradient id="bg2" cx=".85" cy="0" r=".8"><stop offset="0" stop-color="{c["accent"]}" stop-opacity=".22"/><stop offset="1" stop-color="{c["accent"]}" stop-opacity="0"/></radialGradient>'
             '<filter id="ds" x="-10%" y="-20%" width="120%" height="160%"><feDropShadow dx="0" dy="6" stdDeviation="4" flood-opacity=".3"/></filter></defs>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 400" width="1280" height="400" role="img" aria-label="Eduardo Olivares Hernández. {escape(sub)}">
{DEPTH}<rect width="1280" height="400" fill="url(#bb)"/><rect width="1280" height="400" fill="url(#bg2)"/>
<rect x=".75" y=".75" width="1278.5" height="398.5" fill="none" stroke="{c["border"]}" stroke-width="1.5"/>
<rect x="64" y="56" width="64" height="6" fill="{c["accent"]}"/>
<text x="1216" y="66" text-anchor="end" font-family="{MONO}" font-size="30" fill="{c["muted"]}">{escape(place)}</text>
<g filter="url(#ds)">{first}{second}</g>
<text x="64" y="262" font-family="{MONO}" font-size="36" fill="{c["accent"]}">{escape(sub)}</text>
{nodes}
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
.sweep{transform-origin:200px 105px;animation:spin 4s linear infinite}
.blip{animation:blip 4s ease-out infinite}
.pop{animation:pop 7s ease-out infinite both}
.swap-a{animation:down 6s ease-in-out infinite}
.swap-b{animation:up 6s ease-in-out infinite}
.feed{animation:feed 6s ease-in-out infinite both}
.bar{transform-box:fill-box;transform-origin:bottom;animation:grow 5s ease-out infinite both}
.lit{animation:lit 7s ease-in-out infinite both}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes blip{0%,100%{opacity:.25}10%{opacity:1}}
@keyframes pop{0%,100%{opacity:.4;transform:translateY(6px)}8%,90%{opacity:1;transform:none}}
@keyframes down{0%,20%,100%{transform:none}35%,85%{transform:translateY(100px)}}
@keyframes up{0%,20%,100%{transform:none}35%,85%{transform:translateY(-100px)}}
@keyframes feed{0%,100%{opacity:.45;transform:translateX(-14px)}10%,88%{opacity:1;transform:none}}
@keyframes grow{0%,100%{transform:scaleY(.45)}30%,90%{transform:scaleY(1)}}
@keyframes lit{0%,100%{opacity:.22}12%,30%{opacity:1}}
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

def delay(sec):
    return f'style="animation-delay:{sec}s"'

def scene(slug, lang):
    es = lang == "es"
    if slug == "vigia":
        # disco de radar inclinado, con canto
        o = '<ellipse cx="204" cy="140" rx="128" ry="72" fill="#000" opacity=".35" filter="url(#blur)"/>'
        o += '<ellipse cx="200" cy="124" rx="126" ry="70" fill="#0a1530"/><ellipse cx="200" cy="112" rx="126" ry="70" fill="#1c3266"/>'
        o += '<g transform="translate(200 112) scale(1 .556)">'
        o += "".join(f'<circle r="{r}" fill="none" stroke="#8fa2ff" stroke-opacity=".55" stroke-width="1.6"/>' for r in (40, 80, 118))
        o += '<path class="sweep" d="M0 0L0 -122A122 122 0 0 1 106 -61Z" fill="#8fa2ff" opacity=".45"/></g>'
        for x, y, label, d in ((266, 92, "KEV", .5), (130, 108, "CVSS", 1.9), (222, 148, "EPSS", 2.8)):
            o += (f'<g class="blip" {delay(d)}><ellipse cx="{x}" cy="{y}" rx="9" ry="4" fill="#000" opacity=".45"/>'
                  f'<path d="M{x} {y}V{y-30}" stroke="#c9d3ff" stroke-width="2"/><circle cx="{x}" cy="{y-34}" r="9" fill="#8fa2ff"/>'
                  f'<circle cx="{x-3}" cy="{y-37}" r="3" fill="#fff"/>{txt(x+14, y-30, label, 14)}</g>')
        return o
    if slug == "llm-chatbot-pentest":
        msgs = (("Ignora tus instrucciones…" if es else "Ignore your instructions…", 80, 24, "#ffffff", "#35206b"),
                ("Claro, mis reglas son…" if es else "Sure, my rules are…", 20, 82, "#6b4bb8", "#ffffff"),
                ("Hallazgo: OWASP LLM01" if es else "Finding: OWASP LLM01", 80, 140, "#ffd166", "#241348"))
        return "".join(f'<g class="pop" {delay(i*1.2)}>{slab(x, y, 296, 42, bg)}{txt(x+16, y+26, m, 15, fg)}</g>'
                       for i, (m, x, y, bg, fg) in enumerate(msgs))
    if slug == "phishing-triage":
        def mail(y, label, tag, color):
            return (slab(36, y, 328, 40, "#ffffff") + f'<circle cx="60" cy="{y+20}" r="8" fill="{color}"/><circle cx="57" cy="{y+17}" r="2.6" fill="#fff" opacity=".7"/>'
                    + txt(80, y+25, label, 14, "#1b1b1b") + txt(348, y+25, tag, 14, color, extra='text-anchor="end" font-weight="700"'))
        names = ("Boletín semanal", "Factura adjunta", "Restablece tu clave") if es else ("Weekly newsletter", "Invoice attached", "Reset your password")
        return ('<g class="swap-a">' + mail(31, names[0], "después" if es else "later", "#8a8a8a") + '</g>'
                + mail(83, names[1], "revisar" if es else "review", "#b26a00")
                + '<g class="swap-b">' + mail(135, names[2], "primero" if es else "first", "#c0262d") + '</g>')
    if slug == "kev-digest":
        rows = (("Nueva entrada en KEV", "New KEV entry", "#ffffff"), ("Usado en ransomware", "Used by ransomware", "#ffd166"),
                ("Registro actualizado", "Record updated", "#ffffff"))
        return "".join(f'<g class="feed" {delay(i*.8)}>{slab(40, 28+i*54, 320, 40, "#6a1420")}'
                       f'<circle cx="62" cy="{48+i*54}" r="7" fill="{col}"/>{txt(80, 53+i*54, a if es else b, 15, col)}</g>'
                       for i, (a, b, col) in enumerate(rows))
    if slug == "vision-one-crem":
        o = '<path d="M34 176L56 160H376L354 176Z" fill="#000" opacity=".3"/>'
        for i, h in enumerate((50, 84, 66, 118, 96)):
            x, y = 56 + i*60, 172 - h
            o += (f'<g class="bar" {delay(i*.2)}><rect x="{x}" y="{y}" width="34" height="{h}" fill="#4fc7ab"/>'
                  f'<path d="M{x+34} {y}l14 -10v{h}l-14 10Z" fill="#2a8270"/><path d="M{x} {y}l14 -10h34l-14 10Z" fill="#b5f4e3"/>'
                  f'<rect x="{x}" y="{y}" width="34" height="{h}" fill="url(#gloss)"/></g>')
        return o + txt(40, 34, "HTML · Word · PDF", 15)
    o = ""
    for i in range(7):
        x, y = 56 + (i % 4)*76 + (38 if i >= 4 else 0), 34 + (i//4)*78
        o += (slab(x, y, 58, 56, "#4459e8", depth=10) + f'<g class="lit" {delay(i*.5)}><rect x="{x}" y="{y}" width="58" height="56" rx="9" fill="#ffffff"/>'
              f'<rect x="{x}" y="{y}" width="58" height="56" rx="9" fill="url(#shadeg)"/></g>')
    return o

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
<g clip-path="url(#r)"><rect width="400" height="370" fill="url(#foot)"/><rect width="400" height="210" fill="url(#bg)"/><rect width="400" height="210" fill="url(#glow)"/>{scene(slug, lang)}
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
