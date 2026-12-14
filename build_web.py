#!/usr/bin/env python3
"""Generador de la web estàtica de l'Aula Maker.

Converteix tots els .md del repositori a HTML dins de `web/`, amb una plantilla
compartida, enllaços interns reescrits (també les referències en `codi`) i
portades per a docents i alumnat.

Ús:  python build_web.py     (regenera web/ sencera)
Requereix: pip install markdown
"""

import html
import re
import shutil
import unicodedata
from datetime import date
from pathlib import Path

import markdown

import atles_t2

ROOT = Path(__file__).parent
OUT = ROOT / "web"

REPO_URL = "https://github.com/tomeu-cd100/maker-1ESO-2627"

MESOS_CA = ["gener", "febrer", "març", "abril", "maig", "juny", "juliol",
            "agost", "setembre", "octubre", "novembre", "desembre"]


def data_generacio() -> str:
    avui = date.today()
    return f"{avui.day} de {MESOS_CA[avui.month - 1]} de {avui.year}"

SECTIONS = [
    "Programació didàctica",
    "Classes",
    "Avaluació",
    "Normativa",
    "Reptes",
    "Simulacions",
    "Memòria de treball",
    "Recursos",
]

SECTION_ICONS = {
    "Programació didàctica": "📚",
    "Classes": "🧩",
    "Avaluació": "📊",
    "Normativa": "🛡️",
    "Reptes": "🏅",
    "Simulacions": "💻",
    "Memòria de treball": "🗂️",
    "Recursos": "🧰",
}

SA_CARDS = [
    ("SA0", "Punt de partida", "setm. 1", "📍 Benvinguda, seguretat i avaluació 0", "SA0_Punt_de_partida"),
    ("SA1", "Benvinguts a l'Aula Maker", "1r trim.", "🔑 Clauer gravat a làser", "SA1_Benvinguts_Aula_Maker"),
    ("SA2", "Dissenyem en 2D", "1r trim.", "📐 Marcapàgines o etiqueta", "SA2_Dissenyem_en_2D"),
    ("SA3", "Projecte làser: la meva identitat", "1r trim. ⭐", "🐝 La meva rajola al rusc de la classe", "SA3_Projecte_laser_identitat"),
    ("SA4", "Del 2D al 3D", "2n trim.", "🐝 Medalló 3D per al rusc", "SA4_Del_2D_al_3D"),
    ("SA5", "Modelatge 3D funcional", "2n trim.", "🔧 Un objecte per a tu, amb encaix", "SA5_Modelatge_3D_funcional"),
    ("SA6", "Repte de disseny 3D", "2n trim. ⭐", "🤝 Solució amb mecanisme per a un usuari real", "SA6_Repte_disseny_3D"),
    ("SA7", "Captura el món en 360", "3r trim.", "🌐 Tour virtual del centre", "SA7_Captura_360"),
    ("SA8", "Explorem la Realitat Virtual", "3r trim.", "🥽 Escena VR interactiva", "SA8_Explorem_la_VR"),
    ("SA9", "Projecte final Aula Maker", "3r trim. ⭐", "🎪 Estand a la Fira Aula Maker", "SA9_Projecte_final"),
]

def trim_num(trim: str) -> int:
    """1/2/3 segons el trimestre de la SA; 0 si no n'és cap (SA0)."""
    if trim.startswith("1r"):
        return 1
    if trim.startswith("2n"):
        return 2
    if trim.startswith("3r"):
        return 3
    return 0


# imprimibles (a web_assets/impressos/) que toca mostrar a la pàgina de cada SA
SA_PRINTABLES = {
    "SA0_Punt_de_partida": [
        ("avaluacio_inicial.html", "📝 Avaluació 0 (full de l'alumnat)"),
        ("passaport.html", "🛠️ Passaport maker"),
    ],
    "SA1_Benvinguts_Aula_Maker": [
        ("clauer_paper_SA1.html", "🔑 El clauer en paper (full de disseny)"),
    ],
    "SA2_Dissenyem_en_2D": [
        ("marcapagines_paper_SA2.html", "📑 El marcapàgines en paper (full de disseny)"),
    ],
    "SA3_Projecte_laser_identitat": [
        ("rajola_paper_SA3.html", "🐝 Quadern de la rajola (4 pàgines, rajola a mida real)"),
        ("banc_motius_paper_SA3.html", "💡 Banc de motius (un per taula)"),
        ("targetes_rusc_SA3.html", "🏷️ Targetes del rusc per a la Fira"),
        ("adorns_nadal_paper_SA3b.html", "🎄 SA3b · El meu adorn de Nadal (mini-repte)"),
    ],
}

ALUMNAT_LINKS = [
    ("📅", "El curs, dia a dia", "00_Diari_de_classe_alumnat.md", "Una targeta per setmana: què farem i què no pots oblidar"),
    ("📖", "Vocabulari bàsic del curs", "Classes/SA0_Punt_de_partida/Vocabulari_basic.md", "Totes les paraules maker, explicades curt i clar"),
    ("📔", "El diari de taller", "Avaluació/Diari_de_taller.md", "La teva llibreta maker: una entrada per sessió"),
    ("🧯", "Primers auxilis maker", "Recursos/Primers_auxilis_maker.md", "Alguna cosa no funciona? Desencalla't sol/a amb aquesta guia"),
    ("🚦", "Semàfor de fabricació", "Recursos/Semafor_maker.md", "Les 3 comprovacions abans d'enviar res a una màquina"),
    ("🔍", "Com m'avaluaran?", "Avaluació/Avaluacio_explicada_alumnat.md", "Tot el sistema d'avaluació explicat en una pàgina"),
    ("🌱", "Rúbrica amigable", "Avaluació/Rubrica_alumnat_amigable.md", "Els nivells 🌱🙂💪🌟 en primera persona"),
    ("🛠️", "Passaport maker", "Reptes/Passaport_maker.md", "Carnets, insígnies i segells: tot el joc en un paper"),
    ("🏅", "Reptes express", "Reptes/Index_reptes.md", "Reptes curts 2D, 3D i immersius amb insígnies"),
    ("🚀", "El meu objecte del curs", "Reptes/Projecte_personal.md", "El projecte personal que creix tot l'any"),
    ("🛡️", "Normes de seguretat", "Normativa/Normes_seguretat_taller.md", "Lectura obligatòria abans de tocar màquines"),
    ("🥽", "Protocol d'ús de la VR", "Normativa/Protocol_us_VR.md", "Temps, higiene i seguretat amb les ulleres"),
    ("🧭", "Les 5 Grans Idees", "Programació didàctica/Grans_idees_maker.md", "El que quedarà quan oblidis els menús d'Inkscape"),
    ("🏛️", "El Museu dels Errors", "Programació didàctica/Museu_dels_errors.md", "Aquí els errors valen punts si n'aprenem"),
]

# ALUMNAT_SPACE es calcula més avall, un cop existeix PATH_MAP (necessita conèixer
# totes les fitxes reals). Es declara aquí com a marcador de disseny; el valor
# real s'assigna a build_alumnat_space(), cridada després de construir PATH_MAP.
ALUMNAT_SPACE: set[str] = set()

# ALUMNAT_TARGETS es calcula dins build_doc_pages() (necessita PATH_MAP complet
# i els slugs dels hubs de SA): out-paths (relatius a web/) que tenen còpia física
# dins alumnat/, per redirigir-hi els enllaços quan space="alumnat".
ALUMNAT_TARGETS: set[str] = set()


def is_practica(rel: str) -> bool:
    """Pràctica en format «passos autònoms»: Classes/SAx_…/Practica_N_….md"""
    return rel.startswith("Classes/") and rel.rsplit("/", 1)[-1].startswith("Practica_")


def build_alumnat_space() -> None:
    """Omple ALUMNAT_SPACE: totes les Fitxa_alumnat.md + tots els ALUMNAT_LINKS."""
    ALUMNAT_SPACE.clear()
    for rel in PATH_MAP:
        if "%20" in rel:
            continue
        if rel.rsplit("/", 1)[-1] == "Fitxa_alumnat.md" or is_practica(rel):
            ALUMNAT_SPACE.add(rel)
    for _icon, _title, rel, _desc in ALUMNAT_LINKS:
        ALUMNAT_SPACE.add(rel)
    for extra in ("Reptes/Reptes_3D.md", "Reptes/Reptes_express_2D.md",
                  "Reptes/Reptes_immersius_360_VR.md", "Normativa/Carnet_de_maquina.md"):
        ALUMNAT_SPACE.add(extra)


DOCENT_DESTACATS = [
    ("🚀", "Guia d'inici docent", "00_Guia_inici_docent.md", "Per on començar: la posada en marxa completa"),
    ("🗺️", "Guió del curs, sessió a sessió", "00_Guio_del_curs_docent.md", "Les 35 setmanes: què preparar, què fer i què registrar"),
    ("📅", "Diari de classe, dia a dia", "00_Diari_de_classe_docent.md", "Cada sessió al detall: minutatge, estacions, checklist i punt crític"),
    ("👥", "Guia del co-docent", "00_Guia_inici_codocent.md", "Una pàgina per al company de desdoblament"),
    ("🤝", "Codocència i desdoblament", "Programació didàctica/Codocencia_desdoblament.md", "Rotació, estacions i repartiment d'avaluació"),
    ("⏱️", "Gestió del temps-màquina", "Programació didàctica/Gestio_temps_maquina_fabricacio.md", "Batch, cua, paral·lel: el coll d'ampolla resolt"),
    ("🗓️", "Temporització anual", "Programació didàctica/Temporitzacio_anual.md", "Setmana a setmana, amb contingències"),
    ("📊", "Criteris i qualificació", "Avaluació/Criteris_i_qualificacio.md", "El mapa operatiu de l'avaluació"),
]

MD = markdown.Markdown(extensions=["tables", "sane_lists", "fenced_code", "md_in_html"])


def slugify(name: str) -> str:
    """converteix «Programació didàctica» en «programacio-didactica»"""
    base = unicodedata.normalize("NFKD", name)
    base = "".join(c for c in base if not unicodedata.combining(c))
    base = base.lower().replace(" ", "-")
    base = re.sub(r"[^a-z0-9._/-]", "", base)
    return base


def collect_md_files():
    files = []
    for p in sorted(ROOT.glob("*.md")):
        files.append(p)
    for section in SECTIONS:
        d = ROOT / section
        if d.is_dir():
            files.extend(sorted(d.rglob("*.md")))
    return files


def out_path_for(md_path: Path) -> str:
    rel = md_path.relative_to(ROOT)
    return slugify(str(rel.with_suffix(".html")).replace("\\", "/"))


def page_title(md_text: str, fallback: str) -> str:
    for line in md_text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


# ── mapes globals ──────────────────────────────────────────────────────────
MD_FILES = collect_md_files()
PATH_MAP = {}  # «Avaluació/Diari_de_taller.md» (tal com s'escriu als docs) → html
for p in MD_FILES:
    rel = str(p.relative_to(ROOT)).replace("\\", "/")
    PATH_MAP[rel] = out_path_for(p)
    PATH_MAP[rel.replace(" ", "%20")] = out_path_for(p)
NAME_MAP = {}  # nom sol («Diari_de_taller.md») → llista de rutes
for rel in list(PATH_MAP):
    if "%20" in rel:
        continue
    NAME_MAP.setdefault(rel.rsplit("/", 1)[-1], []).append(rel)

# La ruta d'una SA en «passos autònoms» (Ruta_alumnat.md) no és una pàgina a part: és la
# portada (hub) de la SA. Els enllaços a la ruta van, doncs, al hub.
RUTES = {}  # carpeta de SA → rel del .md de la ruta
for _rel in list(PATH_MAP):
    if _rel.endswith("/Ruta_alumnat.md") and _rel.startswith("Classes/"):
        _folder = _rel.split("/")[1]
        RUTES[_folder] = _rel
        PATH_MAP[_rel] = f"classes/{slugify(_folder)}/index.html"
        PATH_MAP[_rel.replace(" ", "%20")] = PATH_MAP[_rel]

FOLDER_MAP = {f"{s}/": slugify(s) + "/index.html" for s in SECTIONS}
FOLDER_MAP.update({f"{s.replace(' ', '%20')}/": v for s, v in
                   [(s, slugify(s) + "/index.html") for s in SECTIONS]})
FOLDER_MAP["web/"] = "index.html"  # el README enllaça la web des de dins la web


def resolve_ref(ref: str, current_rel_dir: str) -> str | None:
    """Torna la ruta html (des de l'arrel de web/) d'una referència .md, o None."""
    ref = ref.strip().lstrip("./")
    if ref in PATH_MAP:
        return PATH_MAP[ref]
    if current_rel_dir:
        candidate = f"{current_rel_dir}/{ref}"
        if candidate in PATH_MAP:
            return PATH_MAP[candidate]
    name = ref.rsplit("/", 1)[-1]
    hits = NAME_MAP.get(name, [])
    if len(hits) == 1:
        return PATH_MAP[hits[0]]
    # noms repetits (Fitxa_alumnat.md…): prioritza la carpeta actual
    for h in hits:
        if current_rel_dir and h.startswith(current_rel_dir + "/"):
            return PATH_MAP[h]
    return None


def rel_prefix(out_rel: str) -> str:
    depth = out_rel.count("/")
    return "../" * depth


def rewrite_links(html_text: str, out_rel: str, current_rel_dir: str, space: str = "full") -> str:
    prefix = rel_prefix(out_rel)

    def maybe_alumnat(target: str) -> str:
        """Dins l'espai alumnat, redirigeix el target cap a la seva còpia alumnat/
        si hi pertany; si no hi pertany, cau a la vista completa (comportament acceptat)."""
        if space == "alumnat" and target in ALUMNAT_TARGETS and not target.startswith("alumnat/"):
            return f"alumnat/{target}"
        return target

    # 1) enllaços markdown reals cap a .md o carpetes
    def fix_href(m):
        href = m.group(1)
        if href.startswith(("http://", "https://", "mailto:", "#")):
            return m.group(0)
        target = None
        if href.rstrip("/") + "/" in FOLDER_MAP or href in FOLDER_MAP:
            target = FOLDER_MAP.get(href, FOLDER_MAP.get(href.rstrip("/") + "/"))
        elif href.endswith(".md"):
            target = resolve_ref(href.replace("%20", " "), current_rel_dir)
        elif href.endswith((".svg", ".py")):
            asset = href.replace("%20", " ")
            cand = asset if (ROOT / asset).exists() else f"{current_rel_dir}/{asset}"
            if (ROOT / cand).exists():
                target = slugify(cand)
        elif href.endswith(".xlsx"):
            # les plantilles xlsx es copien a web/impressos/ amb el nom original
            target = "impressos/" + href.rsplit("/", 1)[-1]
        elif re.match(r"^(\.\./)+impressos/", href):
            # enllaços ja escrits com a relatius (`../../impressos/x.html`, pensats per a
            # classes/<SA>/…, depth 2): es normalitzen a arrel perquè el prefix
            # es calculi bé també des de la còpia alumnat/ (depth 3)
            target = "impressos/" + href.rsplit("/", 1)[-1]
        if target:
            return f'href="{prefix}{maybe_alumnat(target)}"'
        return m.group(0)

    html_text = re.sub(r'href="([^"]+)"', fix_href, html_text)

    # 2) referències dins de <code>…</code> (l'estil dominant del material)
    def fix_code(m):
        inner = m.group(1)
        clean = html.unescape(inner)
        base = re.split(r"\s*§", clean)[0].strip().rstrip("`").strip()
        target = None
        if base.endswith(".md"):
            target = resolve_ref(base, current_rel_dir)
        elif base in FOLDER_MAP:
            target = FOLDER_MAP[base]
        if target:
            return f'<a class="doclink" href="{prefix}{maybe_alumnat(target)}"><code>{inner}</code></a>'
        return m.group(0)

    html_text = re.sub(r"<code>([^<]+)</code>", fix_code, html_text)

    # 3) imatges: <img src="ruta/relativa/al/repo"> → còpia dins web/
    def fix_src(m):
        src = m.group(1)
        if src.startswith(("http://", "https://", "data:")):
            return m.group(0)
        asset = src.replace("%20", " ").lstrip("./")
        cand = asset if (ROOT / asset).exists() else f"{current_rel_dir}/{asset}"
        if (ROOT / cand).exists():
            return f'src="{prefix}{slugify(cand)}"'
        return m.group(0)

    html_text = re.sub(r'src="([^"]+)"', fix_src, html_text)
    return html_text


def checkboxify(html_text: str, page_key: str) -> str:
    counter = [0]

    def task_li(m: re.Match) -> str:
        tid = f"{page_key}_task_{counter[0]}"
        counter[0] += 1
        return (f'<li class="task-item"><label class="task-label">'
                f'<input type="checkbox" class="task-check" data-task-id="{tid}">'
                f'<span class="task-text">{m.group(1).strip()}</span></label></li>')

    html_text = re.sub(r"<li>\[ \](.*?)</li>", task_li, html_text)
    html_text = re.sub(r"<li>\[x\](.*?)</li>", r'<li class="task-item done">☑\1</li>',
                        html_text, flags=re.I)
    return html_text


def render_page(title: str, body: str, out_rel: str, crumb: list[tuple[str, str | None]],
                 space: str = "full", atles: str = "") -> str:
    prefix = rel_prefix(out_rel)
    # T2 (SA4-SA6): panell de plànol a l'esquerra (atles_t2.py, assets/atles.css i atles.js)
    atles_css = f'\n<link rel="stylesheet" href="{prefix}assets/atles.css">' if atles else ""
    atles_js = f'\n<script src="{prefix}assets/atles.js"></script>' if atles else ""
    body_class = ' class="atles amb-escenari"' if atles else ""
    main_class = "content amb-atles" if atles else "content"
    if atles:
        body = f'{atles}<div class="atles-cos">{body}</div>'
    crumb_html = " <span class=\"sep\">›</span> ".join(
        f'<a href="{prefix}{href}">{html.escape(text)}</a>' if href else f"<span>{html.escape(text)}</span>"
        for text, href in crumb
    )
    if space == "alumnat":
        brand_href = f"{prefix}alumnat/index.html"
        nav_links = (
            f'<a href="{prefix}alumnat/index.html">Inici</a>'
            f'<a href="{prefix}alumnat/cerca.html" title="Cerca">🔍</a>'
            f'<span class="sa-actual-chip"><a id="sa-actual-link" href="#" aria-label="SA actual">📍 <span id="sa-actual-label">…</span></a>'
            f'<a class="sa-canvia" href="{prefix}alumnat/index.html">🔁 Canviar de SA</a></span>'
        )
        space_script = f"""// xip "SA actual" (només a l'espai alumnat)
const saLbl=el('sa-actual-label'), saLink=el('sa-actual-link');
if(saLbl){{
  const cur=LS.getItem('sa_actual');
  if(cur){{const codi=LS.getItem('sa_actual_codi')||cur;saLbl.textContent=codi;saLink.href='{prefix}alumnat/classes/'+cur+'/index.html';}}
  else{{saLink.style.display='none';}}
}}
"""
    else:
        brand_href = f"{prefix}index.html"
        nav_links = (
            f'<a href="{prefix}index.html">Inici</a>'
            f'<a href="{prefix}sa.html">Les 9 SA</a>'
            f'<a href="{prefix}docent.html">Docent</a>'
            f'<a href="{prefix}alumnat/index.html">Alumnat</a>'
            f'<a href="{prefix}families.html">Famílies</a>'
            f'<a href="{prefix}cerca.html" title="Cerca">🔍</a>'
        )
        space_script = ""
    return f"""<!DOCTYPE html>
<html lang="ca">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} · Aula Maker 1r ESO</title>
<link rel="stylesheet" href="{prefix}assets/style.css">{atles_css}
<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>🛠️</text></svg>">
</head>
<body{body_class}>
<a class="skip" href="#contingut">Salta al contingut ↓</a>
<header class="site-header">
  <a class="brand" href="{brand_href}">🛠️ <strong>Aula Maker</strong> <span>1r ESO</span></a>
  <nav>
    {nav_links}
    <span class="a11y" role="group" aria-label="Ajustos de lectura">
      <button id="fmenys" title="Lletra més petita" aria-label="Lletra més petita">A−</button>
      <button id="fmes" title="Lletra més gran" aria-label="Lletra més gran">A+</button>
      <button id="espaiat" title="Lectura fàcil: més espai entre lletres i línies"
              aria-label="Lectura fàcil (més espaiat)" aria-pressed="false">Aa↔</button>
      <button id="llegir" title="Escolta aquesta pàgina en veu alta"
              aria-label="Escolta aquesta pàgina en veu alta">🔊</button>
      <button id="rellotge" title="Rellotge Maker (temporitzador de 50′)"
              aria-label="Obre el Rellotge Maker">⏱️ Rellotge</button>
      <a href="{prefix}impressos/Calendari_dia_a_dia.html" target="_blank" rel="noopener"
         title="Calendari dia a dia del curs (setmana, SA i tasques)"
         aria-label="Obre el Calendari dia a dia">🗓️ Calendari</a>
      <button id="theme" title="Canvia el tema" aria-label="Canvia el tema">🌗</button>
    </span>
  </nav>
</header>
<div class="clock-panel" id="clock-panel" role="dialog" aria-label="Rellotge Maker">
  <div class="clock-label">Torn d'estació (50′)</div>
  <div class="clock-time" id="clock-time">50:00</div>
  <div class="clock-actions">
    <button id="clock-start">▶️ Inicia</button>
    <button id="clock-reset">↺ 50′</button>
  </div>
</div>
<div class="crumb">{crumb_html}</div>
<main class="{main_class}" id="contingut" tabindex="-1">
{body}
</main>
<footer class="site-footer">
  <p>Aula Maker — Tomeu Riera, amb l'assistència de Claude Code · material sota
  <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.ca">CC BY-SA 4.0</a>.</p>
  <p><a href="{REPO_URL}">Repositori a GitHub</a> · web generada el {data_generacio()}.</p>
</footer>
<script>
const R=document.documentElement, LS=localStorage;
const el=id=>document.getElementById(id);
// tema
if(LS.getItem('theme'))R.dataset.theme=LS.getItem('theme');
el('theme').onclick=()=>{{R.dataset.theme=(R.dataset.theme==='dark')?'light':'dark';
LS.setItem('theme',R.dataset.theme);}};
// mida de lletra (0=normal, 1=gran, 2=molt gran)
let fs=+(LS.getItem('fs')||0);
const aplicaFs=()=>{{R.dataset.fs=fs;LS.setItem('fs',fs);}};aplicaFs();
el('fmes').onclick=()=>{{fs=Math.min(2,fs+1);aplicaFs();}};
el('fmenys').onclick=()=>{{fs=Math.max(0,fs-1);aplicaFs();}};
// lectura fàcil (espaiat ampli, columna estreta)
const esp=el('espaiat');
const aplicaEsp=v=>{{if(v)R.dataset.espaiat='1';else delete R.dataset.espaiat;
esp.setAttribute('aria-pressed',v?'true':'false');LS.setItem('espaiat',v?'1':'0');}};
aplicaEsp(LS.getItem('espaiat')==='1');
esp.onclick=()=>aplicaEsp(R.dataset.espaiat!=='1');
// escolta la pàgina (veu en català si n'hi ha)
const veu=el('llegir');
if(!('speechSynthesis' in window))veu.style.display='none';
else veu.onclick=()=>{{const s=speechSynthesis;
if(s.speaking){{s.cancel();veu.textContent='🔊';return;}}
const u=new SpeechSynthesisUtterance(document.querySelector('main').innerText);
u.lang='ca-ES';const v=s.getVoices().find(v=>v.lang&&v.lang.toLowerCase().startsWith('ca'));
if(v)u.voice=v;u.rate=.95;u.onend=()=>veu.textContent='🔊';
veu.textContent='⏹';s.speak(u);}};
// checklists persistents (localStorage)
document.querySelectorAll('.task-check').forEach(chk=>{{
const key='maker_chk_'+chk.dataset.taskId;
chk.checked=LS.getItem(key)==='true';
chk.closest('.task-item').classList.toggle('completed',chk.checked);
chk.addEventListener('change',()=>{{LS.setItem(key,chk.checked);
chk.closest('.task-item').classList.toggle('completed',chk.checked);}});
}});
// Rellotge Maker (temporitzador de torn, 50')
const cp=el('clock-panel'),ctime=el('clock-time'),cstart=el('clock-start'),
creset=el('clock-reset'),crell=el('rellotge'),DUR=50*60;
let clockTimer=null;
const fmt=s=>{{s=Math.max(0,s);return String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0');}};
const clockRender=()=>{{
const end=+LS.getItem('clock_end');
let remain=end?Math.round((end-Date.now())/1000):DUR;
if(remain<=0){{remain=0;clearInterval(clockTimer);clockTimer=null;LS.removeItem('clock_end');cstart.textContent='▶️ Inicia';}}
ctime.textContent=fmt(remain);
cp.classList.toggle('warn',remain>0&&remain<=600);
}};
crell.onclick=()=>cp.classList.toggle('open');
cstart.onclick=()=>{{
if(LS.getItem('clock_end')){{LS.removeItem('clock_end');clearInterval(clockTimer);clockTimer=null;
cstart.textContent='▶️ Inicia';return;}}
const m=/^(\\d+):(\\d+)$/.exec(ctime.textContent);
const remain=m?(+m[1])*60+(+m[2]):DUR;
LS.setItem('clock_end',Date.now()+remain*1000);
cstart.textContent='⏸ Pausa';
clockTimer=setInterval(clockRender,1000);
}};
creset.onclick=()=>{{clearInterval(clockTimer);clockTimer=null;LS.removeItem('clock_end');
cstart.textContent='▶️ Inicia';ctime.textContent='50:00';cp.classList.remove('warn');}};
if(LS.getItem('clock_end')){{cstart.textContent='⏸ Pausa';clockTimer=setInterval(clockRender,1000);clockRender();}}
{space_script}
</script>{atles_js}
</body>
</html>
"""


SEARCH_INDEX = []  # {t: títol, u: url, s: secció, x: text pla}


# ── navegació entre SA i hub per SA ────────────────────────────────────────
def sa_idx(folder: str):
    for i, c in enumerate(SA_CARDS):
        if c[4] == folder:
            return i
    return None


def sa_siblings(folder: str):
    """Pàgines d'una SA, ordenades: (etiqueta amb emoji, basename html, kind)."""
    order = {"practica": -1, "fitxa": 0, "doc": 1, "rubrica": 2, "exemple": 3, "extra": 5}
    out = []
    for p in MD_FILES:
        rel = str(p.relative_to(ROOT)).replace("\\", "/")
        if not rel.startswith(f"Classes/{folder}/"):
            continue
        fn = rel.rsplit("/", 1)[-1]
        if fn == "Ruta_alumnat.md":
            continue
        base = PATH_MAP[rel].rsplit("/", 1)[-1]
        if fn.startswith("Practica_"):
            lbl, kind = "🧩 " + page_title(p.read_text(encoding="utf-8"), fn[:-3]), "practica"
        elif fn.startswith("Fitxa"):
            lbl, kind = "✏️ Fitxa de l'alumnat", "fitxa"
        elif re.match(r"SA\d", fn):
            lbl, kind = "📖 La SA (docent)", "doc"
        elif fn.startswith("Rubrica"):
            lbl, kind = "📊 Rúbrica", "rubrica"
        elif fn.startswith("Exemple"):
            lbl, kind = "🌟 Exemple resolt", "exemple"
        elif fn.startswith("Dinamica"):
            lbl, kind = "🤝 Dinàmica de cohesió", "extra"
        elif fn.startswith("Material_gimcana"):
            lbl, kind = "🛡️ Gimcana de seguretat", "extra"
        elif fn.startswith("Vocabulari"):
            lbl, kind = "📖 Vocabulari bàsic", "extra"
        else:
            lbl, kind = "📄 " + fn[:-3].replace("_", " "), "extra"
        out.append((order[kind], lbl, base, kind))
    out.sort()
    return [(lbl, base, kind) for _o, lbl, base, kind in out]


# Seqüència lineal única del recorregut de l'alumne: dins de cada SA es passa pels seus passos
# (hub → fitxa → exemple → activitats) i només al final se salta a la SA següent. Les pàgines
# de referència del docent (la SA completa i la rúbrica) NO són passos de l'alumne.
_WALK_PRIO = {"hub": -1, "practica": -0.5, "fitxa": 0, "exemple": 1, "extra": 2}
SA_SEQUENCE = []            # [{folder, base, label, kind}] en ordre de recorregut (vista completa)
SEQ_INDEX = {}              # (folder, base) → posició a SA_SEQUENCE

# Recorregut mínim de l'alumnat: només hub i fitxa, sense exemple/rúbrica/doc.
_WALK_PRIO_ALUMNAT = {"hub": -1, "practica": -0.5, "fitxa": 0}
ALUMNAT_SEQUENCE = []
ALUMNAT_SEQ_INDEX = {}


def _build_sequence_generic(walk_prio: dict) -> list[dict]:
    seq = []
    for code, name, _trim, _product, folder in SA_CARDS:
        seq.append({"folder": folder, "base": "index.html", "kind": "hub",
                    "label": f"{code} · {html.escape(name)}"})
        sibs = [s for s in sa_siblings(folder) if s[2] in walk_prio]
        for lbl, base, kind in sorted(sibs, key=lambda s: walk_prio[s[2]]):
            seq.append({"folder": folder, "base": base, "kind": kind,
                        "label": f"{code} · {lbl}"})
    return seq


def build_sequence():
    SA_SEQUENCE.clear()
    SEQ_INDEX.clear()
    SA_SEQUENCE.extend(_build_sequence_generic(_WALK_PRIO))
    for i, e in enumerate(SA_SEQUENCE):
        SEQ_INDEX[(e["folder"], e["base"])] = i


def build_alumnat_sequence():
    ALUMNAT_SEQUENCE.clear()
    ALUMNAT_SEQ_INDEX.clear()
    ALUMNAT_SEQUENCE.extend(_build_sequence_generic(_WALK_PRIO_ALUMNAT))
    for i, e in enumerate(ALUMNAT_SEQUENCE):
        ALUMNAT_SEQ_INDEX[(e["folder"], e["base"])] = i


def step_nav(folder: str, base: str, sequence: list[dict] = None,
             seq_index: dict = None) -> str:
    """Pas anterior / següent del recorregut (SA_SEQUENCE per defecte; passa
    ALUMNAT_SEQUENCE/ALUMNAT_SEQ_INDEX per generar-lo dins l'espai alumnat."""
    if sequence is None:
        sequence = SA_SEQUENCE
    if seq_index is None:
        seq_index = SEQ_INDEX
    i = seq_index.get((folder, base))
    if i is None:
        return ""

    def rel_href(e):
        return e["base"] if e["folder"] == folder else f'../{slugify(e["folder"])}/{e["base"]}'

    prev = sequence[i - 1] if i > 0 else None
    nxt = sequence[i + 1] if i < len(sequence) - 1 else None
    if prev:
        left = (f'<a class="sa-prev" href="{rel_href(prev)}">'
                f'<small>← pas anterior</small><strong>{prev["label"]}</strong></a>')
    else:
        left = '<span class="sa-prev sa-dis"><small>← pas anterior</small><strong>—</strong></span>'
    if nxt:
        right = (f'<a class="sa-next" href="{rel_href(nxt)}">'
                 f'<small>pas següent →</small><strong>{nxt["label"]}</strong></a>')
    else:
        right = '<span class="sa-next sa-dis"><small>pas següent →</small><strong>fi del curs 🎉</strong></span>'
    return f'<nav class="sa-nav" aria-label="Pas anterior i següent">{left}{right}</nav>'


def sa_printables_html(folder: str, depth: int = 2) -> str:
    """`depth` és el nombre de nivells entre l'HTML de sortida i l'arrel de web/
    (2 a la vista completa: classes/<slug>/…; 3 a l'espai alumnat: alumnat/classes/<slug>/…)."""
    items = SA_PRINTABLES.get(folder, [])
    if not items:
        return ""
    up = "../" * depth
    links = " · ".join(f'<a href="{up}impressos/{f}">{lbl}</a>' for f, lbl in items)
    return (f'<div class="sa-print">🖨️ <strong>Per imprimir i repartir a l\'alumnat:</strong> '
            f'{links}</div>')


def sa_context_bar(folder: str, current_base: str, space: str = "full") -> str:
    """Peu discret de cada pàgina d'una SA: germanes + imprimibles + prev/next (a sota de tot)."""
    if space == "alumnat":
        return (f'{sa_printables_html(folder, depth=3)}'
                f'{step_nav(folder, current_base, sequence=ALUMNAT_SEQUENCE, seq_index=ALUMNAT_SEQ_INDEX)}')
    chips = [f'<a class="sa-hublink" href="index.html">⌂ Aquesta SA</a>']
    for lbl, base, _kind in sa_siblings(folder):
        if base == current_base:
            chips.append(f'<span class="sa-chip cur">{lbl}</span>')
        else:
            chips.append(f'<a class="sa-chip" href="{base}">{lbl}</a>')
    return (f'<div class="sa-sib">{"".join(chips)}</div>'
            f'{sa_printables_html(folder)}'
            f'{step_nav(folder, current_base)}')


# mini-reptes que no són SA completes (no tenen carpeta a Classes/), però han de tenir
# targeta a la graella just després de la SA on s'encaixen.
# (després_de, codi, nom, trim, producte, ruta docent, ruta alumnat — relatives a l'arrel web)
MINI_CARDS = [
    ("SA3", "SA3b", "Mini-repte de Nadal", "1r trim.", "🎄 Adorn de Nadal tallat a làser",
     "reptes/repte_nadal_adorns_sa3b.html", "impressos/adorns_nadal_paper_SA3b.html"),
]


def sa_cards(prefix: str, base: str = "classes/", alumnat: bool = False) -> str:
    """Graella de targetes de SA que porten al hub (compartida per portada i índex de Classes)."""
    def card_html(code, name, trim, product, href):
        return (f'<a class="card sa" data-trim="{trim_num(trim)}" href="{href}">'
                f'<div class="card-icon">{product.split()[0]}</div>'
                f'<div><h3>{code} · {html.escape(name)} <span class="badge badge-t{trim_num(trim)}">{trim}</span></h3>'
                f'<p>{html.escape(product.split(" ", 1)[1])}</p></div></a>')
    # des de l'espai alumnat (alumnat/index.html) l'arrel web és un nivell amunt
    root = prefix + ("../" if alumnat else "")
    out = []
    for code, name, trim, product, folder in SA_CARDS:
        out.append(card_html(code, name, trim, product, f"{prefix}{base}{slugify(folder)}/index.html"))
        for after, m_code, m_name, m_trim, m_product, docent, alum in MINI_CARDS:
            if after == code:
                out.append(card_html(m_code, m_name, m_trim, m_product, root + (alum if alumnat else docent)))
    return "\n".join(out)


# ── pràctiques en «passos autònoms» i atles del T2 (format portat de Robòtica) ──
_PAS_RE = re.compile(r'<h3>(Pas\s+(\d+)\s*·.*?)</h3>')
# una targeta de pas acaba al proper h2/h3 o al primer <details> (els plegats del final)
_FI_PAS_RE = re.compile(r'<h[23][\s>]|<details[\s>]')
_PARA_MARCA = (("✅", "comprova"), ("✍️", "apunta"), ("📔", "envia"))


def marca_passos(body: str) -> str:
    """Cada `### Pas N · …` passa a ser una targeta `<section class="pas">` (amb id `pas-N`)
    fins al proper h2/h3 o <details>; els paràgrafs ✅/✍️/📔 reben classe pròpia.
    Les pàgines sense cap `### Pas` no es toquen."""
    if not _PAS_RE.search(body):
        return body
    for emoji, classe in _PARA_MARCA:
        body = body.replace(f"<p>{emoji}", f'<p class="{classe}">{emoji}')
    out, pos = [], 0
    for m in _PAS_RE.finditer(body):
        if m.start() < pos:
            continue
        nxt = _FI_PAS_RE.search(body, m.end())
        end = nxt.start() if nxt else len(body)
        out.append(body[pos:m.start()])
        out.append(f'<section class="pas" id="pas-{m.group(2)}"><h3>{m.group(1)}</h3>'
                   + body[m.end():end] + "</section>")
        pos = end
    out.append(body[pos:])
    return "".join(out)


ATLES_FOLDERS = {atles_t2.CARPETA[n]: n for n in atles_t2.SAS}
_ATLES_TEXT = {}  # src → (nom, pregunta)


def _atles_text(src: str) -> tuple[str, str | None]:
    if src not in _ATLES_TEXT:
        f = ROOT / src
        t = f.read_text(encoding="utf-8") if f.exists() else ""
        _ATLES_TEXT[src] = (atles_t2.nom(t), atles_t2.pregunta(t))
    return _ATLES_TEXT[src]


def atles_panell(folder: str, rel: str | None, out_rel: str, title: str, space: str) -> str:
    """Panell de plànol de les pàgines de SA4-SA6. `rel`: el .md de la pàgina (None = hub)."""
    sa = ATLES_FOLDERS.get(folder)
    if sa is None:
        return ""
    prefix = rel_prefix(out_rel)
    alu = space == "alumnat"

    def to(target: str) -> str:
        if alu and target in ALUMNAT_TARGETS and not target.startswith("alumnat/"):
            target = "alumnat/" + target
        return prefix + target

    def href_src(src: str) -> str | None:
        return to(PATH_MAP[src]) if src in PATH_MAP else None

    cur = out_rel[len("alumnat/"):] if out_rel.startswith("alumnat/") else out_rel
    cap = atles_t2.capitol_de(rel) if rel else None
    pestanyes = [(to(f"classes/{slugify(atles_t2.CARPETA[n])}/index.html"), f"SA{n}", n == sa)
                 for n in atles_t2.SAS]
    hub = f"classes/{slugify(folder)}/index.html"
    ruta = [(to(hub), "Presentació i ruta", cur == hub)]
    for c in atles_t2.CAPITOLS:
        if c["sa"] != sa or c["src"] not in PATH_MAP:
            continue
        nom_c = _atles_text(c["src"])[0]
        etiq = f"⭐ {nom_c.lstrip('⭐ ')}" if c["ses"] == "⭐" else f"Pràctica {atles_t2.num_local(c)} · {nom_c}"
        ruta.append((href_src(c["src"]), etiq, PATH_MAP[c["src"]] == cur))
    material = []
    for fn, etiq in (("Fitxa_alumnat.md", "Fitxa (resum i checklist)"), ("Exemple_resolt.md", "Exemple resolt")):
        r = f"Classes/{folder}/{fn}"
        if r in PATH_MAP and (not alu or r in ALUMNAT_SPACE):
            material.append((href_src(r), etiq, PATH_MAP[r] == cur))
    if "Reptes/Reptes_3D.md" in PATH_MAP:
        material.append((href_src("Reptes/Reptes_3D.md"), "Reptes 3D", False))
    docent = []
    if not alu:
        for lbl, base, kind in sa_siblings(folder):
            if kind in ("doc", "rubrica"):
                o = f"classes/{slugify(folder)}/{base}"
                docent.append((to(o), lbl.split(" ", 1)[1], o == cur))
    blocs = [("🧭 Ruta", ruta, not cap), ("📚 Material", material, not cap)]
    if docent:
        blocs.append(("👩‍🏫 Docent", docent, False))
    if cap:
        nom_c, preg = _atles_text(cap["src"])
        etiq = "⭐ fora de la ruta" if cap["ses"] == "⭐" else f"Pràctica {atles_t2.num_local(cap)} · {cap['ses']}"
        cap_pas, cap_q = f"SA{sa} · {etiq}", preg or nom_c
    else:
        cap_pas, cap_q = f"SA{sa} · 2n trimestre", atles_t2.NOM_SA[sa]
    mapa = atles_t2.mapa_svg(href_src, actiu=cap["n"] if cap else None, sa=sa)
    return atles_t2.panell_html(cap_pas=cap_pas, cap_q=cap_q, mapa=mapa, pestanyes=pestanyes,
                                blocs=blocs, caixeti=(title.split("·")[0].strip()[:40], f"SA{sa}"),
                                practica=bool(cap))


def ruta_html(folder: str, out_rel: str, space: str) -> str:
    """El cos de la ruta (Ruta_alumnat.md) per posar-lo a la portada de la SA."""
    rel = RUTES.get(folder)
    if not rel:
        return ""
    MD.reset()
    body = MD.convert((ROOT / rel).read_text(encoding="utf-8"))
    body = rewrite_links(body, out_rel, rel.rsplit("/", 1)[0], space=space)
    body = re.sub(r"<h1>.*?</h1>", "", body, count=1, flags=re.S)
    body = body.replace("<h2>🧭 La teva ruta</h2>", '<h2 id="ruta">🧭 La teva ruta</h2>')
    body = body.replace("<h2>🏁 Entrega final</h2>", '<h2 id="entrega-final">🏁 Entrega final</h2>')
    return f'<div class="ruta-sa">{body}</div>'


def build_sa_hub_full(code, name, trim, product, folder):
    slug = slugify(folder)
    out_rel = f"classes/{slug}/index.html"
    sibs = sa_siblings(folder)
    fitxa = next((b for lbl, b, k in sibs if k == "fitxa"), None)
    primary = ""
    if fitxa:
        primary = (f'<a class="sa-primary" href="{fitxa}"><span class="sa-primary-ic">✏️</span>'
                   f'<span><strong>Fitxa de l\'alumnat</strong>'
                   f'<small>el full amb què treballes aquesta SA</small></span></a>')
    others = [(lbl, b, k) for lbl, b, k in sibs if k != "fitxa"]
    cards = "\n".join(
        f'<a class="card" href="{b}"><div class="card-icon">{lbl.split(" ", 1)[0]}</div>'
        f'<div><h3>{html.escape(lbl.split(" ", 1)[1])}</h3></div></a>'
        for lbl, b, k in others)
    ruta = ruta_html(folder, out_rel, "full")
    if ruta:
        primary = ""
    body = f"""
<h1>{code} · {html.escape(name)} <span class="badge badge-t{trim_num(trim)}">{trim}</span></h1>
<p class="product">{html.escape(product)}</p>
{primary}{ruta}
{sa_printables_html(folder)}
<h2>Tot el material d'aquesta SA</h2>
<div class="grid">{cards}</div>
<footer class="sa-foot">{step_nav(folder, "index.html")}</footer>
"""
    crumb = [("Inici", "index.html"), ("Classes", "classes/index.html"),
             (f"{code} · {name}" if len(f"{code} · {name}") < 60 else f"{code}", None)]
    (OUT / out_rel).parent.mkdir(parents=True, exist_ok=True)
    (OUT / out_rel).write_text(
        render_page(f"{code} · {name}", body, out_rel, crumb,
                    atles=atles_panell(folder, None, out_rel, f"{code} · {name}", "full")),
        encoding="utf-8")


def build_sa_hub_alumnat(code, name, trim, product, folder):
    slug = slugify(folder)
    out_rel = f"alumnat/classes/{slug}/index.html"
    sibs = sa_siblings(folder)
    fitxa = next((b for lbl, b, k in sibs if k == "fitxa"), None)
    primary = ""
    if fitxa:
        primary = (f'<a class="sa-primary" href="{fitxa}"><span class="sa-primary-ic">✏️</span>'
                   f'<span><strong>Fitxa de l\'alumnat</strong>'
                   f'<small>el full amb què treballes aquesta SA</small></span></a>')
    ruta = ruta_html(folder, out_rel, "alumnat")
    if ruta:
        primary = ""
    body = f"""
<h1>{code} · {html.escape(name)} <span class="badge badge-t{trim_num(trim)}">{trim}</span></h1>
<p class="product">{html.escape(product)}</p>
{primary}{ruta}
{sa_printables_html(folder, depth=3)}
<footer class="sa-foot">{step_nav(folder, "index.html", sequence=ALUMNAT_SEQUENCE, seq_index=ALUMNAT_SEQ_INDEX)}</footer>
<script>try{{localStorage.setItem('sa_actual','{slug}');localStorage.setItem('sa_actual_codi','{code}')}}catch(e){{}}</script>
"""
    crumb = [("Alumnat", "alumnat/index.html"), (f"{code} · {name}" if len(f"{code} · {name}") < 60 else code, None)]
    (OUT / out_rel).parent.mkdir(parents=True, exist_ok=True)
    (OUT / out_rel).write_text(
        render_page(f"{code} · {name}", body, out_rel, crumb, space="alumnat",
                    atles=atles_panell(folder, None, out_rel, f"{code} · {name}", "alumnat")),
        encoding="utf-8")


def build_sa_hubs():
    """Una pàgina hub per SA a cada espai: entrada única igual des de tot arreu."""
    for code, name, trim, product, folder in SA_CARDS:
        build_sa_hub_full(code, name, trim, product, folder)
        build_sa_hub_alumnat(code, name, trim, product, folder)


def build_doc_pages():
    ALUMNAT_TARGETS.clear()
    ALUMNAT_TARGETS.update(PATH_MAP[rel] for rel in ALUMNAT_SPACE)
    ALUMNAT_TARGETS.update(f"classes/{slugify(folder)}/index.html" for *_r, folder in SA_CARDS)

    pages = {}  # rel md → (title, out_rel)
    for p in MD_FILES:
        rel = str(p.relative_to(ROOT)).replace("\\", "/")
        if rel.endswith("/Ruta_alumnat.md"):
            continue  # és la portada de la SA (build_sa_hubs)
        out_rel = PATH_MAP[rel]
        text = p.read_text(encoding="utf-8")
        title = page_title(text, p.stem.replace("_", " "))
        MD.reset()
        body_md = MD.convert(text)
        current_dir = rel.rsplit("/", 1)[0] if "/" in rel else ""
        page_key = re.sub(r"[^a-z0-9]+", "_", out_rel[:-5].lower()).strip("_")

        # ── còpia completa (vista docent/general) ──
        body = rewrite_links(body_md, out_rel, current_dir, space="full")
        body = checkboxify(body, page_key)
        if is_practica(rel):
            body = marca_passos(body)
        plain_src = body
        parts = rel.split("/")
        if len(parts) >= 3 and parts[0] == "Classes" and sa_idx(parts[1]) is not None:
            foot = sa_context_bar(parts[1], out_rel.rsplit("/", 1)[-1])
            notice = ""
            if not rel.endswith("Fitxa_alumnat.md"):
                slug = slugify(parts[1])
                prefix_here = rel_prefix(out_rel)
                notice = (f'<p class="teacher-notice">📖 Això és material del professorat — '
                          f'<a href="{prefix_here}alumnat/classes/{slug}/index.html">torna a la teva SA</a></p>')
            body_full = f'<article class="doc">{notice}{body}<footer class="sa-foot">{foot}</footer></article>'
        else:
            body_full = f'<article class="doc">{body}</article>'
        crumb = [("Inici", "index.html")]
        if "/" in rel:
            section = rel.split("/")[0]
            crumb.append((section, slugify(section) + "/index.html"))
            if rel.count("/") > 1:  # subcarpeta (SA de Classes)
                crumb.append((rel.split("/")[1].replace("_", " "), None))
        crumb.append((title if len(title) < 60 else title[:57] + "…", None))
        out = OUT / out_rel
        out.parent.mkdir(parents=True, exist_ok=True)
        sa_folder = parts[1] if len(parts) >= 3 and parts[0] == "Classes" else ""
        out.write_text(render_page(title, body_full, out_rel, crumb,
                                   atles=atles_panell(sa_folder, rel, out_rel, title, "full")),
                       encoding="utf-8")
        pages[rel] = (title, out_rel)
        plain = re.sub(r"<[^>]+>", " ", plain_src)
        plain = re.sub(r"\s+", " ", html.unescape(plain)).strip()
        SEARCH_INDEX.append({"t": title, "u": out_rel,
                              "s": rel.split("/")[0] if "/" in rel else "Inici",
                              "x": plain[:4000], "sp": "full"})

        # ── còpia dins l'espai alumnat, només si el .md hi pertany ──
        if rel not in ALUMNAT_SPACE:
            continue
        MD.reset()
        body_alu = MD.convert(text)
        alu_out_rel = f"alumnat/{out_rel}"
        body_alu = rewrite_links(body_alu, alu_out_rel, current_dir, space="alumnat")
        body_alu = checkboxify(body_alu, "alu_" + page_key)
        if is_practica(rel):
            body_alu = marca_passos(body_alu)
        plain_alu_src = body_alu
        if len(parts) >= 3 and parts[0] == "Classes" and sa_idx(parts[1]) is not None:
            foot = sa_context_bar(parts[1], out_rel.rsplit("/", 1)[-1], space="alumnat")
            body_alu = f'<article class="doc">{body_alu}<footer class="sa-foot">{foot}</footer></article>'
        else:
            body_alu = f'<article class="doc">{body_alu}</article>'
        alu_crumb = [("Alumnat", "alumnat/index.html")]
        if len(parts) >= 3 and parts[0] == "Classes" and sa_idx(parts[1]) is not None:
            code, name, *_r = SA_CARDS[sa_idx(parts[1])]
            alu_crumb.append((f"{code} · {name}" if len(f"{code} · {name}") < 60 else code,
                              f"alumnat/classes/{slugify(parts[1])}/index.html"))
        alu_crumb.append((title if len(title) < 60 else title[:57] + "…", None))
        alu_out = OUT / alu_out_rel
        alu_out.parent.mkdir(parents=True, exist_ok=True)
        alu_out.write_text(render_page(title, body_alu, alu_out_rel, alu_crumb, space="alumnat",
                                       atles=atles_panell(sa_folder, rel, alu_out_rel, title, "alumnat")),
                            encoding="utf-8")
        plain_alu = re.sub(r"<[^>]+>", " ", plain_alu_src)
        plain_alu = re.sub(r"\s+", " ", html.unescape(plain_alu)).strip()
        SEARCH_INDEX.append({"t": title, "u": alu_out_rel, "s": rel.split("/")[0] if "/" in rel else "Inici",
                              "x": plain_alu[:4000], "sp": "alumnat"})
    return pages


def card(href: str, icon: str, title: str, desc: str, badge: str = "") -> str:
    b = f'<span class="badge">{badge}</span>' if badge else ""
    return (f'<a class="card" href="{href}"><div class="card-icon">{icon}</div>'
            f'<div><h3>{html.escape(title)} {b}</h3><p>{html.escape(desc)}</p></div></a>')


def build_search_page(out_rel: str, crumb: list[tuple[str, str | None]], space: str) -> None:
    filter_js = f".filter(p=>p.sp==='{space}')"
    body = f"""
<h1>🔍 Cerca al material</h1>
<p class="lead">Cerca per paraula: «kerf», «tolerància», «carnet», «rúbrica SA5»…</p>
<p><input id="q" type="search" placeholder="Escriu i prem Enter…" autofocus
   style="width:100%;padding:.8rem 1.2rem;font-size:1.1rem;border-radius:999px;
          border:2px solid var(--line);background:var(--bg-card);color:var(--ink)"></p>
<div id="res"></div>
<script>
let IDX=null;
const q=document.getElementById('q'), res=document.getElementById('res');
async function cerca(){{
  if(!IDX) IDX=(await (await fetch('{rel_prefix(out_rel)}assets/cerca-index.json')).json()){filter_js};
  const terms=q.value.toLowerCase().split(/\\s+/).filter(t=>t.length>1);
  if(!terms.length){{res.innerHTML='';return;}}
  const out=[];
  for(const p of IDX){{
    const hay=(p.t+' '+p.x).toLowerCase();
    let score=0, ok=true;
    for(const t of terms){{
      const n=hay.split(t).length-1;
      if(!n){{ok=false;break;}}
      score+=n+(p.t.toLowerCase().includes(t)?8:0);
    }}
    if(ok) out.push([score,p,terms[0]]);
  }}
  out.sort((a,b)=>b[0]-a[0]);
  res.innerHTML=out.slice(0,25).map(([s,p,t])=>{{
    const i=p.x.toLowerCase().indexOf(t);
    const frag=i<0?p.x.slice(0,160):p.x.slice(Math.max(0,i-70),i+110);
    return `<a class="card" href="{rel_prefix(out_rel)}${{p.u}}"><div class="card-icon">📄</div>
      <div><h3>${{p.t}} <span class="badge">${{p.s}}</span></h3><p>…${{frag}}…</p></div></a>`;
  }}).join('')||'<p>Cap resultat. Prova una paraula més curta o sense accents.</p>';
}}
q.addEventListener('input',()=>{{clearTimeout(q._d);q._d=setTimeout(cerca,250);}});
</script>
"""
    (OUT / out_rel).parent.mkdir(parents=True, exist_ok=True)
    (OUT / out_rel).write_text(render_page("Cerca", body, out_rel, crumb, space=space),
                                encoding="utf-8")


def build_section_indexes(pages):
    for section in SECTIONS:
        entries = [(rel, t) for rel, (t, _o) in pages.items()
                   if rel.startswith(section + "/")]
        if not entries:
            continue
        out_rel = slugify(section) + "/index.html"
        icon = SECTION_ICONS.get(section, "📄")
        if section == "Classes":
            body_html = (f"<h1>{icon} El curs, SA a SA (SA0 + les 9 SA)</h1>"
                         f"<p class=\"lead\">Clica una SA per obrir-la: hi trobaràs la fitxa de "
                         f"l'alumnat, el material del docent i tot el que cal imprimir, amb "
                         f"navegació a la SA anterior i la següent.</p>"
                         f"<div class='grid'>{sa_cards('../')}</div>")
        else:
            items = "\n".join(
                f'<a class="card" href="../{pages[rel][1]}"><div class="card-icon">{icon}</div>'
                f'<div><h3>{html.escape(t)}</h3><p>{html.escape(rel.rsplit("/", 1)[-1])}</p></div></a>'
                for rel, t in entries)
            body_html = f"<h1>{icon} {html.escape(section)}</h1>\n<div class='grid'>{items}</div>"
        (OUT / out_rel).parent.mkdir(parents=True, exist_ok=True)
        (OUT / out_rel).write_text(
            render_page(section, body_html, out_rel,
                        [("Inici", "index.html"), (section, None)]),
            encoding="utf-8")


def build_home(pages):
    sa_grid = sa_cards("")
    body = f"""
<section class="hero">
  <h1>🛠️ Aula Maker</h1>
  <p class="tagline">Optativa de 1r d'ESO · imaginar, dissenyar i <strong>fabricar de veritat</strong>:
  talladora làser, impressió 3D, càmera 360 i realitat virtual.</p>
  <div class="hero-actions">
    <a class="btn btn-primary" href="sa.html">🧩 Les 9 SA</a>
    <a class="btn" href="docent.html">👩‍🏫 Soc docent</a>
    <a class="btn" href="alumnat/index.html">🧑‍🎓 Soc alumne/a</a>
    <a class="btn" href="families.html">👨‍👩‍👧 Soc família</a>
  </div>
</section>
<section>
  <h2>El curs, SA a SA</h2>
  <div class="grid">{sa_grid}</div>
</section>
<section>
  <h2>Les 5 Grans Idees del curs</h2>
  <div class="ideas">
    <span>1️⃣ El material mana</span><span>2️⃣ Petit i acabat guanya gran i a mitges</span>
    <span>3️⃣ Mesura dues vegades, fabrica una</span><span>4️⃣ L'error és informació</span>
    <span>5️⃣ Dissenyem per a algú</span>
  </div>
  <p><a class="doclink" href="programacio-didactica/grans_idees_maker.html">→ Què volen dir i on es veuen</a></p>
</section>
"""
    (OUT / "index.html").write_text(
        render_page("Inici", body, "index.html", [("Inici", None)]), encoding="utf-8")

    # Docent
    dest = "\n".join(card(PATH_MAP[rel], icon, t, d) for icon, t, rel, d in DOCENT_DESTACATS)
    sections = "\n".join(
        card(slugify(s) + "/index.html", SECTION_ICONS[s], s,
             {"Programació didàctica": "PD, temporització, temps-màquina, codocència, DUA…",
              "Classes": "Les 9 SA amb fitxa, rúbrica i exemple resolt",
              "Avaluació": "Criteris, rúbriques, full de progrés, instruments",
              "Normativa": "Seguretat, carnets, protocol VR, famílies",
              "Reptes": "Reptes express, passaport, projecte personal",
              "Simulacions": "Practicar sense material",
              "Memòria de treball": "Bitàcola, incidències, inventari, memòria",
              "Recursos": "Plantilles pròpies i enllaços validats"}[s])
        for s in SECTIONS)
    impresos = "\n".join([
        card("impressos/passaport.html", "🛠️", "Passaport maker",
             "A5 per alumne/a: carnets, insígnies i segells", "imprimible"),
        card("impressos/avaluacio_inicial.html", "📝", "Avaluació 0 (full de l'alumnat)",
             "A4, 2 pàgines: autopercepció + vocabulari + esbós del clauer. Per a la SA0 "
             "(sense ordinador), amb espai per escriure a mà", "imprimible"),
        card("impressos/clauer_paper_SA1.html", "🔑", "Clauer en paper (full de disseny SA1)",
             "A4, 2 pàgines: ruta de disseny amb caselles + tauler mil·limetrat a mida real. "
             "Per a la sessió 1 de la SA1 (en paper, sense ordinador)", "imprimible"),
        card("impressos/diari_taller_T1.html", "📓", "Diari de taller en paper (T1)",
             "16 pàgines per alumne/a: les 12 entrades del trimestre ja etiquetades + "
             "tancaments de SA", "imprimible"),
        card("impressos/diari_taller_T2.html", "📓", "Diari de taller en paper (T2)",
             "SA4-SA6, setmanes 13-24: opció paper (DUA) i pla B del portafoli digital",
             "imprimible"),
        card("impressos/diari_taller_T3.html", "📓", "Diari de taller en paper (T3)",
             "SA7-SA9 + tancament de curs, setmanes 25-35: opció paper i pla B",
             "imprimible"),
        card("impressos/poster_grans_idees.html", "🧭", "Pòster de les 5 Grans Idees",
             "A4/A3 per penjar a les dues aules", "imprimible"),
        card("impressos/calendari_visual.html", "🗓️", "Calendari visual del curs (T1·T2·T3)",
             "3 pòsters A4 apaïsats: les 35 setmanes d'un cop d'ull, amb casella per marcar "
             "on som — per penjar a l'aula i no perdre's cap SA", "imprimible"),
        card("impressos/targetes_museu.html", "🏛️", "Targetes del Museu dels Errors",
             "4 per full, per deixar al costat del museu", "imprimible"),
        card("impressos/targetes_kanban.html", "🖨️", "Targetes de kanban d'impressió",
             "8 per full: una per placa, de la SA5 fins a la Fira", "imprimible"),
        card("impressos/torns_camera.html", "🎥", "Reserva de torns de càmera 360",
             "1 full per sessió de captura (SA7) amb les 4 regles del rodatge", "imprimible"),
        card("impressos/Quadern_digital_docent_plantilla.xlsx", "📊",
             "Plantilla del quadern digital", "Full de càlcul buit: pugeu-lo al Drive de centre",
             "xlsx"),
    ])
    body = f"""
<h1>👩‍🏫 Per al professorat</h1>
<p class="lead">El material complet de l'optativa: comença per la guia d'inici i tingues
sempre a mà la gestió del temps-màquina — és el que fa que tot rutlli.</p>
<h2>Imprescindibles</h2>
<div class="grid">{dest}</div>
<h2>🖨️ Impressos i plantilles</h2>
<div class="grid">{impresos}</div>
<h2>Tot el material, per carpetes</h2>
<div class="grid">{sections}</div>
"""
    (OUT / "docent.html").write_text(
        render_page("Docent", body, "docent.html",
                    [("Inici", "index.html"), ("Docent", None)]), encoding="utf-8")

    # SA (accés directe)
    shutil.copyfile(OUT / "classes/index.html", OUT / "sa.html")
    # arregla les rutes relatives del sa.html copiat (era dins classes/)
    sa_html = (OUT / "sa.html").read_text(encoding="utf-8")
    sa_html = sa_html.replace('href="../', 'href="').replace('src="../', 'src="')
    (OUT / "sa.html").write_text(sa_html, encoding="utf-8")

    # Famílies
    fam_cards = "\n".join([
        card(PATH_MAP["Normativa/Carta_families_inici_curs.md"], "✉️",
             "Carta d'inici de curs", "Què farà el vostre fill/a a l'Aula Maker"),
        card(PATH_MAP["Avaluació/Avaluacio_explicada_alumnat.md"], "🔍",
             "Com s'avalua l'optativa", "El sistema d'avaluació explicat en una pàgina"),
        card(PATH_MAP["Normativa/Autoritzacio_families_VR_360.md"], "📝",
             "Autorització VR i drets d'imatge", "El document que us demanarem signat"),
        card(PATH_MAP["Normativa/Protocol_us_VR.md"], "🥽",
             "Protocol d'ús de la realitat virtual", "Salut, temps d'ús i seguretat amb les ulleres"),
        card(PATH_MAP["Normativa/Normes_seguretat_taller.md"], "🛡️",
             "Normes de seguretat del taller", "Com treballem amb les màquines"),
    ])
    body = f"""
<h1>👨‍👩‍👧 Per a les famílies</h1>
<p class="lead">A l'Aula Maker el vostre fill/a <strong>dissenya i fabrica objectes reals</strong>
(talladora làser, impressió 3D) i crea contingut immersiu (360/VR), treballant en equip i amb
la seguretat com a norma número u. Aquí teniu els documents que us afecten directament.</p>
<div class="grid">{fam_cards}</div>
<blockquote><p>💡 Cada trimestre hi ha <strong>Fira Aula Maker</strong> oberta a les famílies
(us farem arribar les dates): hi veureu els projectes del trimestre i, a la <strong>gran
Fira</strong> de final de curs, hi podreu provar les experiències que han creat. Us hi
esperem!</p></blockquote>
"""
    (OUT / "families.html").write_text(
        render_page("Famílies", body, "families.html",
                    [("Inici", "index.html"), ("Famílies", None)]), encoding="utf-8")

    # Cerca
    import json
    (OUT / "assets" / "cerca-index.json").write_text(
        json.dumps(SEARCH_INDEX, ensure_ascii=False), encoding="utf-8")
    build_search_page("cerca.html", [("Inici", "index.html"), ("Cerca", None)], space="full")
    build_search_page("alumnat/cerca.html", [("Alumnat", "alumnat/index.html"), ("Cerca", None)], space="alumnat")


def build_alumnat_home() -> None:
    """Selector de SA de l'alumnat + documents transversals del curs."""
    out_rel = "alumnat/index.html"
    sa_grid = sa_cards("", base="classes/", alumnat=True)
    # els documents transversals viuen sota alumnat/ (Task 6 els hi genera); aquí ja
    # apuntem a la seva ruta final dins alumnat/
    docs = "\n".join(
        card(f"{PATH_MAP[rel]}", icon, t, d)
        for icon, t, rel, d in ALUMNAT_LINKS
    )
    body = f"""
<h1>🧑‍🎓 Quina SA esteu fent ara?</h1>
<p class="lead">Tria la teva SA per obrir-ne la fitxa. Si un altre dia vols
tornar-hi, aquesta pàgina et recordarà quina és — sempre pots canviar-la amb
el botó «🔁 Canviar de SA» de dalt.</p>
<div class="grid">{sa_grid}</div>
<h2>Documents del curs</h2>
<div class="grid">{docs}</div>
"""
    (OUT / "alumnat").mkdir(parents=True, exist_ok=True)
    (OUT / out_rel).write_text(
        render_page("Alumnat", body, out_rel, [("Alumnat", None)], space="alumnat"),
        encoding="utf-8")


def copy_assets():
    plant = ROOT / "Recursos" / "Plantilles_disseny"
    if plant.is_dir():
        dest = OUT / slugify("Recursos/Plantilles_disseny")
        dest.mkdir(parents=True, exist_ok=True)
        for f in plant.iterdir():
            if f.suffix in (".svg", ".py", ".dxf", ".stl"):
                shutil.copyfile(f, dest / slugify(f.name))
    imatges = ROOT / "Recursos" / "imatges"
    if imatges.is_dir():
        dest = OUT / slugify("Recursos/imatges")
        dest.mkdir(parents=True, exist_ok=True)
        for f in imatges.iterdir():
            if f.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg"):
                shutil.copyfile(f, dest / slugify(f.name))
    impresos = ROOT / "web_assets" / "impressos"
    if impresos.is_dir():
        dest = OUT / "impressos"
        dest.mkdir(parents=True, exist_ok=True)
        for f in impresos.iterdir():
            shutil.copyfile(f, dest / f.name)
    xlsx = ROOT / "Avaluació" / "Quadern_digital_docent_plantilla.xlsx"
    if xlsx.exists():
        (OUT / "impressos").mkdir(parents=True, exist_ok=True)
        shutil.copyfile(xlsx, OUT / "impressos" / xlsx.name)
    if (ROOT / "LICENSE").exists():
        shutil.copyfile(ROOT / "LICENSE", OUT / "LICENSE")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "assets").mkdir(parents=True)
    for f in ("style.css", "atles.css", "atles.js"):
        shutil.copyfile(ROOT / "web_assets" / f, OUT / "assets" / f)
    build_sequence()
    build_alumnat_space()
    build_alumnat_sequence()
    pages = build_doc_pages()
    build_sa_hubs()
    build_section_indexes(pages)
    build_home(pages)
    build_alumnat_home()
    copy_assets()
    print(f"Web generada a {OUT} — {len(pages)} pàgines de contingut.")


if __name__ == "__main__":
    main()
