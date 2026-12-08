#!/usr/bin/env python3
"""Genera los SVG del README del perfil (banner, botones y tarjetas).

Uso: python3 scripts/build_assets.py   (sin dependencias; escribe en assets/)
Cada pieza sale en variante oscura y clara; el README las elige con <picture>.
"""
import sys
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
    sub = "SOC Analyst · Cloud Security & IAM · AI Security"
    place = "Badalona · Barcelona"
    size = 100
    first, w1 = wordmark("Eduardo Olivares", 64, 190, size, c["text"])
    second, _ = wordmark("Hernández", 64 + w1 + size * 0.26, 190, size, c["text"])
    # recorrido de la alerta: texto grande (30 px) para que se lea también en el móvil
    nodes, x, mid = "", 64, 334
    for i, label in enumerate(STEPS[lang]):
        on = i == 1
        nodes += (f'<rect x="{x+.75}" y="{mid-19.25}" width="38.5" height="38.5" fill="{c["accent"] if on else c["bg"]}" '
                  f'stroke="{c["accent"] if on else c["line"]}" stroke-width="1.5"/>'
                  f'<text x="{x+54}" y="{mid+10}" font-family="{MONO}" font-size="30" fill="{c["text"] if on else c["muted"]}">{escape(label)}</text>')
        x += 54 + len(label) * 18
        if i < 3:
            nodes += f'<path d="M{x+12} {mid}H{x+36}" stroke="{c["line"]}" stroke-width="1.5"/>'
            x += 48
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 400" width="1280" height="400" role="img" aria-label="Eduardo Olivares Hernández. {escape(sub)}">
<rect width="1280" height="400" fill="{c["bg"]}"/>
<rect x=".75" y=".75" width="1278.5" height="398.5" fill="none" stroke="{c["border"]}" stroke-width="1.5"/>
<rect x="64" y="56" width="64" height="6" fill="{c["accent"]}"/>
<text x="1216" y="66" text-anchor="end" font-family="{MONO}" font-size="30" fill="{c["muted"]}">{escape(place)}</text>
{first}
{second}
<text x="64" y="262" font-family="{MONO}" font-size="36" fill="{c["accent"]}">{escape(sub)}</text>
{nodes}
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

def card(t, slug, lang):
    """Tarjeta ancha (880x180) para ir de una en una: el texto sigue legible al reducirla en el móvil."""
    c = THEMES[t]; name, stack, desc = CARDS[slug]
    for sentence in desc[lang]:
        assert len(sentence) * 13.0 <= 824, (slug, lang, "frase demasiado larga", sentence)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 180" width="880" height="180" role="img" aria-label="{escape(name)}: {escape(" ".join(desc[lang]))}">
<rect x=".75" y=".75" width="878.5" height="178.5" fill="{c["surface"]}" stroke="{c["border"]}" stroke-width="1.5"/>
<rect x="28" y="26" width="28" height="4" fill="{c["accent"]}"/>
<text x="28" y="64" font-family="{SANS}" font-size="32" font-weight="800" fill="{c["text"]}" letter-spacing="-.4">{escape(name)}</text>
<text x="28" y="100" font-family="{SANS}" font-size="24" fill="{c["text"]}">{escape(desc[lang][0])}</text>
<text x="28" y="130" font-family="{SANS}" font-size="24" fill="{c["muted"]}">{escape(desc[lang][1])}</text>
<text x="28" y="160" font-family="{MONO}" font-size="21" fill="{c["accent"]}">{escape(stack)}</text>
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
    print(len(list(OUT.glob("*.svg"))), "SVG en", OUT)

if __name__ == "__main__":
    main()
