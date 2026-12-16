# SA4 — «Del 2D al 3D» · 🐝 El rusc agafa volum

| | |
|---|---|
| **Matèria** | Aula Maker (optativa) |
| **Nivell** | 1r ESO |
| **Trimestre** | 2n |
| **Temporització** | 3 sessions de 2 h (setmanes 14–16) |
| **Eix** | Modelatge 3D (iniciació a Tinkercad) |
| **Producte final** | Un **medalló 3D** (≤ 56 mm) per a una rajola del rusc, modelat, exportat en STL i imprès en un *batch* de placa |

---

## 1. Descripció (context + repte)

Saltem a la tercera dimensió. Aprendrem a pensar en volum i a modelar objectes amb **Tinkercad**,
una eina senzilla i potent. Descobrirem com combinar cossos i com els "forats" resten material.

> **Repte:** «Fes que la teva cel·la del rusc surti de la paret.» Cada alumne modela un
> **medalló 3D** (cap en el cercle de 56 mm del símbol) que es col·loca al centre d'una rajola
> del rusc de la SA3: ≥3 cossos + 1 forat, exportat a punt per imprimir.

**Per què el rusc i no un clauer 3D.** Al T1 els quatre projectes van seguir el mateix cicle
(paper → Inkscape → tall) i a l'alumnat se li va fer monòton; un clauer 3D hauria repetit
l'objecte de la SA1. Ara el punt de partida canvia: **no es comença dibuixant, es comença
mesurant una cosa que ja existeix** (la rajola). I la SA4 lliga el T1 amb el T2.

**Qui no va acabar la rajola de la SA3** no queda fora: el docent li talla una **rajola llisa**
(`Recursos/Plantilles_disseny/rajola_hexagonal_SA3.dxf`, només contorn, 2 minuts de làser) i el
medalló és el seu símbol. Tothom fa la mateixa tasca; ningú no fa «la recuperació».

**El connector del rusc (Pràctica ④, per a tothom).** A la SA3 els connectors «corbatí» es
tallaven amb làser. Ara cadascú en **modela un en 3D** (15 × 15 × 3 mm, cintura de 10 mm: la
mesura de les osques, 10/15/8 mm) i en fa **dues mides** (exacta i 0,2 mm més petita per costat: 14,6 mm, marcades
amb 1 i 2 punts). Quan arriben impresos, prova quin encaixa i ajunta la seva rajola amb la d'un
company. És el primer **encaix** en 3D del curs i prepara la tira de toleràncies de la SA5.
Model base per importar: `Recursos/Plantilles_disseny/connector_rusc_SA4.svg`; mostra impresa:
`connector_rusc_SA4.stl` (font `connector_rusc_SA4.scad`). ~1 g i pocs minuts cadascun: van a
la mateixa placa que els medallons.

Els **nivells (1-4)** són la dificultat del producte, no la nota: un Nivell 1 ben fet aprova. Els
emojis 🌱🙂💪🌟 es reserven per a la nota (NA/AS/AN/AE).

| Nivell | Medalló | Què afegeix |
|:------:|---------|-------------|
| Nivell 1 | **Bàsic** (criteris d'èxit) | ≥3 cossos + 1 forat, ≤ 56 mm, gruix ≥ 3 mm, pla i sense suports. Es fixa amb cola o cinta de doble cara |
| Nivell 2 | **En capes** | 2-3 alçades (fons 3 mm, motiu +2, detall +1): pensar en Z |
| Nivell 3 | **Amb pern** | Forat cec de 10 mm al dors del medalló + **pern** imprès a part (5 mm d'alt) que entra al forat de la rajola llisa amb forat (`rajola_llisa_forat10_SA4.dxf`). Fixa el medalló centrat i sense cola. **Tolerància** trobada amb la **mostra de perns** (`mostra_tetons_SA4.stl`, 9,4-10,0 mm): el kerf del 3D. El pern va a part perquè un medalló amb relleu i un pern a sota no s'imprimiria sense suports |
| Nivell 4 | **Peça funcional del rusc** | Connector especial (amb dibuix, en angle o per a tres rajoles), ganxo o peu que entra a la cua d'oronella (10/15/8 mm): mesura real + tolerància (Pràctica 7, fora de la ruta) |

> 🖨️ **Impressió:** un medalló fa uns 8-10 g i uns 20 min; en caben 12-16 per placa de la P2S
> (unes 2 plaques per grup). **Mai rajoles senceres en 3D**: 100 × 115 mm seria una placa de
> 4 h per cada 4 alumnes.

## 🎯 Pregunta guia
> «Com passo d'una idea plana a un objecte amb volum que es pugui imprimir?»

> 🧭 **Gran idea 2 — Petit i acabat guanya gran i a mitges:** el primer objecte 3D es fa
> dins dels límits (`Programació didàctica/Grans_idees_maker.md`).

## 👁️ Aprenentatge visible (per a l'alumnat)
**En acabar aquesta SA seré capaç de…**

- Pensar en 3D (vistes i eixos X/Y/Z).
- Combinar cossos i forats a Tinkercad.
- Escalar i mesurar amb sentit.
- Exportar el model en STL.

**Sabré que ho he aconseguit si… (criteris d'èxit)**

- [ ] El meu model combina ≥3 cossos i ≥1 forat.
- [ ] Té **gruix ≥3 mm** perquè no es trenqui.
- [ ] He comprovat les mides: cap en el **cercle de 56 mm** de la rajola i s'imprimiria **pla i sense suports**
  (mirant-lo de costat, res no sobresurt en l'aire per sota) — així cap al *batch* de placa.

- [ ] L'he exportat en **STL**.
- [ ] He fet el **connector** en dues mides i he unit la meva rajola amb la d'un company amb el que encaixa.
- [ ] El medalló és **al seu lloc al rusc** (foto d'abans i després al diari).
- [ ] ⭐ *Ampliació:* medalló en capes (Nivell 2), amb pern (Nivell 3) o peça funcional del rusc (Nivell 4).

## 🔑 Vocabulari clau (word wall)
`volum` · `eix X/Y/Z` · `cos` · `buit (forat)` · `agrupar` · `escala` · `STL` · `connector` · `cua d'oronella` · `tolerància` · `batch de placa (molts models, una impressió)`

## 2. Competències específiques i criteris avaluats

> **Focals d'aquesta SA** (els criteris que la distingeixen). A **totes les SA** s'hi avaluen, a
> més, els **constants** de sota (avaluació contínua). Matriu completa:
> `Avaluació/Criteris_i_qualificacio.md` §4.

- **CE2** → CA2.2, CA2.3
- **Constants (totes les SA)** → CA1.4 · CA5.1 · CA5.2 · CA6.1

## 3. Sabers
- Pensament tridimensional: vistes, volum, eixos X/Y/Z.
- Tinkercad: cossos i forats, moure, escalar, girar, alinear, agrupar.
- Mesures i escala en 3D; concepte d'STL.

## 4. Seqüència de sessions

> 🧭 **Format «passos autònoms»** (com al curs de Robòtica): l'alumnat treballa amb la **ruta**
> (`Ruta_alumnat.md`, és la portada de la SA a la web) i sis pràctiques curtes de passos
> numerats, més una d'ampliació (⭐). Cadascú avança al seu ritme; les 🚩 marquen on ha de ser al final de cada sessió.
> El docent fa una **arrencada de 5-10'** per sessió sobre la pràctica de la 🚩.
>
> 🔁 **En desdoblament:** les pràctiques es fan a l'**estudi de disseny** amb el co-docent
> (són autònomes); l'**estació Maker** fa el que necessita màquina. Repartiment dia a dia:
> `00_Diari_de_classe_docent.md`, setmanes 14–16.

| Pràctica | Fitxer | Sessió | ⏱️ |
|----------|--------|:------:|:--:|
| ① Mesura el rusc | `Practica_1_Mesura_el_rusc.md` | S1 | 25' |
| ② El disc de 56 mm | `Practica_2_El_disc_de_56_mm.md` | S1 | 35' |
| ③ Cos + forat | `Practica_3_Cos_mes_forat.md` | S2 | 30' |
| ④ El connector del rusc | `Practica_4_El_connector_del_rusc.md` | S2 | 30' |
| ⑤ El meu medalló (producte) | `Practica_5_El_meu_medallo.md` | S3 | 50-70' |
| ⑥ Al batch i al rusc | `Practica_6_Al_batch_i_al_rusc.md` | S3 + peça | 20' + 10' |
| ⭐ La peça funcional del rusc | `Practica_7_Peca_funcional_del_rusc.md` | fora de ruta | 50' |

### Sessió 1 — Mesura el rusc + Tinkercad bàsic (2 h)
> 📅 **Curs 2026-27:** el dimarts 8 de desembre era festiu i la sessió va ser d'1 h (dijous 10). El
> que no hi va cabre es recupera a l'inici de la S2: primer la Pràctica ② (el disc de 56 mm).

1. **Arrencada (10')**: les rajoles del rusc **a les taules** (està desmuntat). Pregunta: «si
   el vostre símbol sortís de la paret, quant podria sobresortir?». Recordeu qui no té rajola:
   tindrà la rajola llisa.
2. **Del 2D al 3D (15')**: vistes amb **GeoGebra 3D** (`Simulacions/Simuladors_disseny_2D_3D.md`).
3. **Pràctiques ① i ② (70')**: peu de rei sobre la rajola real, comptes de Tinkercad, moure,
   escalar, alinear, tecla D. El mínim és el disc de 56 × 56 × 3 mm.
4. **Diari (10')**.

> ⏸️ **Mínim d'avui**: les mides de la rajola al diari i el **disc de 56 mm** a Tinkercad.

### Sessió 2 — Cos + forat (2 h)
1. **Arrencada (10')**: demo projectada de cos + forat + agrupar (l'anella).
2. **Pràctica ③ (estudi de disseny)** + **demo de la P2S (estació Maker, 20')** i, a la mateixa
   estació, **Pràctica ④ El connector** (30'): importar el corbatí, mides exactes i una còpia
   0,2 mm més petita per costat (14,6 mm). Els connectors entren a la placa dels medallons.
3. **Docent:** talla les **rajoles llises** que calguin (DXF de la SA3) i, per al Nivell 3, les
   **rajoles llises amb forat** i imprimeix **2-3 mostres de perns** per a l'estació.
4. **Diari (10')**.

> ⏸️ **Mínim d'avui**: una **anella** (cos + forat **agrupats**) i el connector a Drive. Amb això, el medalló ja és teu.

### Sessió 3 — El meu medalló + batch de placa (2 h)
1. **Arrencada (10')**: els **límits són el repte** (Gran Idea 2): 56 mm, pla, sense suports.
2. **Pràctica ⑤ (70')**: medalló al nivell triat; qui fa el Nivell 3 prova la **mostra de perns** al
   forat de la rajola llisa (estació Maker) i tria el diàmetre.
3. **Pràctica ⑥ (30')**: exportar `ElTeuNom_SA4_v1.stl`, Drive, i el **batch de placa** a Bambu
   Studio amb el torn (temps i grams).
4. **Autoavaluació (10')**.

> ⏸️ **Mínim d'avui**: medalló de Nivell 1 agrupat i exportat amb nom. Les plaques restants, fora
> d'horari. **Col·locació al rusc:** a l'inici de la SA5 (10'), amb la foto d'abans i després; cadascú prova
> els seus dos connectors i uneix la rajola amb la d'un company.

> 🔗 **Pont a SA5** (per a qui acaba abans): repte express «llegeix el laminador» — obre un STL a
> Bambu Studio, lamina'l amb **2 perfils diferents** i apunta al diari **temps i grams**.

## 5. Producte final
**Medalló 3D** propi (≤ 56 mm) exportat en STL, imprès dins el **batch de placa** del grup i
**col·locat a la seva rajola del rusc** + diari amb captures i la foto d'abans i després.

## 6. Atenció a la diversitat (DUA)
> 📌 Adaptacions completes (per barrera i per màquina) i la fila d'aquesta SA:
> `Programació didàctica/DUA_adaptacions_SA.md`.

- Reptes guiats amb captures pas a pas; vídeos curts.
- Quatre nivells del mateix medalló (Nivell 1-4): tothom fa la mateixa tasca, a la seva mida.
- **Alumnat sense rajola de la SA3:** rajola llisa tallada pel docent; el medalló és el seu
  símbol. És una segona oportunitat d'entrar al rusc, no una tasca de recuperació.
- Pràctiques en passos curts amb imatge dins del pas (llegibles al mòbil i al Chromebook).
- Treball per parelles d'ajuda mútua.

## 7. Recursos i materials
- 🎬 Càpsula «Inspira't»: **El volum que ajuda (adaptadors 3D per a mobilitat reduïda)** — guió de 5 minuts a `Recursos/Capsules_inspirat.md` §SA4.
- Ordinadors/tauletes amb navegador; comptes de Tinkercad (classe).
- Impressora Bambu Lab P2S + Bambu Studio (batch de placa dels medallons).
- Rajoles del rusc (desmuntat), peus de rei, rajoles llises (`Recursos/Plantilles_disseny/rajola_hexagonal_SA3.dxf`)
  i amb forat de 10 mm (`rajola_llisa_forat10_SA4.dxf`), mostra de perns
  (`mostra_tetons_SA4.stl`; medalló d'exemple ja imprès, amb pern i sense, a `medallo_exemple_SA4.scad`; generadors i ús a `Recursos/Plantilles_disseny/README.md`).
- `Simulacions/Simuladors_disseny_2D_3D.md` i `Simulacions/Laboratoris_virtuals.md` (GeoGebra 3D
  per practicar vistes i volum abans de Tinkercad). `Fitxa_alumnat.md` · `Rubrica_SA4.md`.

## 🧠 Metacognició i tiquet de sortida
> ♻️ **Una sola reflexió per sessió:** la rutina o el tiquet **s'integren al diari** (ocupen
> una de les seves preguntes) — trieu-ne una per sessió, mai totes.
**Rutina de pensament:** *Veig – Penso – Em pregunto* agafant un objecte real i imaginant com el
modelaria amb cossos i forats.

**Tiquet de sortida:**

1. Pensar en 3D m'ha semblat… i per què: …
2. Una operació de Tinkercad que vull practicar més: …
3. Com em sento modelant en 3D? 🔴 🟡 🟢

## 8. Avaluació — què s'avalua, amb què i qui

> SA curta → **rúbrica reduïda** (`Avaluació/Criteris_i_qualificacio.md` §2·bis). La versió
> per a l'alumnat és a la fitxa («Com m'avaluaran?»).

| Evidència (sessió d'on surt) | Instrument | Qui avalua | Criteris |
|------------------------------|-----------|------------|----------|
| **Medalló 3D exportat en STL** (≥3 cossos + 1 forat, ≤ 56 mm) i col·locat al rusc (S3) | Checklist de criteris d'èxit + fila CA2.2 de `Rubrica_SA4.md` | Docent + autoaval. | CA2.2, CA2.3 |
| **Diari amb captures** del progrés (S1-S3) + tancament amb 🎯 | Pauta del diari | Docent | CA5.2, CA1.4 |
| **Treball i actitud** (contínua) | `Avaluació/Full_seguiment_grup.md` (+/-/!) | Els dos docents | CA6.1, CA5.1 |
| **Autoavaluació** (S3) | Rúbrica amigable 🌱🙂💪🌟 | Alumne | contrast |

**En tancar la SA:** nivell de les CE treballades → `Avaluació/Full_progres_competencial.md`.
