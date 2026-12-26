/* Paginador de los apuntes: reparte el contenido en páginas A4 llenas, sin partir nada.
   - Ningún párrafo, fórmula, recuadro, tabla ni dibujo se parte entre dos páginas.
   - Los títulos nunca se quedan solos al final de una página (van con lo que sigue).
   - Si un dibujo o recuadro no cabe en el hueco que queda, ese hueco se rellena con el texto
     que viene detrás, y el dibujo pasa arriba de la página siguiente (como en los libros).
     Si casi cabe, se reduce un poco para que entre.
   Se ejecuta al cargar, antes de imprimir. */
(function () {
  function run() {
    var body = document.body;
    body.style.margin = '0'; body.style.padding = '0'; body.style.width = '170mm';
    var probe = document.createElement('div');
    probe.style.cssText = 'height:250mm;position:absolute;visibility:hidden';
    body.appendChild(probe);
    var H = probe.getBoundingClientRect().height;
    body.removeChild(probe);

    // deshacer agrupaciones previas
    Array.prototype.slice.call(body.querySelectorAll('div.bloque')).forEach(function (b) {
      while (b.firstChild) b.parentNode.insertBefore(b.firstChild, b);
      b.parentNode.removeChild(b);
    });
    var units = Array.prototype.slice.call(body.children).filter(function (e) {
      return !/^(SCRIPT|STYLE|LINK|META)$/.test(e.tagName) && !e.classList.contains('pagina');
    });
    units.forEach(function (u) { body.removeChild(u); });
    var scripts = Array.prototype.slice.call(body.children);

    function isHead(u) { return /^H[1-4]$/.test(u.tagName); }
    function isFloat(u) {
      return u.tagName === 'FIGURE' || u.tagName === 'TABLE' ||
        /\b(caja|pend|cero|prob|indice)\b/.test(u.className);
    }
    function isText(u) { return /^(P|UL|OL)$/.test(u.tagName) || /\bformula\b/.test(u.className); }

    var page;
    function newPage() {
      page = document.createElement('div');
      page.className = 'pagina';
      page.style.cssText = 'height:' + H + 'px;overflow:hidden;break-after:page;page-break-after:always;display:flow-root';
      body.insertBefore(page, scripts[0] || null);
    }
    function fits() { return page.scrollHeight <= H + 0.5; }
    function put(list) {
      list.forEach(function (u) { page.appendChild(u); });
      if (fits()) return true;
      list.forEach(function (u) { page.removeChild(u); });
      return false;
    }
    function empty() { return page.children.length === 0; }
    function shrink(u, min) {   // reduce un dibujo hasta que quepa (no menos de min)
      var el = u.querySelector('svg, img');
      if (!el) return false;
      page.appendChild(u);
      var w0 = el.getBoundingClientRect().width;
      for (var f = 0.95; f >= min - 1e-6; f -= 0.05) {
        el.style.maxWidth = (w0 * f) + 'px'; el.style.width = (w0 * f) + 'px';
        if (fits()) return true;
      }
      el.style.maxWidth = ''; el.style.width = '';
      page.removeChild(u);
      return false;
    }
    function forcePut(u) {      // en página vacía: si aun así no cabe, se reduce lo necesario
      page.appendChild(u);
      if (fits()) return;
      page.removeChild(u);
      if (!shrink(u, 0.4)) page.appendChild(u);
    }

    newPage();
    var i = 0;
    while (i < units.length) {
      var u = units[i];
      if (isHead(u)) {
        // cada punto (h2) empieza en página nueva; el índice queda solo en la primera
        if (u.tagName === 'H2' && !empty()) newPage();
        // el título va con lo siguiente (y si lo siguiente es otro título, con el siguiente también)
        var g = [u], k = i + 1;
        while (k < units.length && isHead(units[k])) { g.push(units[k]); k++; }
        if (k < units.length) g.push(units[k]);
        var next = units[k];
        if (put(g)) { i = k + 1; continue; }
        // ¿cabe el título con el dibujo un poco reducido?
        if (next && isFloat(next) && put(g.slice(0, -1))) {
          if (shrink(next, 0.8)) { i = k + 1; continue; }
          // si no: título + el texto que va detrás del dibujo, y el dibujo arriba de la página siguiente
          var jj = k + 1, puestos = [];
          while (jj < units.length && isText(units[jj]) && put([units[jj]])) { puestos.push(units[jj]); jj++; }
          if (puestos.length) {
            newPage(); forcePut(next);
            units.splice(i, jj - i);
            continue;
          }
          g.slice(0, -1).forEach(function (x) { page.removeChild(x); });
        }
        if (!empty()) newPage();
        g.forEach(function (x) { page.appendChild(x); });
        if (!fits()) { page.removeChild(g[g.length - 1]); forcePut(g[g.length - 1]); }
        i = k + 1; continue;
      }
      if (put([u])) { i++; continue; }
      if (isFloat(u)) {
        if (u.tagName === 'FIGURE' && shrink(u, 0.82)) { i++; continue; }
        // rellenar el hueco con el texto que sigue, y el dibujo a la página siguiente
        var j = i + 1;
        while (j < units.length && isText(units[j]) && put([units[j]])) j++;
        newPage();
        forcePut(u);
        units.splice(i, j - i);          // quita u y los textos ya colocados
        units.splice(i, 0);              // (nada más que mover)
        continue;
      }
      // texto que no cabe: a la página siguiente
      if (!empty()) newPage();
      forcePut(u);
      i++;
    }
    // la última página sin salto ni altura fija
    page.style.breakAfter = 'auto'; page.style.pageBreakAfter = 'auto'; page.style.height = 'auto';
    Array.prototype.slice.call(body.querySelectorAll('.pagina')).forEach(function (p) {
      p.style.overflow = 'visible';
      if (!p.children.length) p.parentNode.removeChild(p);
    });
    document.documentElement.setAttribute('data-paginado', '1');
  }
  function go() {
    var f = document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve();
    f.then(function () { setTimeout(run, 50); });
  }
  if (document.readyState === 'complete') go(); else window.addEventListener('load', go);
})();
