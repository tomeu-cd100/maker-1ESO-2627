# Exemple resolt (model per a l'alumnat) — SA6

> **Nota docent:** model d'un repte **en equip** per a un usuari real, amb les tres novetats de
> la SA6: **requisits amb números** (full de proves), **contracte d'interfície** validat amb una
> proveta i un **mecanisme**. Posa el focus en la prova amb l'usuari i en l'impacte demostrat.

---

## 🔑 Exemple de producte: el calendari giratori de P5

<figure style="margin:1.2rem 0;text-align:center">
  <img src="Recursos/imatges/sa6_exemple_calendari.svg" alt="Calendari giratori de quatre peces: una base quadrada, una roda blava amb els dies de la setmana que gira sobre el pern de la base, una fletxa que marca el dia i un penjador; al costat, el contracte d'interfície amb les mides." style="width:100%;max-width:620px;background:#fff;border:1px solid var(--line);border-radius:10px;padding:.6rem">
  <figcaption style="font-size:.9rem;color:var(--ink-soft);margin-top:.4rem">Quatre peces, quatre persones i un <strong>mecanisme</strong> (Nivell 1, gir amb pern). Les peces encaixen perquè tots han seguit el <strong>contracte</strong>.</figcaption>
</figure>

**Per què és un bon producte (nota 💪, amb un mecanisme de Nivell 1):**

- És per a un **usuari real**: la mestra de P5 i els seus alumnes. Cada matí, un nen gira la roda
  i marca el dia.
- Els **requisits porten números** i s'han provat amb els nens.
- Cada membre ha fet **la seva peça sol**. Les peces han encaixat el dia d'integració perquè
  tothom ha seguit el **contracte v2**.
- L'**impacte es demostra**: abans de la millora, 4 de 5 nens giraven la roda; després, 5 de 5.

---

## 📝 Exemple de fitxa d'equip (emplenada)

**Usuari:** la Marta, mestra de P5, i els seus alumnes (5 anys).
**Mecanisme:** Nivell 1, gir amb pern (la roda dels dies).
**Peces:** ① base amb el pern (Lia) · ② roda (Èric) · ③ fletxa amb clip (Jana) · ④ penjador (Nil).

### 📋 Full de proves

| # | Requisit (amb número) | Prova | Amb l'usuari | Després de la millora |
|---|---|---|:---:|:---:|
| 1 | Un nen de 5 anys la fa girar **amb un dit** | 5 nens ho proven: passa si ho fan tots 5 | ✘ 4 de 5 | ✔ 5 de 5 |
| 2 | Es llegeix des de **2 metres** | La Marta ho llegeix des de la seva taula | ✔ | ✔ |
| 3 | Aguanta **20 girs** sense que la roda surti | Girem 20 vegades | ✔ | ✔ |
| R | Cap peça fa menys de **30 mm** (no s'han de poder empassar) | Ho mesurem amb el peu de rei | ✔ | ✔ |

### 📐 Contracte d'interfície

| Unió | Tipus | Peça A | Peça B | Mida | Tolerància | Proveta | v2 | Integració |
|---|---|---|---|---|---|:---:|---|:---:|
| base ↔ roda | gir amb pern | base amb el pern a sobre (Lia) | roda: forat (Èric) | pern Ø 8,0 | roda 8,4 (gira) | ✘ la roda frega | roda **8,6** | ✔ |
| roda ↔ fletxa | clip | roda: vora de 3 mm (Èric) | fletxa (Jana) | vora 3,0 | clip obert a 3,2 | ✔ | = | ✔ |
| base ↔ penjador | ranura | base (Lia) | penjador (Nil) | 3,0 | ranura 3,4 | ✔ | = | ✔ |

El pern **no és una peça solta**: és part de la base. Així ningú el perd i cap peça petita no es pot
empassar (la restricció R).

---

## 📔 Exemple d'entrada al diari (ben feta)
> **Sessió 2:** a la proveta, la roda fregava amb el forat de 8,4 mm. Vam canviar el contracte a
> **8,6 mm** i ho vam dir a tot l'equip. **Sessió 4:** el dia d'integració, les 3 unions van
> encaixar a la primera! Amb els nens de P5, un no podia fer girar la roda amb un dit (4 de 5:
> ✘). *Què ha passat?* La roda era llisa i el dit rellisca. *Què canviem?* Hi afegim 10 relleus
> d'1 mm a la vora. **Sessió 5:** amb la roda nova, 5 de 5 ✔. **Evidència:** [foto de la
> proveta, foto del full de proves i vídeo d'un nen girant la roda].

**Per què és bona:** fa servir els números del contracte i del full de proves, explica el cicle
**prova → què ha passat → què canviem → torna a provar**, i demostra l'impacte amb un abans i
un després.

---

## ⚠️ Contraexemple
- Requisits sense número («ha de ser fàcil») → al final no es pot dir si funciona.
- Cadascú fa el seu encaix «a ull», sense contracte → el dia d'integració res no encaixa.
- Saltar-se la proveta → si una unió falla, cal tornar a imprimir totes les peces.
- Un mecanisme que no fa res útil (una tapa que no tapa res) → no millora la solució.
- No tornar a provar després de la millora → l'impacte és una opinió, no un fet.
