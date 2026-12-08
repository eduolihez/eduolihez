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
FIG = {"es": "Fig. 1 · Del evento a la respuesta", "en": "Fig. 1 · From event to response"}

def banner(t, lang):
    c = THEMES[t]
    sub = "SOC Analyst · Cloud Security & IAM · AI Security"
    place = "Badalona · Barcelona"
    nodes = ""
    xs = (770, 890, 1010, 1130)
    nodes += f'<path d="M{xs[0]+44} 150H{xs[3]}" stroke="{c["line"]}" stroke-width="1.5"/>'
    for i, (x, label) in enumerate(zip(xs, STEPS[lang])):
        fill = c["accent"] if i == 1 else c["bg"]
        stroke = c["accent"] if i == 1 else c["line"]
        nodes += (f'<rect x="{x}" y="128" width="44" height="44" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
                  f'<text x="{x+22}" y="204" text-anchor="middle" font-family="{MONO}" font-size="16" fill="{c["text"] if i == 1 else c["muted"]}">{escape(label)}</text>')
    nodes += f'<text x="{xs[0]}" y="252" font-family="{MONO}" font-size="14" fill="{c["muted"]}">{escape(FIG[lang])}</text>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 300" width="1280" height="300" role="img" aria-label="Eduardo Olivares Hernández. {escape(sub)}">
<defs>
<pattern id="g" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="{c["grid"]}" stroke-width="1"/></pattern>
</defs>
<rect width="1280" height="300" fill="{c["bg"]}"/>
<rect width="1280" height="300" fill="url(#g)"/>
<rect x=".75" y=".75" width="1278.5" height="298.5" fill="none" stroke="{c["border"]}" stroke-width="1.5"/>
{nodes}
<rect x="72" y="86" width="44" height="4" fill="{c["accent"]}"/>
<text x="72" y="156" font-family="{SANS}" font-size="62" font-weight="800" fill="{c["text"]}" letter-spacing="-1.5">Eduardo Olivares</text>
<text x="72" y="204" font-family="{MONO}" font-size="21" fill="{c["accent"]}">{escape(sub)}</text>
<text x="72" y="248" font-family="{MONO}" font-size="18" fill="{c["muted"]}">{escape(place)}</text>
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
            body += (f'<rect x="{x+1}" y="{i*54+1}" width="{w}" height="42" rx="2" fill="{c["surface"]}" stroke="{c["border"]}" stroke-width="1.5"/>'
                     f'<text x="{x+w/2+3}" y="{i*54+28}" text-anchor="middle" font-family="{MONO}" font-size="18" fill="{c["text"]}">{escape(s)}</text>')
    h = len(rows) * 54 - 10
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {maxw+4} {h}" width="{maxw+4}" height="{h}" role="img" '
            f'aria-label="{escape(", ".join(SKILLS))}">{body}</svg>\n')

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

def card(t, slug, lang):
    c = THEMES[t]; name, stack, desc = CARDS[slug]
    # cada frase se ajusta por separado: la primera en tinta, la segunda en gris
    lines = [(l, c["text"]) for l in textwrap.wrap(desc[lang][0], width=44)] +             [(l, c["muted"]) for l in textwrap.wrap(desc[lang][1], width=44)]
    assert len(lines) <= 4, (slug, lang, lines)
    txt = "".join(f'<text x="24" y="{80+i*21}" font-family="{SANS}" font-size="14.5" fill="{col}">{escape(l)}</text>'
                  for i, (l, col) in enumerate(lines))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 190" width="400" height="190" role="img" aria-label="{escape(name)}: {escape(" ".join(desc[lang]))}">
<rect x=".75" y=".75" width="398.5" height="188.5" fill="{c["surface"]}" stroke="{c["border"]}" stroke-width="1.5"/>
<text x="24" y="46" font-family="{SANS}" font-size="21" font-weight="800" fill="{c["text"]}" letter-spacing="-.3">{escape(name)}</text>
{txt}
<text x="24" y="170" font-family="{MONO}" font-size="12.5" fill="{c["accent"]}">{escape(stack)}</text>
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
