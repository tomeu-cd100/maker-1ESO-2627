#!/usr/bin/env python3
"""Il·lustracions de les pràctiques de la SA4 (medalló 3D del rusc) — Aula Maker.

ÚS (des de l'arrel del repo):  python Recursos/Plantilles_disseny/generador_imatges_SA4.py Recursos/imatges
Crea sa4_rajola_cotes.svg, sa4_medallo_capes.svg, sa4_medallo_pern.svg, sa4_connector.svg, sa4_cos_forat_agrupa.svg
i exemple_SA4_medallo.svg amb les mides reals de la rajola (100 mm, Ø56, osques 10/15/8)."""
import math, sys
from pathlib import Path
OUT = Path(sys.argv[1])
TINTA = "#123a66"; COTA = "#c9820a"; DM = "#d9b98a"; PLA = "#f2c230"; PLA2 = "#e0a100"; GRIS = "#5b6b7f"
FONT = 'font-family="Segoe UI, Roboto, sans-serif"'

def hexagon(cx, cy, r):
    return " ".join(f"{cx + r*math.cos(math.radians(60*k)):.1f},{cy + r*math.sin(math.radians(60*k)):.1f}" for k in range(6))

def rajola_path(cx, cy, s):
    """contorn amb osques (s = px/mm), mateixa geometria que el generador"""
    f = 100; r = f/math.sqrt(3)
    V = [(r*math.cos(math.radians(60*k)), r*math.sin(math.radians(60*k))) for k in range(6)]
    pts = []
    for k in range(6):
        (x0,y0),(x1,y1) = V[k], V[(k+1)%6]
        mx,my = (x0+x1)/2,(y0+y1)/2
        ux,uy = (x1-x0)/r,(y1-y0)/r
        h = math.hypot(mx,my); nx,ny = -mx/h,-my/h
        pts += [(x0,y0),(mx-ux*5,my-uy*5),(mx-ux*7.5+nx*8,my-uy*7.5+ny*8),(mx+ux*7.5+nx*8,my+uy*7.5+ny*8),(mx+ux*5,my+uy*5)]
    return "M " + " L ".join(f"{cx+x*s:.1f},{cy+y*s:.1f}" for x,y in pts) + " Z"

def fletxa_defs():
    return (f'<defs><marker id="f" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0,0 L10,5 L0,10 z" fill="{COTA}"/></marker></defs>')

def cota(x1,y1,x2,y2,txt,tx,ty,anchor="middle"):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{COTA}" stroke-width="2" marker-start="url(#f)" marker-end="url(#f)"/>'
            f'<text x="{tx}" y="{ty}" fill="{COTA}" font-size="17" font-weight="700" text-anchor="{anchor}" {FONT}>{txt}</text>')

def svg(w,h,cos,titol):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{titol}">'
            f'<title>{titol}</title><rect width="{w}" height="{h}" fill="#fff"/>{fletxa_defs()}{cos}</svg>\n')

# 1 · la rajola amb cotes (s = 2.6 px/mm)
s=2.6; cx,cy=300,190
c = f'<path d="{rajola_path(cx,cy,s)}" fill="{DM}" stroke="{TINTA}" stroke-width="2.5"/>'
c += f'<circle cx="{cx}" cy="{cy-4*s}" r="{28*s}" fill="none" stroke="{TINTA}" stroke-width="2" stroke-dasharray="7 5"/>'
c += f'<text x="{cx}" y="{cy-4*s+6}" text-anchor="middle" font-size="16" fill="{TINTA}" {FONT}>el medalló va aquí</text>'
c += f'<text x="{cx}" y="{cy+36*s}" text-anchor="middle" font-size="14" font-weight="700" fill="{TINTA}" {FONT}>NOM</text>'
c += cota(cx-28*s, cy-4*s-28*s-14, cx+28*s, cy-4*s-28*s-14, "Ø 56 mm", cx, cy-4*s-28*s-22)
c += cota(cx+62*s, cy-50*s, cx+62*s, cy+50*s, "100 mm", cx+62*s+10, cy+6, "start")
c += f'<line x1="{cx+50*s*0.6}" y1="{cy-50*s}" x2="{cx+64*s}" y2="{cy-50*s}" stroke="{COTA}" stroke-width="1" stroke-dasharray="3 3"/>'
c += f'<line x1="{cx+50*s*0.6}" y1="{cy+50*s}" x2="{cx+64*s}" y2="{cy+50*s}" stroke="{COTA}" stroke-width="1" stroke-dasharray="3 3"/>'
c += f'<text x="20" y="372" font-size="15" fill="{GRIS}" {FONT}>Gruix del DM: 3 mm · osques de 10 mm (vora), 15 mm (fons) i 8 mm de fondària</text>'
(OUT/"sa4_rajola_cotes.svg").write_text(svg(640,385,c,"Rajola del rusc amb cotes: 100 mm entre costats plans; el medalló ha de cabre en un cercle de 56 mm"),encoding="utf-8")

# 2 · medalló en capes: vista de dalt + vista de costat
c = f'<text x="150" y="34" text-anchor="middle" font-size="18" font-weight="700" fill="{TINTA}" {FONT}>Vista de dalt</text>'
c += f'<circle cx="150" cy="160" r="110" fill="{PLA}" stroke="{TINTA}" stroke-width="2.5"/>'
# abella: cos el·líptic + ales
c += f'<ellipse cx="150" cy="170" rx="52" ry="36" fill="{PLA2}" stroke="{TINTA}" stroke-width="2.5"/>'
c += f'<ellipse cx="128" cy="118" rx="28" ry="20" fill="#fff8dc" stroke="{TINTA}" stroke-width="2.5"/>'
c += f'<ellipse cx="172" cy="118" rx="28" ry="20" fill="#fff8dc" stroke="{TINTA}" stroke-width="2.5"/>'
for x in (135,155): c += f'<rect x="{x}" y="138" width="10" height="64" fill="{TINTA}"/>'
c += f'<circle cx="198" cy="170" r="5" fill="{TINTA}"/>'
c += cota(40,292,260,292,"Ø 56 mm",150,318)
# vista lateral
X0=330; Y=210; k=4  # px per mm alçada exagerada
c += f'<text x="480" y="34" text-anchor="middle" font-size="18" font-weight="700" fill="{TINTA}" {FONT}>Vista de costat</text>'
c += f'<rect x="{X0}" y="{Y-3*k*4}" width="300" height="{3*k*4}" fill="{PLA}" stroke="{TINTA}" stroke-width="2.5"/>'
c += f'<rect x="{X0+80}" y="{Y-5*k*4}" width="140" height="{2*k*4}" fill="{PLA2}" stroke="{TINTA}" stroke-width="2.5"/>'
c += f'<rect x="{X0+125}" y="{Y-6*k*4}" width="50" height="{1*k*4}" fill="{TINTA}" stroke="{TINTA}" stroke-width="2.5"/>'
for txt,yy in (("capa 1 · fons: 3 mm",Y-18),("capa 2 · motiu: +2 mm",Y-3*k*4-14),("capa 3 · detall: +1 mm",Y-5*k*4-10)):
    c += f'<text x="{X0+310}" y="{yy}" font-size="14" fill="{TINTA}" {FONT}>{txt}</text>'
c += f'<line x1="{X0-20}" y1="{Y}" x2="{X0+320}" y2="{Y}" stroke="{GRIS}" stroke-width="2"/>'
c += f'<text x="{X0}" y="{Y+26}" font-size="14" fill="{GRIS}" {FONT}>pla de treball (la peça s\'imprimeix així, sense suports)</text>'
c += f'<text x="{X0}" y="{Y+52}" font-size="14" fill="{GRIS}" {FONT}>alçades exagerades per veure-les</text>'
(OUT/"sa4_medallo_capes.svg").write_text(svg(800,330,c,"Medalló en capes: fons de 56 mm i 3 mm, motiu de +2 mm i detall de +1 mm; s'imprimeix pla i sense suports"),encoding="utf-8")

# 3 · pern: secció (medalló amb forat cec + pern imprès a part + rajola amb forat)
k=14; X=120; Y=120
c = f'<text x="20" y="34" font-size="18" font-weight="700" fill="{TINTA}" {FONT}>Secció: el pern uneix el medalló i la rajola</text>'
mid = X+15*k
# medalló (fons 3 mm) amb forat cec de 10 mm i 2 mm de fons al dors
c += (f'<path d="M{X},{Y} h{30*k} v{3*k} h{-(15*k-5*k)} v{-2*k} h{-10*k} v{2*k} h{-(15*k-5*k)} Z" '
      f'fill="{PLA}" stroke="{TINTA}" stroke-width="2.5"/>')
# rajola DM 3 mm sota, amb forat 10 al centre
c += f'<rect x="{X-60}" y="{Y+3*k}" width="{mid-5*k-(X-60)}" height="{3*k}" fill="{DM}" stroke="{TINTA}" stroke-width="2.5"/>'
c += f'<rect x="{mid+5*k}" y="{Y+3*k}" width="{X+30*k+60-(mid+5*k)}" height="{3*k}" fill="{DM}" stroke="{TINTA}" stroke-width="2.5"/>'
# pern 9,8 × 5 mm: 2 mm dins el medalló + 3 mm dins la rajola
c += f'<rect x="{mid-4.9*k}" y="{Y+1*k}" width="{9.8*k}" height="{5*k}" fill="{PLA2}" stroke="{TINTA}" stroke-width="2.5"/>'
c += f'<text x="{X}" y="{Y-10}" font-size="15" fill="{TINTA}" {FONT}>medalló (PLA), amb el relleu a dalt</text>'
c += f'<text x="{X-50}" y="{Y+4.9*k}" font-size="15" fill="{TINTA}" {FONT}>rajola (DM 3 mm)</text>'
c += f'<text x="{mid}" y="{Y+4*k}" text-anchor="middle" font-size="15" font-weight="700" fill="{TINTA}" {FONT}>pern</text>'
c += cota(mid-5.8*k, Y+1*k, mid-5.8*k, Y+3*k, "", mid, Y)
c += f'<text x="{mid-6.7*k}" y="{Y+2.4*k}" text-anchor="end" font-size="14" font-weight="700" fill="{COTA}" {FONT}>forat de 2 mm</text>'
c += cota(mid-5*k, Y+7*k, mid+5*k, Y+7*k, "forats: 10 mm (al medalló i a la rajola)", mid, Y+7*k+24)
c += cota(mid-4.9*k, Y+10.6*k, mid+4.9*k, Y+10.6*k, "pern: 9,8 mm? → prova-ho amb la mostra · 5 mm d’alt", mid, Y+10.6*k+24)
c += f'<text x="20" y="{Y+14.4*k}" font-size="15" fill="{GRIS}" {FONT}>El medalló i el pern s’imprimeixen per separat, tots dos plans i sense suports.</text>'
c += f'<text x="20" y="{Y+15.8*k}" font-size="15" fill="{GRIS}" {FONT}>El pern és una mica més prim que els forats: la diferència és la tolerància.</text>'
(OUT/"sa4_medallo_pern.svg").write_text(svg(760,Y+16.8*k,c,"Secció: el medalló té un forat de 10 mm i 2 mm de fons al dors; un pern de 9,8 × 5 mm imprès a part entra al medalló i al forat de la rajola"),encoding="utf-8")

# 3b · el connector entre dues rajoles (vista de dalt, s = 14 px/mm)
k=14; cx=380; cy=230
c = f'<text x="20" y="34" font-size="18" font-weight="700" fill="{TINTA}" {FONT}>El connector ajunta dues rajoles: cada meitat entra a una osca</text>'
# rajola esquerra i dreta, amb l'osca (10 a la vora, 15 al fons, 8 de fons)
def osca(sig):
    x0 = cx
    return (f'M{x0},{cy-12*k} L{x0},{cy-5*k} L{x0-sig*8*k},{cy-7.5*k} L{x0-sig*8*k},{cy+7.5*k} L{x0},{cy+5*k} '
            f'L{x0},{cy+12*k} L{x0-sig*20*k},{cy+12*k} L{x0-sig*20*k},{cy-12*k} Z')
c += f'<path d="{osca(1)}" fill="{DM}" stroke="{TINTA}" stroke-width="2.5"/>'
c += f'<path d="{osca(-1)}" fill="{DM}" stroke="{TINTA}" stroke-width="2.5" transform="translate(6,0)"/>'
c += f'<text x="{cx-19*k}" y="{cy-9*k}" font-size="15" fill="{TINTA}" {FONT}>la teva rajola</text>'
c += f'<text x="{cx+6+19*k}" y="{cy-9*k}" text-anchor="end" font-size="15" fill="{TINTA}" {FONT}>la del company</text>'
# connector 15 × 15, cintura 10 (centrat a la junta)
j = cx+3
c += (f'<path d="M{j-7.5*k},{cy-7.5*k} L{j},{cy-5*k} L{j+7.5*k},{cy-7.5*k} L{j+7.5*k},{cy+7.5*k} L{j},{cy+5*k} L{j-7.5*k},{cy+7.5*k} Z" '
      f'fill="{PLA}" stroke="{TINTA}" stroke-width="2.5" opacity=".95"/>')
c += f'<text x="{j}" y="{cy-1.5*k}" text-anchor="middle" font-size="16" font-weight="700" fill="{TINTA}" {FONT}>connector</text>'
c += cota(j-7.5*k, cy+9.5*k, j+7.5*k, cy+9.5*k, "llarg: 15 mm", j, cy+9.5*k+22)
c += cota(j+9*k, cy-7.5*k, j+9*k, cy+7.5*k, "", j, cy)
c += f'<text x="{j+9.5*k}" y="{cy-1.5*k}" font-size="16" font-weight="700" fill="{COTA}" {FONT}>extrem:</text>'
c += f'<text x="{j+9.5*k}" y="{cy}" font-size="16" font-weight="700" fill="{COTA}" {FONT}>15 mm</text>'
c += f'<line x1="{j}" y1="{cy-5*k}" x2="{j}" y2="{cy+5*k}" stroke="{COTA}" stroke-width="2" stroke-dasharray="4 3"/>'
c += f'<text x="{j}" y="{cy+2*k}" text-anchor="middle" font-size="15" font-weight="700" fill="{COTA}" {FONT}>cintura: 10 mm</text>'
c += f'<text x="20" y="{cy+15*k}" font-size="15" fill="{GRIS}" {FONT}>Gruix: 3 mm, com el DM. Es veu de dalt: és una peça plana.</text>'
(OUT/"sa4_connector.svg").write_text(svg(760,cy+16*k,c,"Vista de dalt: el connector de 15 mm de llarg, 15 mm als extrems i 10 mm a la cintura entra a les osques de dues rajoles"),encoding="utf-8")

# 4 · cos + forat = anella (Tinkercad)
c = f'<text x="20" y="34" font-size="18" font-weight="700" fill="{TINTA}" {FONT}>El truc de Tinkercad: cos + forat → Agrupa</text>'
def disc(x,y,rx,ry,h,fill,dash=False):
    d = ' stroke-dasharray="6 5"' if dash else ""
    return (f'<path d="M{x-rx},{y} v{-h} a{rx},{ry} 0 0 1 {2*rx},0 v{h} a{rx},{ry} 0 0 1 {-2*rx},0z" fill="{fill}" stroke="{TINTA}" stroke-width="2.5"{d}/>'
            f'<ellipse cx="{x}" cy="{y-h}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{TINTA}" stroke-width="2.5"{d}/>')
c += disc(130,170,90,30,28,PLA)
c += f'<text x="130" y="230" text-anchor="middle" font-size="16" fill="{TINTA}" {FONT}>cilindre Ø56 · 3 mm (cos)</text>'
c += f'<text x="255" y="150" font-size="34" fill="{TINTA}" {FONT}>+</text>'
c += disc(370,170,40,13,40,"#cfd8e3",True)
c += f'<text x="370" y="230" text-anchor="middle" font-size="16" fill="{TINTA}" {FONT}>cilindre «Buit» (forat)</text>'
c += f'<text x="455" y="150" font-size="34" fill="{TINTA}" {FONT}>→</text>'
c += disc(610,170,90,30,28,PLA)
c += f'<ellipse cx="610" cy="142" rx="36" ry="12" fill="#fff" stroke="{TINTA}" stroke-width="2.5"/>'
c += f'<text x="610" y="230" text-anchor="middle" font-size="16" fill="{TINTA}" {FONT}>Agrupa (Ctrl+G): el forat resta</text>'
(OUT/"sa4_cos_forat_agrupa.svg").write_text(svg(740,260,c,"Un cilindre sòlid més un cilindre buit, agrupats, donen una anella: el forat resta material"),encoding="utf-8")

# 5 · exemple resolt: rajola amb medalló abella (vista frontal)
s=2.6; cx,cy=300,200
c = f'<path d="{rajola_path(cx,cy,s)}" fill="{DM}" stroke="{TINTA}" stroke-width="2.5"/>'
mcx,mcy = cx, cy-4*s
c += f'<circle cx="{mcx}" cy="{mcy}" r="{27*s}" fill="{PLA}" stroke="{TINTA}" stroke-width="2.5"/>'
c += f'<ellipse cx="{mcx}" cy="{mcy+12}" rx="40" ry="28" fill="{PLA2}" stroke="{TINTA}" stroke-width="2.5"/>'
c += f'<ellipse cx="{mcx-20}" cy="{mcy-26}" rx="22" ry="15" fill="#fff8dc" stroke="{TINTA}" stroke-width="2.5"/>'
c += f'<ellipse cx="{mcx+20}" cy="{mcy-26}" rx="22" ry="15" fill="#fff8dc" stroke="{TINTA}" stroke-width="2.5"/>'
for x in (-10,6): c += f'<rect x="{mcx+x}" y="{mcy-12}" width="8" height="50" fill="{TINTA}"/>'
c += f'<circle cx="{mcx+28}" cy="{mcy+8}" r="4.5" fill="#fff" stroke="{TINTA}" stroke-width="2"/>'
c += f'<text x="{cx}" y="{cy+36*s}" text-anchor="middle" font-size="14" font-weight="700" fill="{TINTA}" {FONT}>LAIA</text>'
c += f'<text x="20" y="390" font-size="15" fill="{GRIS}" {FONT}>Medalló de 54 mm en 3 capes (3 + 2 + 1 mm) · 5 cossos + 1 forat · 9 g · 22 min</text>'
(OUT/"exemple_SA4_medallo.svg").write_text(svg(640,405,c,"Exemple resolt: rajola del rusc amb un medalló d'abella en tres capes al centre"),encoding="utf-8")
print("SVG creats")
