# Exemple resolt (model per a l'alumnat) — SA4

> **Nota docent:** model per veure un bon **medalló del rusc** (primer objecte 3D) i una bona reflexió sobre el
> pas del 2D al 3D. Comenta com es fa servir el **forat (buit)** i l'**agrupar**.

---

## 🐝 Exemple de producte: el medalló d'abella de la Laia

<figure style="margin:1.2rem 0;text-align:center">
  <img src="Recursos/imatges/exemple_SA4_medallo.svg" alt="Rajola del rusc amb un medalló d'abella en tres capes al centre: fons groc, cos de l'abella i ales, i ratlles fosques." style="width:100%;max-width:520px;background:#fff;border:1px solid var(--line);border-radius:10px;padding:.6rem">
  <figcaption style="font-size:.9rem;color:var(--ink-soft);margin-top:.4rem">Un medalló de Nivell 2 (en capes) resolt a Tinkercad: <strong>5 cossos</strong> (fons, cos, dues ales i ratlles) i <strong>1 forat</strong> (l'ull). Cap al cercle de 56 mm de la rajola i s'imprimeix pla i sense suports.</figcaption>
</figure>

**Per què és un bon producte (nota 🌟, i és de Nivell 2):**

- Parteix de **mides reals**: la Laia va mesurar el cercle de la seva rajola (56 mm) i va fer
  el medalló de **54 mm**, amb 1 mm de marge per banda.
- Combina **5 cossos** i **1 forat** en **tres capes** (3 + 2 + 1 mm): el relleu es veu de lluny.
- **9 g i 22 min** a Bambu Studio: entra sense problemes al batch de placa.
- És el **seu símbol de la SA3** (l'abella que havia gravat), ara amb volum.

---

## 📝 Exemple de fitxa (emplenada)
- **Mides de la rajola:** 100,2 mm entre costats · DM de 3,1 mm · cercle de 56 mm.
- **Nivell:** Nivell 2, en capes.
- **Cossos:** disc de 54 × 54 × 3 mm (fons) + cos de l'abella (el·lipsoide escalat, +2 mm) + dues
  ales (+2 mm) + ratlles (+1 mm).
- **Forat:** un cilindre "buit" de 3 mm per a l'ull, agrupat amb el cos.
- **Exportat:** sí → `Laia_SA4_v1.stl`, pujat a la carpeta de Drive de la SA.
- **Operació que vull practicar:** alinear les ratlles (he hagut de fer servir *Alinea*).

---

## 📔 Exemple d'entrada al diari (ben feta)
> **Pràctica 5:** he posat el disc de 54 mm i, a sobre, el cos de l'abella **elevat 3 mm** amb
> l'eix Z perquè quedés en relleu. Les ratlles les he pujat 1 mm més. L'ull el vaig fer amb un
> cilindre **buit** i després **Agrupa**. Al principi les ales estaven tortes; amb l'eina
> **Alinea** les vaig deixar simètriques. El que més m'ha sorprès és que **la vista de dalt
> enganya**: des de dalt totes les capes semblen iguals, només la vista de davant ensenya
> l'alçada. **Evidència:** [captura de dalt + de davant + foto de la rajola abans i després].

**Per què és bona:** explica el **com** (elevar en Z, buit + agrupar, alinear) amb el
vocabulari clau, parteix de mides reals i fa una reflexió honesta sobre el pas 2D→3D.

---

## ⚠️ Contraexemple
- Model massa prim (1-2 mm) → es trencarà en imprimir o en usar-lo.
- Lletres "posades a sobre" però **no agrupades** amb la base → cauen / no s'imprimeixen bé.
- Mides irreals (un medalló de 12 cm que tapa tota la rajola).
- Un medalló de 56 mm **exactes** amb un pern de 10 mm exactes: no entra (sense tolerància).
- El pern enganxat a sota del medalló, en una sola peça: no s'imprimeix sense suports. Va **a part**.
