// Dibuja los bloques ```mermaid del libro sin preprocesador de mdBook.
//
// mdBook convierte cada bloque en <pre><code class="language-mermaid">. Este
// script los busca y, solo si la página tiene alguno, carga js/mermaid.min.js
// (guardada en el repositorio, sin depender de un CDN). El diagrama se vuelve
// a dibujar si el lector cambia entre tema claro y oscuro.
(function () {
  "use strict";

  var TEMAS_OSCUROS = ["navy", "coal", "ayu"];
  var ESPERA_MAXIMA_MS = 10000; // tiempo de carga de la biblioteca antes de mostrar el código
  var bloques = [];

  function temaOscuro() {
    var clases = document.documentElement.classList;
    return TEMAS_OSCUROS.some(function (t) { return clases.contains(t); });
  }

  function prepararBloques() {
    var codigos = document.querySelectorAll("pre > code.language-mermaid");
    codigos.forEach(function (code) {
      var pre = code.parentElement;
      var fuente = code.textContent;
      var contenedor = document.createElement("div");
      contenedor.className = "mermaid";
      contenedor.textContent = fuente;
      pre.classList.add("mermaid-fuente");
      pre.insertAdjacentElement("afterend", contenedor);
      bloques.push({ pre: pre, contenedor: contenedor, fuente: fuente });
    });
    return bloques.length > 0;
  }

  // Los dibujos se encadenan: si el lector cambia de tema dos veces seguidas,
  // el segundo espera al primero y el resultado final corresponde al tema vigente.
  // Si un dibujo falla, se atiende el error y la cola sigue disponible.
  var cola = Promise.resolve();

  function dibujar() {
    cola = cola.then(dibujarAhora).catch(mostrarFuentesFallidas);
  }

  function dibujarAhora() {
    window.mermaid.initialize({
      startOnLoad: false,
      securityLevel: "antiscript", // permite enlaces click sin ejecutar scripts
      theme: temaOscuro() ? "dark" : "default",
      fontFamily: "inherit",
      flowchart: { htmlLabels: true, curve: "basis" },
    });
    bloques.forEach(function (b) {
      b.contenedor.hidden = false;
      b.pre.classList.add("mermaid-fuente");
      b.contenedor.removeAttribute("data-processed");
      b.contenedor.innerHTML = "";
      b.contenedor.textContent = b.fuente;
    });
    return window.mermaid.run({ nodes: bloques.map(function (b) { return b.contenedor; }) });
  }

  // Si Mermaid no pudo dibujar un diagrama (por ejemplo, por un error de
  // sintaxis), ese diagrama vuelve a mostrar su código fuente; los demás quedan.
  function mostrarFuentesFallidas(error) {
    bloques.forEach(function (b) {
      var svg = b.contenedor.querySelector("svg");
      var fallo = !svg || svg.getAttribute("aria-roledescription") === "error";
      b.contenedor.hidden = fallo;
      if (fallo) b.pre.classList.remove("mermaid-fuente");
    });
    if (window.console) console.warn("Mermaid no pudo dibujar un diagrama:", error);
  }

  // Si la biblioteca no carga, o tarda demasiado, se vuelve a mostrar el código
  // fuente con su formato. Si llega después, dibujarAhora oculta de nuevo el código.
  function mostrarFuentes() {
    bloques.forEach(function (b) {
      b.contenedor.hidden = true;
      b.pre.classList.remove("mermaid-fuente");
    });
  }

  function cargarBiblioteca(listo) {
    var raiz = typeof path_to_root === "string" ? path_to_root : "";
    var script = document.createElement("script");
    script.src = raiz + "js/mermaid.min.js";
    var espera = setTimeout(mostrarFuentes, ESPERA_MAXIMA_MS);
    script.onload = function () { clearTimeout(espera); listo(); };
    script.onerror = function () { clearTimeout(espera); mostrarFuentes(); };
    document.head.appendChild(script);
  }

  function iniciar() {
    if (!prepararBloques()) return;
    cargarBiblioteca(function () {
      dibujar();
      var temaPrevio = temaOscuro();
      new MutationObserver(function () {
        var ahora = temaOscuro();
        if (ahora !== temaPrevio) {
          temaPrevio = ahora;
          dibujar();
        }
      }).observe(document.documentElement, { attributes: true, attributeFilter: ["class"] });
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", iniciar);
  } else {
    iniciar();
  }
})();
