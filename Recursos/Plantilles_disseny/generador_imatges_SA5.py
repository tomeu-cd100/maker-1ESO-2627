#!/usr/bin/env python3
"""Il·lustracions de les pràctiques de la SA5 (una peça per a tu) — Aula Maker.

ÚS (des de l'arrel del repo):  python Recursos/Plantilles_disseny/generador_imatges_SA5.py Recursos/imatges
Crea sa5_tira_tolerancies.svg (la tira de 3 forats o ranures per provar la mida) i
sa5_kit_encaix_creu.svg (dues peces planes amb ranura que s'encaixen en creu).
"""
import sys
from html import escape
from pathlib import Path

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
TINTA = "#123a66"; COTA = "#c9820a"; PLA = "#f2c230"; PLA2 = "#e0a100"; GRIS = "#5b6b7f"; OK = "#1f8a4c"
FONT = 'font-family="Segoe UI, Roboto, sans-serif"'


def svg(w, h, cos, titol):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{titol}">'
            f'<title>{titol}</title><rect width="{w}" height="{h}" fill="#fff"/>'
            f'<defs><marker id="f" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
            f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{COTA}"/></marker></defs>{cos}</svg>\n')


def text(x, y, t, mida=15, color=TINTA, pes="400", anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{mida}" font-weight="{pes}" fill="{color}" text-anchor="{anchor}" {FONT}>{escape(t, quote=False)}</text>'


# 1 · la tira de toleràncies (vista de dalt) + el boli de prova
c = text(20, 34, "La tira de toleràncies: tres forats seguits, un objecte teu", 18, pes="700")
c += f'<rect x="60" y="70" width="520" height="130" rx="10" fill="{PLA}" stroke="{TINTA}" stroke-width="2.5"/>'
for i, (d, et, col) in enumerate(((8.2, "8,2", GRIS), (8.4, "8,4", OK), (8.6, "8,6", GRIS))):
    cx = 160 + i * 160
    c += f'<circle cx="{cx}" cy="125" r="{d * 4.2:.1f}" fill="#fff" stroke="{TINTA}" stroke-width="2.5"/>'
    for k in range(i + 1):   # punts per saber quin forat és
        c += f'<circle cx="{cx - 8 * i + 16 * k}" cy="182" r="4" fill="{TINTA}"/>'
    c += text(cx, 238, f"Ø {et} mm", 16, col, "700", "middle")
c += text(160, 262, "massa just", 14, GRIS, anchor="middle")
c += text(320, 262, "✔ entra i no balla", 14, OK, "700", "middle")
c += text(480, 262, "balla", 14, GRIS, anchor="middle")
c += f'<circle cx="320" cy="125" r="31" fill="none" stroke="{OK}" stroke-width="3" stroke-dasharray="5 4"/>'
c += text(20, 300, "Boli de Ø 8,0 mm → el forat bo és el de 8,4 mm: la tolerància és de 0,4 mm.", 15, GRIS)
c += text(20, 322, "Els punts en relleu diuen quin forat és (1, 2 o 3). Tira petita: uns 10 min i unes 2 g.", 15, GRIS)
(OUT / "sa5_tira_tolerancies.svg").write_text(
    svg(640, 340, c, "Tira de toleràncies amb tres forats de 8,2, 8,4 i 8,6 mm; el bo és el que entra i no balla"),
    encoding="utf-8")

# 2 · kit pla en creu: dues peces amb ranura fins a la meitat
c = text(20, 34, "Kit pla: dues peces que s'encaixen en creu", 18, pes="700")
# peça A (ranura des de dalt)
c += (f'<path d="M40,90 L180,90 L180,160 L196,160 L196,90 L260,90 L260,230 L40,230 Z" fill="{PLA}" '
      f'stroke="{TINTA}" stroke-width="2.5"/>')
c += text(150, 260, "peça A: ranura des de dalt", 14, anchor="middle")
# peça B (ranura des de baix)
c += (f'<path d="M330,90 L550,90 L550,230 L486,230 L486,160 L470,160 L470,230 L330,230 Z" fill="{PLA2}" '
      f'stroke="{TINTA}" stroke-width="2.5"/>')
c += text(440, 260, "peça B: ranura des de baix", 14, anchor="middle")
# cotes de la ranura
c += (f'<line x1="180" y1="74" x2="196" y2="74" stroke="{COTA}" stroke-width="2" marker-start="url(#f)" marker-end="url(#f)"/>'
      + text(188, 66, "gruix + tolerància", 13, COTA, "700", "middle"))
c += (f'<line x1="206" y1="90" x2="206" y2="160" stroke="{COTA}" stroke-width="2" marker-start="url(#f)" marker-end="url(#f)"/>'
      + text(212, 130, "meitat", 13, COTA, "700"))
# muntat (perspectiva simple)
c += text(560, 66, "→ muntat", 16, pes="700")
c += (f'<path d="M600,230 L600,110 L660,90 L660,210 Z" fill="{PLA}" stroke="{TINTA}" stroke-width="2.5"/>'
      f'<path d="M570,150 L690,150 L690,230 L570,230 Z" fill="{PLA2}" stroke="{TINTA}" stroke-width="2.5" opacity=".95"/>')
c += text(20, 300, "Peces de 3 mm → ranures de 3,2-3,4 mm (prova-ho amb la tira). S'imprimeixen planes i sense", 15, GRIS)
c += text(20, 322, "suports, i un objecte gran (un faristol, un suport) cap dins el límit de < 1 h i < 40 g.", 15, GRIS)
(OUT / "sa5_kit_encaix_creu.svg").write_text(
    svg(720, 340, c, "Kit pla: dues peces amb una ranura fins a la meitat que s'encaixen en creu; la ranura fa el gruix més la tolerància"),
    encoding="utf-8")
print("SVG creats")
