# Exemple resolt (model per a l'alumnat) — SA5

> **Nota docent:** model d'una **peça funcional** ben mesurada i d'una bona **fitxa tècnica**
> de laminat. Excel·lent per comentar la importància de mesurar la realitat i de l'anàlisi
> d'errors d'impressió.

---

## 🔑 Exemple de producte: suport de mòbil de l'Ona

<figure style="margin:1.2rem 0;text-align:center">
  <img src="Recursos/imatges/exemple_SA5_suportmobil.svg" alt="Suport de mòbil imprès en 3D, vista lateral: falca amb una ranura de 12 mm a dalt on recolza el mòbil, i base ampla amb inclinació ~65°." style="width:100%;max-width:520px;background:#fff;border:1px solid var(--line);border-radius:10px;padding:.6rem">
  <figcaption style="font-size:.9rem;color:var(--ink-soft);margin-top:.4rem">Un suport de mòbil que resol un problema real: <strong>ranura de 12 mm</strong> (el mòbil amb funda en fa 11,4), <strong>base ampla</strong> i inclinació còmoda. Paret de 3 mm; imprimible en &lt; 1 h i &lt; 40 g.</figcaption>
</figure>

**Per què és un bon producte (nota 🌟, i és de Nivell 2):**

- Resol una **necessitat real** (veure vídeos sense aguantar el mòbil).
- És el **Nivell 2** del catàleg: falca amb ranura per al **seu** mòbil i forat per al cable.
- Les **mides parteixen de la realitat**: va mesurar el gruix del seu mòbil **amb funda** (11,4 mm)
  i va provar una **tira de toleràncies** de 11,6 / 11,8 / 12,0 mm: el de 12,0 entrava i no ballava.

- És **estable** (base ampla) i imprimible **sense suports** gràcies a l'orientació.
- **Compleix els límits del repte**: la primera versió trigava 2 h → la va **buidar per dins i
  reduir d'alçada** fins a baixar de l'hora. Petit i acabat!

---

## 📝 Exemple de fitxa tècnica (emplenada)
| Què | Valor |
|-----|-------|
| Problema | Aguantar el mòbil per veure vídeos |
| Objecte i nivell | 📱 Suport de mòbil · Nivell 2 |
| Mida clau | Gruix del mòbil amb funda: 11,4 mm |
| Tira de toleràncies | 11,6 (massa just) · 11,8 (just, rasca) · **12,0 ✔** → tolerància 0,6 mm |
| **Versió 2** (revisió per parelles) | En Jan em va avisar que era massa massissa → l'he buidada per dins i abaixada 15 mm |
| Gruix de paret | 3 mm |
| Alçada de capa | 0,2 mm |
| Farciment | 15 % |
| Suports | No (ben orientat) |
| Adherència (brim) | Sí |
| Temps / material | ~55 min / 26 g ✓ (límit: < 1 h, < 40 g) |
| Fitxer | `Ona_SA5_v2.stl` → carpeta de Drive de la SA |

---

## 📔 Exemple d'entrada al diari (ben feta)
> **Sessió 4:** la primera impressió es va **desenganxar** d'una cantonada (warping). Vam
> analitzar-ho: *Què ha passat?* es va aixecar una vora. *Per què?* poca adherència. *Com ho
> evito?* activar el **brim** i netejar la placa. La segona va sortir perfecta. La ranura de
> 12 mm encaixa el mòbil amb una mica de joc, just el que volia. **Evidència:** [foto de les
> dues impressions, la fallida i la bona].

**Per què és bona:** aplica la rutina **Què ha passat / Per què / Com ho evito** i demostra que
l'error és part de l'aprenentatge.

---

## ⚠️ Contraexemple
- Dissenyar "a ull" sense mesurar el mòbil → la ranura no encaixa.
- Mesurar el mòbil **sense funda** i després fer-lo servir amb funda → no hi entra.
- Saltar-se la tira i imprimir directament la peça de 26 g → si no encaixa, cal tornar-la a fer.
- Parets d'1 mm → la peça es trenca.
- Posar la peça en una orientació que necessita molts suports → més temps i pitjor acabat.
- Una peça de 3 hores d'impressió → no compleix el límit i **bloqueja la cua de tothom**.
- Fitxer «Untitled(3).stl» → ningú sap de qui és i no entra al batch.
