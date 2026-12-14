/* Atles del T2 · panell de plànol de les pàgines de SA4-SA6 (format portat de Robòtica).
   El panell (aside.escenari) ja ve generat per build_web.py: plànol del rusc + índex de la SA.
   Aquest script, a les pràctiques i en pantalla ampla, mostra al plànol la imatge del pas que
   llegeixes. Un pas sense imatge hereta la de l'anterior; si encara no n'hi ha cap, s'hi veu el
   plànol amb «Ets aquí». Al mòbil el panell queda a dalt, amb l'índex plegat. */
(function () {
  "use strict";
  var esc = document.querySelector("aside.escenari");
  if (!esc || !window.matchMedia) return;
  var ample = window.matchMedia("(min-width: 1100px)");
  var esPractica = esc.hasAttribute("data-practica");
  var blocs = Array.prototype.slice.call(esc.querySelectorAll(".atles-bloc"));

  // Al mòbil, l'índex plegat (el contingut és més important que la navegació)
  function obreIndex() {
    blocs.forEach(function (d) {
      if (!ample.matches) d.open = false;
      else if (!esPractica) d.open = d.querySelector("summary").textContent.indexOf("Docent") < 0;
    });
  }

  var passos = Array.prototype.slice.call(document.querySelectorAll(".atles-cos section.pas"));
  if (!esPractica || !passos.length) {
    obreIndex();
    if (ample.addEventListener) ample.addEventListener("change", obreIndex);
    return;
  }

  var vista = esc.querySelector(".esc-vista");
  var planol = vista.firstElementChild;          // el plànol amb «Ets aquí»
  var etPas = esc.querySelector(".esc-pas");
  var etPasInicial = etPas.textContent;
  var etFull = esc.querySelector(".esc-full");
  var etFullInicial = etFull.textContent;

  var darrer = null;
  var media = passos.map(function (p) {
    var m = p.querySelector("img");
    if (m) { darrer = m; m.classList.add("a-escenari"); }
    return m || darrer;
  });

  var actual = -1;
  function mostra(i) {
    if (i === actual) return;
    actual = i;
    passos.forEach(function (p, j) { p.classList.toggle("actiu", i === j); });
    var h = passos[i].querySelector("h3");
    etPas.textContent = h ? h.textContent.trim() : etPasInicial;
    etFull.textContent = (i + 1) + " / " + passos.length;
    while (vista.firstChild) vista.removeChild(vista.firstChild);
    var m = media[i];
    if (m) {
      var copia = m.cloneNode(true);
      copia.classList.remove("a-escenari");
      vista.appendChild(copia);
    } else if (planol) {
      vista.appendChild(planol);
    }
  }

  // El pas actiu és el que travessa la franja del 30-35 % superior de la finestra
  var io = new IntersectionObserver(function (entrades) {
    var vis = entrades.filter(function (e) { return e.isIntersecting; });
    if (vis.length && ample.matches) mostra(passos.indexOf(vis[0].target));
  }, { rootMargin: "-30% 0px -65% 0px" });

  function activa() {
    obreIndex();
    if (ample.matches) {
      document.body.classList.add("amb-passos");
      passos.forEach(function (p) { io.observe(p); });
      var desti = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1)));
      var iDesti = -1;
      passos.forEach(function (p, j) { if (desti && (p === desti || p.contains(desti))) iDesti = j; });
      actual = -1;
      mostra(iDesti >= 0 ? iDesti : 0);
    } else {
      document.body.classList.remove("amb-passos");
      passos.forEach(function (p) { io.unobserve(p); p.classList.remove("actiu"); });
      while (vista.firstChild) vista.removeChild(vista.firstChild);
      if (planol) vista.appendChild(planol);
      etPas.textContent = etPasInicial;
      etFull.textContent = etFullInicial;
      actual = -1;
    }
  }
  passos.forEach(function (p, i) {
    p.addEventListener("click", function () { if (ample.matches) mostra(i); });
  });
  if (ample.addEventListener) ample.addEventListener("change", activa);
  else if (ample.addListener) ample.addListener(activa);
  activa();
})();
