#!/usr/bin/env python3
"""Il·lustracions de les pràctiques de la SA6 (repte en equip per a un usuari real) — Aula Maker.

ÚS (des de l'arrel del repo):  python Recursos/Plantilles_disseny/generador_imatges_SA6.py Recursos/imatges
Crea sa6_mecanismes.svg (el catàleg de 4 mecanismes amb les mides clau) i
sa6_exemple_calendari.svg (l'exemple resolt: calendari giratori per a P5).
"""
import math
import sys
from html import escape
from pathlib import Path

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
TINTA = "#123a66"; COTA = "#c9820a"; PLA = "#f2c230"; PLA2 = "#e0a100"; GRIS = "#5b6b7f"; BLAU = "#8fb8de"
FONT = 'font-family="Segoe UI, Roboto, sans-serif"'


def svg(w, h, cos, titol):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(titol)}">'
            f'<title>{escape(titol, quote=False)}</title><rect width="{w}" height="{h}" fill="#fff"/>'
            f'<defs><marker id="f" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
            f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{COTA}"/></marker></defs>{cos}</svg>\n')


def text(x, y, t, mida=15, color=TINTA, pes="400", anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{mida}" font-weight="{pes}" fill="{color}" '
            f'text-anchor="{anchor}" {FONT}>{escape(t, quote=False)}</text>')


def rect(x, y, w, h, fill=PLA, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{TINTA}" stroke-width="2.5" {extra}/>'


def poly(pts, fill=PLA):
    return f'<polygon points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="{fill}" stroke="{TINTA}" stroke-width="2.5"/>'


def panell(x0, y0, titol, linia1, linia2):
    c = f'<rect x="{x0}" y="{y0}" width="380" height="250" rx="12" fill="#f7f9fc" stroke="#c9d6e6"/>'
    c += text(x0 + 16, y0 + 30, titol, 17, pes="700")
    c += text(x0 + 16, y0 + 222, linia1, 14, GRIS)
    c += text(x0 + 16, y0 + 241, linia2, 14, GRIS)
    return c


# ---------- 1 · catàleg de mecanismes (2 × 2) ----------
c = text(20, 34, "Catàleg de mecanismes: tria'n un per a la solució de l'equip", 19, pes="700")
# Nivell 1: gir amb pern (secció)
x, y = 20, 56
c += panell(x, y, "Nivell 1 · Gir amb pern", "Forat = pern + 0,4 mm → gira.", "Forat = pern + 0,2 mm → queda fix (SA4).")
c += rect(x + 60, y + 70, 110, 26) + rect(x + 210, y + 70, 110, 26)               # peça fixa (dues meitats de la secció)
c += rect(x + 60, y + 112, 260, 22, PLA2)                                            # roda
c += rect(x + 170, y + 56, 40, 14, "#fff") + rect(x + 174, y + 70, 32, 90, "#fff")  # pern amb cap (blanc)
c += rect(x + 160, y + 160, 60, 12, "#fff")
c += text(x + 330, y + 88, "base", 13) + text(x + 330, y + 128, "roda", 13)
c += text(x + 190, y + 196, "pern amb cap", 13, anchor="middle")
# Nivell 2: clip a pressió
x, y = 420, 56
c += panell(x, y, "Nivell 2 · Clip a pressió", "Llengüeta de 2 mm de gruix i 15 mm de llarg:", "es doblega una mica i la dent (1 mm) fa «clic».")
c += rect(x + 60, y + 150, 260, 24)                                                    # base
c += poly([(x + 90, y + 150), (x + 90, y + 70), (x + 100, y + 70), (x + 100, y + 150)], PLA2)  # llengüeta
c += poly([(x + 100, y + 70), (x + 112, y + 80), (x + 100, y + 90)], PLA2)            # dent
c += rect(x + 112, y + 90, 180, 22, BLAU)                                              # tapa que queda agafada
c += text(x + 200, y + 106, "tapa", 13, anchor="middle")
c += (f'<line x1="{x + 70}" y1="{y + 70}" x2="{x + 70}" y2="{y + 150}" stroke="{COTA}" stroke-width="2" '
      f'marker-start="url(#f)" marker-end="url(#f)"/>') + text(x + 66, y + 115, "15", 13, COTA, "700", "end")
# Nivell 3: lliscament (secció d'una guia en cua d'oronella)
x, y = 20, 320
c += panell(x, y, "Nivell 3 · Lliscament", "Guia en cua d'oronella, com el rusc:", "0,3-0,4 mm d'aire per costat → llisca.")
c += poly([(x + 60, y + 170), (x + 60, y + 100), (x + 150, y + 100), (x + 135, y + 140), (x + 245, y + 140),
           (x + 230, y + 100), (x + 320, y + 100), (x + 320, y + 170)])                 # carril (femella)
c += poly([(x + 139, y + 136), (x + 154, y + 96), (x + 221, y + 96), (x + 236, y + 136)], BLAU)  # corredora
c += rect(x + 154, y + 66, 67, 30, BLAU)
c += text(x + 188, y + 60, "calaix", 13, anchor="middle") + text(x + 330, y + 160, "carril", 13)
# Nivell 4: frontissa (vista de dalt: nusos alternats + filament)
x, y = 420, 320
c += panell(x, y, "Nivell 4 · Frontissa", "Nusos alternats i un tros de filament (1,75 mm)", "com a eix. Forat dels nusos: 2,0 mm.")
for k in range(5):
    fill = PLA if k % 2 == 0 else BLAU
    c += rect(x + 70 + k * 50, y + 100, 46, 40, fill)
c += rect(x + 70, y + 60, 146, 40) + rect(x + 166, y + 140, 196, 40, BLAU)
c += f'<line x1="{x + 56}" y1="{y + 120}" x2="{x + 334}" y2="{y + 120}" stroke="#333" stroke-width="4"/>'
c += text(x + 300, y + 86, "eix: filament", 13, anchor="middle")
(OUT / "sa6_mecanismes.svg").write_text(svg(820, 590, c, "Catàleg de mecanismes de la SA6: gir amb pern, clip a pressió, lliscament i frontissa, amb les mides clau"), encoding="utf-8")

# ---------- 2 · exemple resolt: calendari giratori (vista explosionada simplificada) ----------
c = text(20, 34, "Exemple: el calendari giratori de P5 (4 peces, 1 mecanisme)", 19, pes="700")
c += rect(60, 70, 220, 220, PLA, 'rx="14"')                                                     # base
c += text(170, 312, "① base amb el pern (Lia)", 14, anchor="middle")
c += f'<circle cx="170" cy="180" r="90" fill="{BLAU}" stroke="{TINTA}" stroke-width="2.5"/>'      # roda
for k, d in enumerate(["DL", "DT", "DC", "DJ", "DV"]):
    a = math.radians(-90 + k * 72)
    c += text(170 + 62 * math.cos(a), 186 + 62 * math.sin(a), d, 15, pes="700", anchor="middle")
c += f'<circle cx="170" cy="180" r="9" fill="#fff" stroke="{TINTA}" stroke-width="2.5"/>'
c += poly([(170, 98), (160, 76), (180, 76)], PLA2)                                              # fletxa
c += text(340, 70, "② roda que gira (Èric)", 14) + text(340, 92, "③ fletxa amb clip (Jana)", 14)
c += text(340, 114, "④ penjador (Nil)", 14)
c += text(340, 160, "Contracte d'interfície", 15, pes="700")
c += text(340, 184, "· pern Ø 8,0 mm · forat de la roda 8,4 (gira)", 14, GRIS)
c += text(340, 206, "· el pern és part de la base (no és una peça solta)", 14, GRIS)
c += text(340, 228, "· clip: llengüeta de 2 mm, dent d'1 mm", 14, GRIS)
c += text(340, 262, "Requisit amb número: un nen de 5 anys la fa", 14)
c += text(340, 284, "girar amb un dit → prova: 5 de 5 ✔", 14)
(OUT / "sa6_exemple_calendari.svg").write_text(svg(760, 330, c, "Exemple resolt de la SA6: calendari giratori de 4 peces amb una roda que gira sobre un pern; contracte d'interfície amb les mides"), encoding="utf-8")
print("SVG creats")
