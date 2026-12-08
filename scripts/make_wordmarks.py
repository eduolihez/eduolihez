#!/usr/bin/env python3
"""Convierte los titulares de los banners a trazados SVG con Archivo (la tipografía de eduolihez.com).

Un SVG dentro de <img> no carga fuentes externas, así que el titular se dibuja como trazado.
Uso (necesita fonttools y brotli; solo hace falta al cambiar un titular):

    python3 scripts/make_wordmarks.py ruta/a/archivo-latin-wdth-normal.woff2

Escribe scripts/wordmarks.py, que build_assets.py importa sin dependencias.
La fuente (Archivo, licencia OFL) no se guarda en el repositorio.
"""
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

# Los titulares de la web van condensados (font-stretch 72 %, peso 800).
AXES = {"wght": 800, "wdth": 72}
TEXTS = ["Eduardo Olivares", "Hernández", "eduolihez.com"]
OUT = Path(__file__).resolve().parent / "wordmarks.py"


def outline(font, text):
    gs, cmap, upm = font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm
    k = 1000 / upm
    x, parts = 0.0, []
    for ch in text:
        name = cmap[ord(ch)]
        pen = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        gs[name].draw(TransformPen(pen, (k, 0, 0, -k, x, 0)))  # y invertida: SVG crece hacia abajo
        parts.append(pen.getCommands())
        x += gs[name].width * k
    return " ".join(p for p in parts if p), round(x, 1)


def main(path):
    font = instantiateVariableFont(TTFont(path), AXES)
    lines = ['"""Generado por make_wordmarks.py (Archivo wght 800, wdth 72). No editar a mano."""', "", "WORDMARKS = {"]
    for t in TEXTS:
        d, w = outline(font, t)
        lines.append(f'    {t!r}: ({w}, "{d}"),')
    lines.append("}")
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print("escrito", OUT)


if __name__ == "__main__":
    main(sys.argv[1])
