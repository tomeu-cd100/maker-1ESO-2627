# Disseny · El T2 de Maker: el rusc agafa volum (passos autònoms + atles)

**Data:** 2026-12-14 · **Estat:** aprovat pel docent («desenvolupa la proposta i a veure com
queda»; «els dos» formats; «tot el T2»)

## Per què

Al T1 els quatre projectes (clauer, marcapàgines, rajola del rusc i adorn de Nadal) van seguir
el mateix cicle (paper → Inkscape → tall) i l'alumnat els va trobar monòtons. La SA4 original
repetia l'objecte de la SA1 (un clauer, ara en 3D). A més, hi ha alumnat que **no va acabar la
rajola del rusc**.

## Decisions

### 1. Nou producte de la SA4: el medalló 3D del rusc

- Un **medalló 3D** (cap en un cercle de 56 mm) que es col·loca al centre d'una rajola del rusc.
- **Qui té rajola:** passa el seu símbol de la SA3 a 3D (relleu, capes).
- **Qui no en té:** el docent li talla una **rajola llisa** (sense símbol; DXF generat). El
  medalló és el seu símbol i entra al rusc per primer cop. La SA4 és una segona oportunitat,
  no una tasca de recuperació.
- **Nivells:** 🌱 medalló bàsic (criteris d'èxit d'abans: ≥3 cossos + ≥1 forat, gruix ≥3 mm,
  ≤56 mm, pla i sense suports) · 🙂 en capes · 💪 amb **tetó** que encaixa al forat de 10 mm de
  la rajola llisa (tolerància; mostra de tetons de 9,4 a 10,0 mm) · 🌟 peça funcional per a la
  cua d'oronella (connector especial, peu, ganxo).
- Els criteris d'avaluació **no canvien** (CA2.2, CA2.3 + constants): la matriu i
  `verifica_competencies.py` queden igual.
- El rusc **no està muntat**: les rajoles es poden portar a la taula per mesurar i provar.
- Impressió: un medalló de ~8-10 g i ~20 min. Mai rajoles senceres en 3D (no hi ha màquina).

### 2. Format «passos autònoms» (portat del curs de Robòtica) a SA4, SA5 i SA6

- Cada SA té una **ruta** (`Ruta_alumnat.md`) que es mostra a la portada de la SA (el *hub*):
  llista ordenada de pràctiques, fites 🚩 al final de cada sessió i bloc 🏁 Entrega final.
- Cada pràctica és un fitxer `Practica_N_Nom` (`.md`): capçalera 🎯 ⏱️ 📦 ❓, passos `### Pas N ·
  Verb…` (2-3 línies, la imatge dins el pas, ✅ Comprova, ✍️ Apunta-ho al diari), últim pas
  «📔 Apunta i guarda», ⭐ Si acabes abans, i al final plegats 🧗 Si t'encalles i 🧠 Per què.
- **Sense formularis de Classroom per pràctica** (el curs Maker treballa amb el diari de taller
  i la carpeta de Drive). Els ✍️ van al diari. Es podran afegir més endavant amb
  `classroom-sync`.
- Les fitxes (`Fitxa_alumnat.md`) es mantenen com a full imprimible i resum.
- Les pràctiques entren a l'espai alumnat de la web.

### 3. Atles d'estil «plànol tècnic»: el rusc és el mapa del T2

- A totes les pàgines de SA4-SA6 (i les seves portades), un **panell de plànol** a l'esquerra
  (pantalla ≥ 1100 px) o a dalt (mòbil): fons blau tinta amb graella, traç blanc, cotes grogues,
  caixetí.
- El dibuix: un **rusc de cel·les hexagonals**; cada cel·la és una pràctica del trimestre,
  numerada i enllaçada, agrupades per SA. Cotes reals de la rajola (100 mm, Ø56).
  «Ets aquí» a la pràctica actual; la SA actual ressaltada.
- Pestanyes SA4 · SA5 · SA6 i índex de la SA (🧭 Ruta, 📚 Material, 👩‍🏫 Docent).
- A les pràctiques, en pantalla ampla, l'escenari mostra la imatge del pas que es llegeix.
- Codi: `atles_t2.py` (dades + SVG), `web_assets/atles.css`, `web_assets/atles.js`, i a
  `build_web.py` el marcatge de passos i la integració al `render_page`.

## Anti-objectius

- Una pràctica que torna a créixer amb teoria entre els passos.
- Que l'alumnat sense rajola quedi fora de la SA4.
- Tocar la web generada a mà (`web/` és artefacte).
- Canviar continguts curriculars de SA5 i SA6: només canvia el format.
