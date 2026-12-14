"""L'atles del 2n trimestre: el rusc com a plànol (format portat del curs de Robòtica).

Cada pràctica de SA4, SA5 i SA6 és una cel·la hexagonal d'un rusc dibuixat en estil «plànol
tècnic» (blau tinta, traç blanc, cotes grogues). Toca una cel·la per anar a la pràctica.
`build_web.py` hi posa el panell (plànol + índex de la SA) a totes les pàgines del T2.

Les dades de cada pràctica són aquí (CAPITOLS); el títol i la pregunta guia viuen al markdown:
    # Pràctica 3 · Cos + forat
    ❓ **La pregunta:** Com es treu material d'una peça 3D?
Per afegir una pràctica: crea el fitxer `Classes/SAx_…/Practica_N_….md` i afegeix-la aquí.
Spec: docs/superpowers/specs/2026-12-14-t2-rusc-passos-atles-design.md
"""
from __future__ import annotations

import html
import math
import re

SAS = (4, 5, 6)
CARPETA = {4: "SA4_Del_2D_al_3D", 5: "SA5_Modelatge_3D_funcional", 6: "SA6_Repte_disseny_3D"}
NOM_SA = {4: "El rusc agafa volum", 5: "Una peça per a tu", 6: "Dissenyem per a algú"}

# n (número al plànol) · sa · sessió · fitxer · etiqueta curta (dins la cel·la) · ⭐ fora de ruta
_DADES = [
    (4, "S1", "Practica_1_Mesura_el_rusc.md", "Mesura"),
    (4, "S1", "Practica_2_El_disc_de_56_mm.md", "Disc 56"),
    (4, "S2", "Practica_3_Cos_mes_forat.md", "Forat"),
    (4, "S2", "Practica_4_El_connector_del_rusc.md", "Connector"),
    (4, "S3", "Practica_5_El_meu_medallo.md", "Medalló"),
    (4, "S3", "Practica_6_Al_batch_i_al_rusc.md", "Al rusc"),
    (4, "⭐", "Practica_7_Peca_funcional_del_rusc.md", "⭐ Peça"),
    (5, "S1", "Practica_1_Tria_objecte_i_mesura.md", "Objecte"),
    (5, "S1", "Practica_2_La_versio_1.md", "v1"),
    (5, "S1", "Practica_3_Revisio_i_versio_2.md", "v2"),
    (5, "S2", "Practica_4_La_tira_de_tolerancies.md", "Tira"),
    (5, "S2", "Practica_5_Lamina_dins_els_limits.md", "Laminat"),
    (5, "S2", "Practica_6_A_la_cua.md", "Cua"),
    (5, "S3", "Practica_7_Fitxa_tecnica_i_errors.md", "Errors"),
    (5, "S4", "Practica_8_Postproces_i_prova.md", "Prova"),
    (6, "S1", "Practica_1_Tria_repte_i_usuari.md", "Usuari"),
    (6, "S1", "Practica_2_Requisits_amb_numeros.md", "Requisits"),
    (6, "S1", "Practica_3_Peces_contracte_i_mecanisme.md", "Contracte"),
    (6, "S2", "Practica_4_La_proveta.md", "Proveta"),
    (6, "S2", "Practica_5_La_meva_peca_v1_v2.md", "La meva"),
    (6, "S3", "Practica_6_Imprimim_en_equip.md", "Impressió"),
    (6, "S4", "Practica_7_Integra_i_prova_amb_usuari.md", "Integra"),
    (6, "S5", "Practica_8_Millora_i_Fira.md", "Fira"),
]
CAPITOLS: list[dict] = [
    dict(n=i + 1, sa=sa, ses=ses, src=f"Classes/{CARPETA[sa]}/{f}", curt=curt)
    for i, (sa, ses, f, curt) in enumerate(_DADES)
]

_PREGUNTA_RE = re.compile(r"^❓\s*\*\*La pregunta:\*\*\s*(.+?)\s*$", re.M)
_TITOL_RE = re.compile(r"^#\s+(?:Pràctica\s+\d+\s*·\s*)?(.+?)\s*$", re.M)


def pregunta(md_text: str) -> str | None:
    m = _PREGUNTA_RE.search(md_text)
    return m.group(1) if m else None


def nom(md_text: str) -> str:
    m = _TITOL_RE.search(md_text)
    return m.group(1) if m else ""


def capitol_de(rel_md: str) -> dict | None:
    return next((c for c in CAPITOLS if c["src"] == rel_md), None)


def num_local(c: dict) -> int:
    return [x["n"] for x in CAPITOLS if x["sa"] == c["sa"]].index(c["n"]) + 1


# --- el dibuix: un rusc de cel·les (costat pla a dalt) per SA, en columnes decalades ---------
R = 44                      # radi de la cel·la (px del viewBox)
H = R * math.sqrt(3)        # alçada de la cel·la (entre costats plans)
PAS_X = 1.5 * R             # distància entre columnes
X0, Y0, BUIT = 100, 140, 40  # primera cel·la i separació entre SA


def _posicions() -> dict[int, tuple[float, float]]:
    """Centre de cada cel·la: dues per columna (dalt, baix); les columnes senars baixen mitja cel·la."""
    pos, x, col_global = {}, X0, 0
    for sa in SAS:
        caps = [c for c in CAPITOLS if c["sa"] == sa]
        for k, c in enumerate(caps):
            col, fila = divmod(k, 2)
            cx = x + col * PAS_X
            cy = Y0 + fila * H + (H / 2 if (col_global + col) % 2 else 0)
            pos[c["n"]] = (cx, cy)
        ncol = math.ceil(len(caps) / 2)
        col_global += ncol
        x += ncol * PAS_X + BUIT
    return pos


POS = _posicions()


def _hex(cx: float, cy: float, r: float) -> str:
    return " ".join(f"{cx + r * math.cos(math.radians(60 * k)):.1f},{cy + r * math.sin(math.radians(60 * k)):.1f}"
                    for k in range(6))


def _cota(n: int) -> str:
    """Cotes reals de la rajola sobre la primera cel·la: 100 mm entre costats i Ø56."""
    cx, cy = POS[n]
    x = cx - R - 16
    return (f'<g class="cota"><line x1="{x}" y1="{cy - H / 2:.1f}" x2="{x}" y2="{cy + H / 2:.1f}"/>'
            f'<line x1="{x - 5}" y1="{cy - H / 2:.1f}" x2="{x + 5}" y2="{cy - H / 2:.1f}"/>'
            f'<line x1="{x - 5}" y1="{cy + H / 2:.1f}" x2="{x + 5}" y2="{cy + H / 2:.1f}"/>'
            f'<text x="{x - 6}" y="{cy + 4:.1f}" text-anchor="end">100</text></g>')


def mapa_svg(href: callable, *, actiu: int | None = None, sa: int | None = None) -> str:
    """El plànol del rusc. `href(src_md)` dona l'enllaç relatiu a una pràctica (o None)."""
    cel, titols = [], []
    for s in SAS:
        caps = [c for c in CAPITOLS if c["sa"] == s]
        xs = [POS[c["n"]][0] for c in caps]
        mig = (min(xs) + max(xs)) / 2
        classe = "sa-titol" + (" actual" if s == sa else "")
        titols.append(f'<text x="{mig:.1f}" y="{Y0 - H / 2 - 30:.1f}" text-anchor="middle" class="{classe}">'
                      f'SA{s} · {html.escape(NOM_SA[s].upper())}</text>')
    for c in CAPITOLS:
        cx, cy = POS[c["n"]]
        if sa is None:
            classe = "cel"
        else:
            classe = "cel sa-actual" if c["sa"] == sa else "cel altra-sa"
        if c["ses"] == "⭐":
            classe += " estrella"
        aqui = ""
        if c["n"] == actiu:
            aqui = (f'<polygon points="{_hex(cx, cy, R + 7)}" class="ets-aqui"/>'
                    f'<text x="{cx:.1f}" y="{cy - H / 2 - 12:.1f}" text-anchor="middle" class="ets-aqui-t">ETS AQUÍ</text>')
        etiqueta = f'{c["n"]}. {c["curt"]} (SA{c["sa"]} · {c["ses"]})'
        dins = (f'<title>{html.escape(etiqueta)}</title>'
                f'<polygon points="{_hex(cx, cy, R)}" class="vora"/>'
                f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R * 0.5:.1f}" class="guia"/>'
                f'<text x="{cx:.1f}" y="{cy + 2:.1f}" text-anchor="middle" class="num">{c["n"]}</text>'
                f'<text x="{cx:.1f}" y="{cy + 22:.1f}" text-anchor="middle" class="curt">{html.escape(c["curt"])}</text>')
        h = href(c["src"])
        if h:
            cel.append(f'<a href="{h}" class="{classe}" aria-label="{html.escape(etiqueta)}">{dins}</a>{aqui}')
        else:
            cel.append(f'<g class="{classe}">{dins}</g>{aqui}')
    # connectors en corbatí entre cel·les veïnes de la mateixa SA (com al rusc de veritat)
    corb = []
    for a in CAPITOLS:
        for b in CAPITOLS:
            if a["n"] < b["n"] and a["sa"] == b["sa"]:
                (x0, y0), (x1, y1) = POS[a["n"]], POS[b["n"]]
                if abs(math.hypot(x1 - x0, y1 - y0) - H) < 1:
                    ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
                    corb.append(f'<path transform="translate({(x0 + x1) / 2:.1f},{(y0 + y1) / 2:.1f}) rotate({ang:.0f})" '
                                f'd="M-7,-6 L0,-4 L7,-6 L7,6 L0,4 L-7,6 Z" class="corbati"/>')
    ample = max(x for x, _ in POS.values()) + R + 30
    alt = Y0 + 2 * H + 30
    return (f'<figure class="planol"><svg viewBox="0 0 {ample:.0f} {alt:.0f}" role="img" '
            f'aria-label="Plànol del rusc del 2n trimestre: cada cel·la numerada és una pràctica" '
            f'font-family="Cascadia Code, Consolas, monospace" font-size="13">'
            f'<text x="16" y="28" class="titol-planol">EL RUSC · PLÀNOL DEL 2N TRIMESTRE</text>'
            f'{"".join(titols)}{_cota(1)}{"".join(corb)}{"".join(cel)}</svg>'
            f'<figcaption>{"Ressaltades, les pràctiques de la SA" + str(sa) + ". " if sa else ""}'
            f'Cada cel·la és una pràctica: toca-la per anar-hi. ⭐ = fora de la ruta.</figcaption></figure>')


def panell_html(*, cap_pas: str, cap_q: str, mapa: str, pestanyes: list[tuple[str, str, bool]],
                blocs: list[tuple[str, list[tuple[str, str, bool]], bool]], caixeti: tuple[str, str],
                practica: bool) -> str:
    """El panell de l'esquerra: capçalera, plànol, pestanyes SA4·SA5·SA6, índex i caixetí.
    pestanyes: (href, text, actual) · blocs: (títol, [(href, text, actual)], obert)."""
    cur_t, cur_p = ' aria-current="true"', ' aria-current="page"'
    pest = "".join(f'<a href="{h}"{cur_t if act else ""}>{html.escape(t)}</a>'
                   for h, t, act in pestanyes)
    bl = []
    for titol, items, obert in blocs:
        if not items:
            continue
        lis = "".join(f'<li><a href="{h}"{cur_p if act else ""}>{html.escape(t)}</a></li>'
                      for h, t, act in items)
        bl.append(f'<details class="atles-bloc"{" open" if obert else ""}><summary>{titol}</summary><ul>{lis}</ul></details>')
    return (f'<aside class="escenari" aria-label="Plànol del trimestre i índex de la SA"'
            f'{" data-practica" if practica else ""}>'
            f'<div class="esc-cap"><span class="esc-pas">{html.escape(cap_pas)}</span>'
            f'<span class="esc-q">{html.escape(cap_q)}</span></div>'
            f'<div class="esc-vista">{mapa}</div>'
            f'<nav class="atles-index" aria-label="Índex de la SA"><div class="atles-pestanyes">{pest}</div>{"".join(bl)}</nav>'
            f'<div class="caixeti"><span>Plànol</span><span class="esc-tit">{html.escape(caixeti[0])}</span>'
            f'<span>Full</span><span class="esc-full">{html.escape(caixeti[1])}</span></div></aside>')
