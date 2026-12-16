# SA6 — «Repte de disseny 3D»

| | |
|---|---|
| **Matèria** | Aula Maker (optativa) |
| **Nivell** | 1r ESO |
| **Trimestre** | 2n — **Producte final de trimestre** |
| **Temporització** | 5 sessions de 2 h (setmanes 21–25) |
| **Eix** | Repte de disseny 3D amb impacte (resolució de problema real) |
| **Producte final** | Solució impresa en 3D, de diverses peces i **amb un mecanisme**, a un repte real (ajuda tècnica, joc, peça per a la comunitat), validada amb un **full de proves** |

---

## 1. Descripció (context + repte)

Tanquem el trimestre amb un repte de disseny **amb sentit social o lúdic**: l'alumnat treballa
en equip per resoldre un problema real d'algú (un company, una família, el centre) o per crear
un joc. És un projecte complet que combina empatia, disseny, fabricació i comunicació.

> **Repte:** «Trieu un dels reptes proposats i dissenyeu i imprimiu una **solució en 3D**:
> – Una **ajuda tècnica** (subjectar el llapis, obrir pots, organitzar material…).
> – Un **joc** (peces d'escacs/dames, un joc d'enginy, un trencaclosques 3D).
> – Una **peça per millorar el centre** (porta-cartells, organitzador, senyalística).»

(Inspirat en projectes com el disseny d'un joc d'escacs en 3D.)

**Per què augmenta la dificultat (2026-12-14).** La SA6 és el cim del T2 i recull el que s'ha
après a la SA4 (encaixos: el pern i el connector) i a la SA5 (la tolerància trobada amb una
prova). Abans, «encaixar» depenia que l'equip mirés les peces junts a la pantalla, i «funciona»
era una opinió de l'usuari. Ara hi ha tres canvis:

1. **Requisits amb números.** Cada requisit porta un número i una prova (passa / no passa) en un
   **full de proves**. Es prova amb l'usuari a la S4 i es torna a provar després de la millora:
   l'impacte de la Fira es presenta amb números (abans i després).
2. **Contracte d'interfície.** Cada membre dissenya la seva peça **sol**, sense veure les dels
   altres. Les unions segueixen un contracte escrit (tipus d'unió, mida, tolerància, qui fa cada
   costat). Una **proveta** (només les unions, < 10 min i < 5 g per equip) el valida a la S2. A la
   S4, el **dia d'integració** diu si encaixen a la primera.
3. **Un mecanisme obligatori per equip**, d'un catàleg amb nivells: Nivell 1, gir amb pern (forat =
   pern + 0,4) · Nivell 2, clip a pressió (llengüeta de 2 × 15 mm, dent d'1 mm) · Nivell 3, lliscament (guia en
   cua d'oronella, 0,3-0,4 mm d'aire per costat) · Nivell 4, frontissa (nusos amb 0,4 mm d'aire i un tros
   de filament d'1,75 mm com a eix, forat de 2,0 mm). Il·lustració:
   `Recursos/imatges/sa6_mecanismes.svg` (generador `generador_imatges_SA6.py`). El nivell és la
   dificultat, no la nota: un Nivell 1 que funciona bé aprova.

## 🎯 Pregunta guia
> «Com dissenyo una solució 3D que ajudi de veritat algú?»

> 🧭 **Gran idea 5 — Dissenyem per a algú:** qui ho farà servir decideix què és «bo»
> (`Programació didàctica/Grans_idees_maker.md`).

## 👁️ Aprenentatge visible (per a l'alumnat)
**En acabar aquesta SA seré capaç de…**

- Empatitzar i definir requisits centrats en l'usuari.
- Dissenyar un conjunt de peces coordinades.
- Coordinar-me dins l'equip.
- Provar amb l'usuari i millorar.

**Sabré que ho he aconseguit si… (criteris d'èxit)**

- [ ] Hem escrit **≥3 requisits amb número i ≥1 restricció** que surten de parlar amb (o
  observar) l'usuari, cadascun amb la seva **prova** al full de proves.

- [ ] Cada peça s'imprimeix en **menys d'1 h i amb menys de 40 g** (ho diu Bambu Studio) i
  hem repartit les peces al calendari d'impressió.

- [ ] Hem escrit el **contracte d'interfície**, l'hem validat amb la **proveta** i les peces
  **encaixen** el dia d'integració.
- [ ] La solució té un **mecanisme** que funciona (10 de 10 vegades).
- [ ] Hem passat el **full de proves** amb l'usuari, hem aplicat **almenys una millora** i l'hem
  tornat a provar (abans / després).
- [ ] Hem comunicat l'impacte de la solució.

## 🔑 Vocabulari clau (word wall)
`empatia` · `disseny centrat en l'usuari` · `requisit mesurable` · `full de proves` · `interfície` · `contracte d'interfície` · `proveta` · `integració` · `mecanisme` · `assemblatge` · `iteració` · `impacte`

## 2. Competències específiques i criteris avaluats

> **Focals d'aquesta SA** (els criteris que la distingeixen). A **totes les SA** s'hi avaluen, a
> més, els **constants** de sota (avaluació contínua). Matriu completa:
> `Avaluació/Criteris_i_qualificacio.md` §4.

- **CE1** → CA1.1, CA1.2, CA1.3
- **CE2** → CA2.2, CA2.3
- **CE3** → CA3.2, CA3.3
- **CE5** → CA5.3
- **CE6** → CA6.2
- **Constants (totes les SA)** → CA1.4 · CA5.1 · CA5.2 · CA6.1
- **Transversals** → **TE** (participació equitativa) i **TA** (orientació a l'usuari/APS): SA
  especialment idònia per avaluar l'APS (usuari real, prova i impacte). Vegeu
  `Avaluació/Rubrica_general_competencial.md` i `Programació didàctica/Interdisciplinarietat_i_APS.md`.

## 3. Sabers
- Disseny centrat en l'usuari (empatia, requisits).
- Modelatge 3D de diverses peces; conjunts i col·leccions (p. ex. peces d'un joc).
- Interfícies entre peces (contracte, tolerància, proveta) i mecanismes senzills (gir, clip,
  lliscament, frontissa).
- Requisits mesurables i proves de validació (passa / no passa).
- Gestió de projecte i de la cua d'impressió en equip.
- Comunicació i defensa del projecte.

## 4. Seqüència de sessions

> 🧭 **Format «passos autònoms»** (com a la SA4 i al curs de Robòtica): l'alumnat treballa amb la
> **ruta** (`Ruta_alumnat.md`, és la portada de la SA a la web) i pràctiques curtes de passos
> numerats, al seu ritme; les 🚩 marquen on ha de ser al final de cada sessió. Les sessions de
> sota són la versió docent de la mateixa seqüència. Arrencada de 5-10' per sessió sobre la
> pràctica de la 🚩.

| Pràctica | Fitxer | Sessió |
|----------|--------|:------:|
| 1 · Tria el repte i l'usuari | `Practica_1_Tria_repte_i_usuari.md` | S1 |
| 2 · Requisits amb números | `Practica_2_Requisits_amb_numeros.md` | S1 |
| 3 · Peces, contracte i mecanisme | `Practica_3_Peces_contracte_i_mecanisme.md` | S1 |
| 4 · La proveta | `Practica_4_La_proveta.md` | S2 |
| 5 · La meva peça: v1 i v2 | `Practica_5_La_meva_peca_v1_v2.md` | S2 |
| 6 · Imprimim en equip | `Practica_6_Imprimim_en_equip.md` | S3 |
| 7 · Integra i prova amb l'usuari | `Practica_7_Integra_i_prova_amb_usuari.md` | S4 |
| 8 · Millora i Fira del T2 (producte) | `Practica_8_Millora_i_Fira.md` | S5 |

> 🔁 **En desdoblament:** la seqüència està escrita en lineal (2 h); el repartiment real per
> estacions (qui fa què a cada torn de 50', dia a dia) és al `00_Diari_de_classe_docent.md`,
> setmanes 21–25.

### Sessió 1 — Triar repte i empatitzar (2 h)
1. **Catàleg de reptes (20')**: presentació d'opcions; cada equip en tria un.
2. **Empatia i requisits amb números (50')**: entrevista (miniguió de la fitxa), mides i
   **requisits mesurables**, cadascun amb la seva prova al **full de proves**.

3. **Idear, mecanisme i contracte (40')**: 3 idees puntuades per requisit, **mecanisme** del
   catàleg (Nivell 1-4), repartiment de peces i **contracte d'interfície** (cada unió: tipus, mida,
   tolerància, qui fa cada costat).
4. **Diari (10')**.

> ⏸️ **Mínim d'avui**: **usuari triat + ≥3 requisits amb número i prova** (sortits de parlar-hi
> o observar-lo, no inventats), mecanisme triat, peces repartides i **contracte** escrit. Sense usuari i requisits, el disseny de la
> sessió 2 no té on ancorar-se.

### Sessió 2 — Proveta i disseny (2 h)
1. **La proveta (25')**: cada membre modela **només el tros de la seva peça que toca una unió**
   amb les mides exactes del contracte; l'operador/a ho ajunta en una proveta d'equip (< 10 min,
   < 5 g). **Docent:** totes les provetes en una placa durant la sessió; es proven abans d'acabar
   (o a l'inici de la S3) i l'equip escriu el **contracte v2**.
2. **Modelatge per membre (75')**: cadascú la seva peça, **sense veure les dels altres**, amb els
   números del contracte v2 i els límits per peça (< 1 h, < 40 g, sense suports).
3. **Revisió del contracte (20')**: el 📏 de mesures de l'equip comprova els números de les
   unions de cada peça (no si és bonica); cada membre fa la **v2** i anota al diari què hi ha
   canviat (CA1.4). Validació del docent.

> ⏸️ **Mínim d'avui**: cada membre té **la seva peça imprimible** (dins els límits), amb les
> mides del **contracte d'interfície** — l'optimització fina pot esperar; sense el mínim, l'equip no entra a la
> cua d'impressió de la sessió 3.

### Sessió 3 — Impressió (2 h)
1. **Laminat i cua (30')**: agrupar les peces de l'equip en **batches de placa** (una targeta
   de kanban per placa); prioritzar peces; plaques llargues fora d'hores si cal (vegeu
   `Programació didàctica/Gestio_temps_maquina_fabricacio.md` §2B).

2. **Impressió i treball paral·lel (90')**: seguiment + millora del disseny + reptes. Cada
   equip presencia la **primera capa** d'una de les seves plaques (🎬 ritual de
   `Programació didàctica/Gestio_temps_maquina_fabricacio.md` §2C): és on falla gairebé tot i
   on més s'aprèn — la resta de la placa ja pot córrer fora d'horari.

> ⏸️ **Mínim d'avui**: les peces de l'equip **laminades i a la cua** (targeta de kanban feta) i
> el **temps/grams de cada placa anotats al diari** — l'equip que no entra a la cua avui es
> queda sense peça per a la prova amb l'usuari de la sessió 4.

### Sessió 4 — Muntatge, proves i iteració (2 h)
1. **Postprocés i dia d'integració (60')**: amb ulleres de protecció si es tallen
   suports; muntar sense cola i apuntar cada unió del contracte
   (✔ encaixa a la primera / ✘ per què); el mecanisme, 10 vegades.
2. **Full de proves amb l'usuari (40')**: cada requisit, ✔ o ✘ amb el número obtingut; triar la
   millora que faci passar un requisit.
   > 🅱️ **Pla B si l'usuari no pot venir a classe:** feu la prova **delegada** entre la S3 i la
   > S4 (algú de l'equip li ensenya i grava un **àudio/vídeo/foto** del que diu — és evidència
   > vàlida), o proveu-ho amb un **usuari-proxy** amb les mateixes mides/necessitat. La
   > reimpressió de la millora va a la **cua fora d'horari**, no cal fer-la a classe.
3. **Preparar presentació (20')**.

> ⏸️ **Mínim d'avui**: solució **muntada** i ***feedback* de l'usuari recollit** (presencial o
> delegat) amb **una millora anotada** — és la fila CA1.4/TA de la rúbrica; la presentació es
> pols a la Fira.

### Sessió 5 — 🎪 Fira de mostres del T2 (2 h)
0. **Abans de la Fira:** cada equip torna a fer la prova que no passava amb la peça millorada
   (abans / després).
1. **Fira de solucions (60')**: cada equip presenta el repte, la solució i l'impacte **amb
   números** (el full de proves, abans i després) —
   **oberta a les famílies** (segona Fira trimestral; si l'usuari real pot venir, presentar
   davant seu és l'evidència d'impacte més potent).

2. **Coavaluació (30')**.
3. **Tancament T2 (30')**: portafoli, autoavaluació, recollida. **Dins d'aquest bloc, els 5'
   que salven el portafoli final** (com a la Fira T1): cada alumne fa **foto del seu producte i
   de la millor pàgina del diari** i la puja a `Portafoli/` del Drive abans de lliurar el quadern.

> ⏸️ **Mínim d'avui**: presentació feta (🅱️ amb la solució inacabada: prototip + *feedback* de
> l'usuari + què falta i per què — el procés també és producte) i **foto del producte i del
> diari pujada a `Portafoli/`**: sense això, al juny no queda evidència del T2 per a la SA9.

## 5. Producte final
Solució 3D funcional al repte triat + evidència de proves amb l'usuari + presentació i portafoli.

## 6. Atenció a la diversitat (DUA)
> 📌 Adaptacions completes (per barrera i per màquina) i la fila d'aquesta SA:
> `Programació didàctica/DUA_adaptacions_SA.md`.

- Catàleg de reptes amb nivells de dificultat i catàleg de mecanismes amb nivells (del Nivell 1, gir amb
  pern, al Nivell 4, frontissa): l'equip tria el que pot assumir.
- Rols diferenciats segons fortaleses; peces de complexitat variable dins el mateix projecte.
- Bastides de disseny i de laminat reutilitzades de la SA5; el contracte i el full de proves
  tenen plantilla a la fitxa i un exemple complet a `Exemple_resolt.md`.

## 7. Recursos i materials
- 🎬 Càpsula «Inspira't»: **Dissenyar és escoltar (dissenyadores industrials i usuari real)** — guió de 5 minuts a `Recursos/Capsules_inspirat.md` §SA6.
- Tinkercad; Bambu Studio; P2S; filament PLA; material de muntatge.
- ⭐ **Alternativa opcional: [Layerling](https://layerling.com)** (web, lliure, sense compte;
  exporta STL/3MF). Tinkercad continua sent l'eina base. Layerling desa els dissenys al
  navegador, no a cap compte: no hi ha vista de classe i, als Chromebooks, la feina es pot
  perdre. Qui l'usi **exporta i penja el fitxer a Classroom al final de cada sessió**.
  Prova-ho abans en un Chromebook de l'aula (reobrir l'endemà + laminar l'STL a Bambu Studio).
- `Programació didàctica/Gestio_temps_maquina_fabricacio.md` (cua d'impressió en equip);
  `Reptes/Reptes_3D.md`. `Fitxa_alumnat.md` · `Rubrica_SA6.md`.

## 🧠 Metacognició i tiquet de sortida
> ♻️ **Una sola reflexió per sessió:** la rutina o el tiquet **s'integren al diari** (ocupen
> una de les seves preguntes) — trieu-ne una per sessió, mai totes.
**Rutina de pensament (equip):** *Què ha dit l'usuari / Què canviem* després de la prova amb
la persona destinatària.

**Tiquet de sortida (equip):**

1. L'impacte real de la nostra solució: …
2. Una millora que ens ha suggerit l'usuari: …
3. Com ha funcionat el nostre equip? 🔴 🟡 🟢

## 8. Avaluació — què s'avalua, amb què i qui

> ⭐ Producte final de trimestre → **rúbrica completa** (`Avaluació/Criteris_i_qualificacio.md`
> §2·bis). La versió per a l'alumnat és a la fitxa («Com m'avaluaran?»).

| Evidència (sessió d'on surt) | Instrument | Qui avalua | Criteris |
|------------------------------|-----------|------------|----------|
| **Solució 3D funcional** per a l'usuari, amb mecanisme, contracte complert i integració (S2-S4) | `Rubrica_SA6.md` **completa** + `Avaluació/Rubrica_producte_final.md` | Docents | CA2.2, CA2.3, CA3.2, CA3.3 |
| **Empatia i requisits** centrats en l'usuari (S1) | Files CA1.x de la rúbrica + fitxa d'equip | Docents | CA1.1-1.3 |
| **Prova amb l'usuari real i iteració** (S4-S5) | Fila «Impressió i iteració» + **full de proves** abans i després de la millora | Docents + **usuari** | CA1.4, TA |
| **Contribució individual** (taula «Peça/Responsable» + v2 de cada peça) | Fila específica de la rúbrica + diari | Docents | CA5.1, CA5.2 |
| **Presentació de l'impacte** (S5, amb famílies presents) | Fila CA5.3 de la rúbrica | Docents + companys + públic | CA5.3 |
| **Coavaluació d'equip** (S5, amb calibratge previ si és la 1a del T2) | `Avaluació/Autoavaluacio_coavaluacio.md` | Equip | CA5.1 (contrast) |
| **Portafoli del T2** (S5) | Pauta del diari | Docent | CA5.2 |
| **Equitat de rols i seguretat** (contínua) | `Avaluació/Full_seguiment_grup.md` | Els dos docents | CA6.1, CA6.2, TE |

**En tancar la SA:** nivells → `Avaluació/Full_progres_competencial.md` + **valoració T2**.
