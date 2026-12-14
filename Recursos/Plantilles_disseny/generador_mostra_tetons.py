#!/usr/bin/env python3
"""
Mostra de perns per al medalló 3D de la SA4 (Aula Maker) — fitxer STL per a Bambu Studio.

La rajola llisa amb forat (rajola_llisa_forat10_SA4.dxf) té un forat de 10 mm tallat a làser.
Quin pern hi entra «just»? Depèn del kerf del làser i de la impressora: per això es prova.

La mostra és una placa de 64 × 16 × 2 mm amb 4 cilindres de 9,4 / 9,6 / 9,8 / 10,0 mm de diàmetre
(3 mm d'alt, com el gruix del DM). Al costat de cada cilindre hi ha 1, 2, 3 o 4 punts en relleu per
saber quin és: 1 punt = 9,4 mm … 4 punts = 10,0 mm.

És l'equivalent en 3D de la mostra de connectors de la SA3 (gran idea 1: el material mana).

ÚS:
    python generador_mostra_tetons.py                       → mostra_tetons_SA4.stl
    python generador_mostra_tetons.py --diametres 9.5 9.7 9.9 --salida altra.stl
"""
import argparse
import math

PLACA = (64.0, 16.0, 2.0)     # llarg, ample, gruix (mm)
ALT_TETO = 3.0                # gruix del DM de la rajola
COSTATS = 64                  # polígon del cilindre


def caixa(x0, y0, z0, x1, y1, z1):
    v = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
         (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]
    cares = [(0, 2, 1), (0, 3, 2), (4, 5, 6), (4, 6, 7), (0, 1, 5), (0, 5, 4),
             (1, 2, 6), (1, 6, 5), (2, 3, 7), (2, 7, 6), (3, 0, 4), (3, 4, 7)]
    return [(v[a], v[b], v[c]) for a, b, c in cares]


def cilindre(cx, cy, z0, z1, d):
    r = d / 2
    pts = [(cx + r * math.cos(2 * math.pi * k / COSTATS), cy + r * math.sin(2 * math.pi * k / COSTATS))
           for k in range(COSTATS)]
    tri = []
    for k in range(COSTATS):
        (xa, ya), (xb, yb) = pts[k], pts[(k + 1) % COSTATS]
        tri.append(((cx, cy, z0), (xb, yb, z0), (xa, ya, z0)))          # base
        tri.append(((cx, cy, z1), (xa, ya, z1), (xb, yb, z1)))          # tapa
        tri.append(((xa, ya, z0), (xb, yb, z0), (xb, yb, z1)))          # paret
        tri.append(((xa, ya, z0), (xb, yb, z1), (xa, ya, z1)))
    return tri


def normal(t):
    (ax, ay, az), (bx, by, bz), (cx, cy, cz) = t
    ux, uy, uz = bx - ax, by - ay, bz - az
    vx, vy, vz = cx - ax, cy - ay, cz - az
    nx, ny, nz = uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx
    m = math.sqrt(nx * nx + ny * ny + nz * nz) or 1
    return nx / m, ny / m, nz / m


def stl(triangles, nom="mostra_tetons_SA4"):
    l = [f"solid {nom}"]
    for t in triangles:
        n = normal(t)
        l.append(f"  facet normal {n[0]:.5f} {n[1]:.5f} {n[2]:.5f}")
        l.append("    outer loop")
        l += [f"      vertex {x:.4f} {y:.4f} {z:.4f}" for x, y, z in t]
        l.append("    endloop")
        l.append("  endfacet")
    l.append(f"endsolid {nom}")
    return "\n".join(l) + "\n"


def mostra(diametres):
    llarg, ample, gruix = PLACA
    tri = caixa(0, 0, 0, llarg, ample, gruix)
    pas = llarg / len(diametres)
    for i, d in enumerate(diametres):
        cx = pas * (i + 0.5)
        tri += cilindre(cx, ample / 2 + 1.5, gruix, gruix + ALT_TETO, d)
        # i + 1 punts en relleu a la vora de baix: l'etiqueta del cilindre
        for j in range(i + 1):
            px = cx - (i * 2.4) / 2 + j * 2.4
            tri += caixa(px - 0.7, 0.8, gruix, px + 0.7, 2.2, gruix + 0.6)
    return tri


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--diametres", type=float, nargs="+", default=[9.4, 9.6, 9.8, 10.0])
    ap.add_argument("--salida", default="mostra_tetons_SA4.stl")
    a = ap.parse_args()
    with open(a.salida, "w", encoding="ascii") as fh:
        fh.write(stl(mostra(a.diametres)))
    print(f"Creat: {a.salida}  (tetons de {', '.join(f'{d:g}' for d in a.diametres)} mm)")


if __name__ == "__main__":
    main()
