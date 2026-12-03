#!/usr/bin/env python3
"""Genera los SVG del README del perfil (banner, botones, stack y tarjetas).

Uso: python3 scripts/build_assets.py   (sin dependencias; escribe en assets/)
Cada pieza sale en variante oscura y clara; el README las elige con <picture>.
"""
import textwrap
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
SANS = "ui-sans-serif, system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

THEMES = {
    "dark": dict(bg="#14090c", surface="#1c0f14", border="#3a1a24", accent="#c9456a",
                 accent2="#7a1f33", text="#f2e6e9", muted="#b39aa2", grid="#26121a"),
    "light": dict(bg="#fbf5f6", surface="#ffffff", border="#e3c9d0", accent="#a62a47",
                  accent2="#d9a3b1", text="#2a1217", muted="#6e5158", grid="#f0e1e5"),
}

def save(name, svg):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(svg, encoding="utf-8", newline="\n")

def banner(t, lang):
    c = THEMES[t]
    sub = {"es": "SOC Analyst · Blue Team · Detección de amenazas con IA",
           "en": "SOC Analyst · Blue Team · AI-driven threat detection"}[lang]
    place = "Badalona · Barcelona"
    cx, cy = 1130, 150
    rings = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{c["border"]}" stroke-width="1.5"/>'
                    for r in (35, 70, 105, 140))
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c["accent"]}" opacity="{o}"/>'
                   for x, y, r, o in ((1070, 95, 5, .9), (1185, 118, 4.5, .7), (1165, 200, 5.5, .85), (1050, 188, 4, .6)))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 300" width="1280" height="300" role="img" aria-label="Eduardo Olivares Hernández. {escape(sub)}">
<defs>
<pattern id="g" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="{c["grid"]}" stroke-width="1"/></pattern>
<linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="{c["bg"]}" stop-opacity="0"/><stop offset=".6" stop-color="{c["bg"]}" stop-opacity="0"/><stop offset="1" stop-color="{c["bg"]}" stop-opacity=".0"/></linearGradient>
<linearGradient id="sweepg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c["accent"]}" stop-opacity="0"/><stop offset="1" stop-color="{c["accent"]}" stop-opacity=".35"/></linearGradient>
<style>
.sweep{{transform-origin:{cx}px {cy}px;animation:spin 14s linear infinite}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
@media (prefers-reduced-motion:reduce){{.sweep{{animation:none}}}}
</style>
</defs>
<rect width="1280" height="300" rx="14" fill="{c["bg"]}"/>
<rect width="1280" height="300" rx="14" fill="url(#g)"/>
<rect x=".75" y=".75" width="1278.5" height="298.5" rx="13.5" fill="none" stroke="{c["border"]}" stroke-width="1.5"/>
{rings}
<path d="M{cx-140} {cy}H{cx+140}M{cx} {cy-140}V{cy+140}" stroke="{c["border"]}" stroke-width="1.5"/>
<path class="sweep" d="M{cx} {cy}L{cx+140} {cy}A140 140 0 0 0 {cx+140*0.8660:.1f} {cy-70}Z" fill="url(#sweepg)"/>
{dots}
<circle cx="{cx}" cy="{cy}" r="5" fill="{c["accent"]}"/>
<rect x="72" y="86" width="44" height="4" rx="2" fill="{c["accent"]}"/>
<text x="72" y="156" font-family="{SANS}" font-size="66" font-weight="700" fill="{c["text"]}" letter-spacing="-1">Eduardo Olivares</text>
<text x="72" y="204" font-family="{MONO}" font-size="24" fill="{c["accent"]}">{escape(sub)}</text>
<text x="72" y="248" font-family="{MONO}" font-size="20" fill="{c["muted"]}">{escape(place)}</text>
</svg>
'''

def pill(t, label):
    c = THEMES[t]
    w = int(len(label) * 9.6 + 44)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 38" width="{w}" height="38" role="img" aria-label="{escape(label)}">
<rect x=".75" y=".75" width="{w-1.5}" height="36.5" rx="18.25" fill="{c["surface"]}" stroke="{c["accent"]}" stroke-width="1.5"/>
<text x="{w/2}" y="24" text-anchor="middle" font-family="{SANS}" font-size="15" font-weight="600" fill="{c["text"]}">{escape(label)}</text>
</svg>
'''

SKILLS = ["Trend Vision One", "Defender XDR", "Microsoft Sentinel", "Entra ID", "Fortinet", "Active Directory",
          "KQL", "Sigma", "Python", "TypeScript", "Astro", "Docker", "Ollama"]

def skills(t):
    c = THEMES[t]; maxw = 1000; x = y = 0; rows = []; cur = []
    for s in SKILLS:
        w = int(len(s) * 10.8 + 36)
        if x + w > maxw: rows.append(cur); cur = []; x = 0
        cur.append((x, s, w)); x += w + 10
    rows.append(cur)
    body = ""
    for i, row in enumerate(rows):
        for x, s, w in row:
            body += (f'<rect x="{x+1}" y="{i*54+1}" width="{w}" height="42" rx="9" fill="{c["surface"]}" stroke="{c["border"]}" stroke-width="1.5"/>'
                     f'<rect x="{x+1}" y="{i*54+1}" width="5" height="42" rx="2.5" fill="{c["accent"]}"/>'
                     f'<text x="{x+w/2+3}" y="{i*54+28}" text-anchor="middle" font-family="{MONO}" font-size="18" fill="{c["text"]}">{escape(s)}</text>')
    h = len(rows) * 54 - 10
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {maxw+4} {h}" width="{maxw+4}" height="{h}" role="img" '
            f'aria-label="{escape(", ".join(SKILLS))}">{body}</svg>\n')

CARDS = {
 "vigia": ("Vigía", "EASM · OSINT", "Python · FastAPI · Next.js · Ollama",
   {"es": ("Agente OSINT de superficie de ataque con LLM local.", "Cada hallazgo lleva su evidencia; riesgo con CVSS, KEV y EPSS."),
    "en": ("Attack surface OSINT agent with a local LLM.", "Every finding carries evidence; risk from CVSS, KEV and EPSS.")}),
 "llm-chatbot-pentest": ("LLM Chatbot Pentest", "RED TEAM", "Python · PyRIT",
   {"es": ("Red teaming autónomo de chatbots LLM (OWASP Top 10).", "Informe reproducible. Solo uso autorizado."),
    "en": ("Autonomous red teaming for LLM chatbots (OWASP Top 10).", "Reproducible report. Authorized use only.")}),
 "phishlab": ("PhishLab", "PHISHING", "HTML · GoPhish",
   {"es": ("Plantillas para simulaciones de phishing autorizadas.", "Exporta a GoPhish y no tiene dependencias."),
    "en": ("Templates for authorized phishing simulations.", "Exports to GoPhish and has no dependencies.")}),
 "kev-digest": ("KEV Digest", "THREAT INTEL", "Python · GitHub Actions",
   {"es": ("Vigila el catálogo CISA KEV cada tres horas.", "Marca lo usado en ransomware y guarda el registro."),
    "en": ("Watches the CISA KEV catalog every three hours.", "Flags ransomware use and keeps a versioned record.")}),
 "northgate-browser": ("NorthGate Browser", "PRIVACIDAD", "Rust · ONNX · JavaScript",
   {"es": ("Fork de Mullvad/Firefox con detección de phishing", "en el propio dispositivo (ONNX), sin telemetría."),
    "en": ("Mullvad/Firefox fork with on-device phishing", "detection (ONNX) and no telemetry.")}),
 "eduolihez-com": ("eduolihez.com", "PORTFOLIO", "Astro · TypeScript · PHP",
   {"es": ("Portfolio y blog trilingüe (ES/EN/CA).", "Astro estático y API propia en PHP/MySQL."),
    "en": ("Trilingual portfolio and blog (ES/EN/CA).", "Static Astro and a custom PHP/MySQL API.")}),
}

def card(t, slug, lang):
    c = THEMES[t]; name, kind, stack, desc = CARDS[slug]
    if lang == "en" and slug == "northgate-browser": kind = "PRIVACY"
    lines = textwrap.wrap(" ".join(desc[lang]), width=40)[:3]
    kw = int(len(kind) * 8 + 20)
    txt = "".join(f'<text x="24" y="{86+i*22}" font-family="{SANS}" font-size="14.5" fill="{c["text"] if i == 0 else c["muted"]}">{escape(l)}</text>'
                  for i, l in enumerate(lines))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 176" width="400" height="176" role="img" aria-label="{escape(name)}: {escape(" ".join(desc[lang]))}">
<rect x=".75" y=".75" width="398.5" height="174.5" rx="12" fill="{c["surface"]}" stroke="{c["border"]}" stroke-width="1.5"/>
<rect x="0" y="22" width="5" height="132" rx="2.5" fill="{c["accent"]}"/>
<text x="24" y="46" font-family="{SANS}" font-size="21" font-weight="700" fill="{c["text"]}">{escape(name)}</text>
<rect x="{378-kw}" y="26" width="{kw}" height="22" rx="11" fill="none" stroke="{c["accent"]}" stroke-width="1.2"/>
<text x="{378-kw/2}" y="41" text-anchor="middle" font-family="{MONO}" font-size="10.5" font-weight="600" letter-spacing=".5" fill="{c["accent"]}">{escape(kind)}</text>
{txt}
<text x="24" y="156" font-family="{MONO}" font-size="12.5" fill="{c["accent"]}">{escape(stack)}</text>
</svg>
'''

def main():
    for t in THEMES:
        for lang in ("es", "en"):
            save(f"banner-{lang}-{t}.svg", banner(t, lang))
            for slug in CARDS:
                save(f"card-{lang}-{slug}-{t}.svg", card(t, slug, lang))
        for label in ("LinkedIn", "Portfolio", "Credly", "Email"):
            save(f"pill-{label.lower()}-{t}.svg", pill(t, label))
        save(f"stack-{t}.svg", skills(t))
    print(len(list(OUT.glob("*.svg"))), "SVG en", OUT)

if __name__ == "__main__":
    main()
