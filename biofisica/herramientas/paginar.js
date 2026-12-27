/* Paginador de los apuntes (A4). Reglas:
   1. Todo va en su orden: nunca se adelanta texto por delante de un dibujo.
   2. Nada se parte: ni párrafo, ni fórmula, ni recuadro, ni dibujo.
   3. Cada punto (h2) empieza en página nueva (salvo que la anterior quedara a medias); la primera página es solo título + índice.
   4. Cada apartado (h3) va pegado a su texto de entrada y a su primer dibujo: si no cabe
      entero en lo que queda de página, pasa entero a la siguiente.
   4b. Un párrafo seguido de un dibujo va siempre en la misma página que el dibujo.
   6. Si un bloque no cabe y la página quedaría con más de un tercio en blanco, primero se
      reducen sus dibujos y, si no basta, el bloque se parte (lo que quepa se queda).
   5. El hueco que queda al final de una página se rellena agrandando los dibujos de esa
      página; si aún sobra un poco, se reparte el aire entre los bloques.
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

    Array.prototype.slice.call(body.querySelectorAll('div.bloque')).forEach(function (b) {
      while (b.firstChild) b.parentNode.insertBefore(b.firstChild, b);
      b.parentNode.removeChild(b);
    });
    var units = Array.prototype.slice.call(body.children).filter(function (e) {
      return !/^(SCRIPT|STYLE|LINK|META)$/.test(e.tagName) && !e.classList.contains('pagina');
    });
    units.forEach(function (u) { body.removeChild(u); });
    var scripts = Array.prototype.slice.call(body.children);

    function esLeer(u) { return u && u.tagName === 'P' && /^\s*<b>C[oó]mo le/.test(u.innerHTML); }
    function isHead(u) { return /^H[1-4]$/.test(u.tagName); }
    function isFig(u) { return u.tagName === 'FIGURE'; }
    function isFloat(u) {
      return isFig(u) || u.tagName === 'TABLE' || /\b(caja|pend|cero|prob|indice)\b/.test(u.className);
    }

    // ---- bloques ----
    // Una explicación es todo el texto que va hasta su dibujo (incluido): no se separa.
    // Un apartado (h3) va con su explicación entera; sin dibujo, con todo su texto.
    function dosPuntos(u) { return u && /^(P|DIV)$/.test(u.tagName) && /:\s*$/.test(u.textContent); }
    var blocks = [], i = 0;
    while (i < units.length) {
      var u = units[i];
      if (u.tagName === 'H2' || u.tagName === 'H1') {
        blocks.push({ items: [u], h2: u.tagName === 'H2' }); i++;
        continue;
      }
      var g = [u], k = i + 1;
      if (!isFig(u) || esLeer(units[k])) {
        while (k < units.length && !/^H[1-3]$/.test(units[k].tagName)) {
          var x = units[k];
          g.push(x); k++;
          if (isFig(x) && !esLeer(units[k])) break;
        }
        // si no se llegó a ningún dibujo, el texto suelto se queda hasta el siguiente apartado
      }
      blocks.push({ items: g, sub: isHead(u), alt: [u, units[i + 1]].filter(Boolean) });
      i = k;
    }
    // un h2 siempre va con el bloque que le sigue
    for (var b = blocks.length - 2; b >= 0; b--) {
      if (blocks[b].h2) {
        var nx = blocks[b + 1];
        blocks[b] = { items: blocks[b].items.concat(nx.items), h2: true, alt: blocks[b].items.concat(nx.alt || nx.items.slice(0, 1)) };
        blocks.splice(b + 1, 1);
      }
    }

    // ---- paginado ----
    var page, pages = [];
    function newPage(finSeccion) {
      if (page) page._fin = !!finSeccion;
      page = document.createElement('div');
      page.className = 'pagina';
      page.style.cssText = 'height:' + H + 'px;overflow:hidden;break-after:page;page-break-after:always;display:flow-root';
      body.insertBefore(page, scripts[0] || null);
      page._bloques = [];
      pages.push(page);
    }
    function fits() { return page.scrollHeight <= H + 0.5; }
    function put(list) {
      list.forEach(function (x) { page.appendChild(x); });
      if (fits()) return true;
      list.forEach(function (x) { page.removeChild(x); });
      return false;
    }
    function empty() { return page.children.length === 0; }
    function escala(fig, f) {
      fig.querySelectorAll('svg, img').forEach(function (el) {
        if (el._w0 === undefined) el._w0 = el.getBoundingClientRect().width;
        el.style.width = Math.max(el._w0 * f, Math.min(el._w0, 400)) + 'px'; el.style.maxWidth = 'none'; el.style.maxHeight = 'none'; el.style.height = 'auto';
      });
    }
    function reducirHasta(list, min) {   // reduce los dibujos del bloque hasta que quepa
      var figs = list.filter(isFig);
      if (!figs.length) return false;
      list.forEach(function (x) { page.appendChild(x); });
      for (var f = 0.95; f >= min - 1e-6; f -= 0.05) {
        figs.forEach(function (x) { escala(x, f); });
        if (fits()) { figs.forEach(function (x) { x._f = f; }); return true; }
      }
      figs.forEach(function (x) { escala(x, 1); });
      list.forEach(function (x) { page.removeChild(x); });
      return false;
    }
    function encajar(list, min) {   // encoge todos los dibujos de la página + los del bloque
      list.forEach(function (x) { page.appendChild(x); });
      var figs = Array.prototype.filter.call(page.children, isFig);
      if (!figs.length) { list.forEach(function (x) { page.removeChild(x); }); return false; }
      var base = figs.map(function (x) { return x._f || 1; });
      for (var f = 0.97; f >= min - 1e-6; f -= 0.03) {
        figs.forEach(function (x, n) { escala(x, Math.min(base[n], f)); });
        if (fits()) { figs.forEach(function (x, n) { x._f = Math.min(base[n], f); }); return true; }
      }
      figs.forEach(function (x, n) { escala(x, base[n]); });
      list.forEach(function (x) { page.removeChild(x); });
      return false;
    }
    function colocar(list) {
      if (put(list) || reducirHasta(list, 0.6)) { page._bloques.push(list); return true; }
      return false;
    }

    function usado() {
      if (empty()) return 0;
      return page.lastElementChild.getBoundingClientRect().bottom - page.getBoundingClientRect().top;
    }
    // parte un bloque cuando dejaría media página en blanco: lo que quepa se queda aquí;
    // nunca termina en un título, y el párrafo que presenta un dibujo se va con él (salvo último recurso)
    function partir(items, estricto, antesFig) {
      for (var c = items.length - 1; c >= 1; c--) {
        if (isHead(items[c - 1])) continue;
        if (isHead(items[0]) && (c < 2 || c === 2 && (estricto || items[1].textContent.length < 300))) continue;   // un título con una sola línea no se queda solo al pie
        if (dosPuntos(items[c - 1])) continue;
        if (!items.slice(0, c).some(function (x) { return x.textContent.trim() || x.querySelector('svg,img'); })) continue;
        if (esLeer(items[c]) || isFig(items[c]) && !antesFig) continue;
        if (antesFig && !isFig(items[c])) continue;   // aquí solo se corta justo antes del dibujo
        if (estricto && !(isFloat(items[c - 1]) || /^\s*<b>/.test(items[c].innerHTML || ''))) continue;
        var pre = items.slice(0, c);
        if (put(pre)) {
          // un corte «bonito» que deja la página medio vacía no compensa: mejor otro corte
          if (estricto && usado() < H * 0.6 || antesFig && usado() < H * 0.7) { pre.forEach(function (x) { page.removeChild(x); }); return null; }
          page._bloques.push(pre); return items.slice(c);
        }
      }
      return null;
    }

    newPage();
    blocks.forEach(function (bl) {
      // un punto nuevo empieza página, salvo que la anterior se quede a medias (más de media página en blanco)
      if (bl.h2 && !empty() && usado() > H * 0.7) newPage(true);
      else if (bl.h2 && !empty()) bl.items[0].style.marginTop = '9mm';
      if (colocar(bl.items)) return;
      var items = bl.items;
      // regla 6: no dejar huecos grandes. Se encogen a la vez los dibujos de la página y los del
      // bloque que llega; si no basta, el bloque se parte.
      if (!empty() && usado() < H * 0.8) {
        if (encajar(items, 0.6)) { page._bloques.push(items); return; }
        // si al pasar de página quedaría media página en blanco, se encogen más los dibujos
        if (usado() < H * 0.6 && encajar(items, 0.4)) { page._bloques.push(items); return; }
        // primero: el texto rellena esta página y su dibujo abre la siguiente;
        // si no, se corta por un buen sitio (antes de un párrafo en negrita o tras un dibujo)
        var u0 = usado();
        var resto = partir(items, false, true) || (u0 < H * 0.7 ? partir(items, true) : null) || (u0 < H * 0.6 ? partir(items, false) : null);
        if (resto) items = resto;
      }
      if (!empty()) {
        newPage(false);
        if (colocar(items)) return;
      }
      // en página nueva, antes de partir la explicación se encogen más sus dibujos
      if (reducirHasta(items, 0.45)) { page._bloques.push(items); return; }
      // no cabe ni en una página entera: se corta por el mejor sitio (antes de un subapartado
      // en negrita o después de un dibujo); solo si no hay ninguno, se separa en piezas
      var piezas = items.slice();
      while (empty()) {
        var r2 = partir(piezas, false, true) || partir(piezas, true) || partir(piezas, false);
        if (!r2) break;
        newPage(false);
        piezas = r2;
        if (colocar(piezas) || reducirHasta(piezas, 0.45)) { page._bloques.push(piezas); return; }
      }
      while (piezas.length) {
        var x = piezas.shift();
        if (colocar([x])) continue;
        if (!empty()) { newPage(false); if (colocar([x])) continue; }
        if (!reducirHasta([x], 0.4)) { page.appendChild(x); page._bloques.push([x]); }
      }
    });
    page._fin = true;

    // ---- final de punto con muy poco: se intenta meter en la página anterior reduciendo sus dibujos ----
    for (var q = 1; q < pages.length; q++) {
      var pg = pages[q], prev = pages[q - 1];
      if (!pg._fin || prev._fin || !pg.children.length) continue;
      var ult = pg.lastElementChild; if (ult.getBoundingClientRect().bottom - pg.getBoundingClientRect().top > H * 0.35) continue;
      var hijos = Array.prototype.slice.call(pg.children);
      page = prev;
      hijos.forEach(function (x) { prev.appendChild(x); });
      var figsP = Array.prototype.filter.call(prev.children, isFig), ok = fits();
      for (var f3 = 0.97; !ok && f3 >= 0.6 && figsP.length; f3 -= 0.03) {
        figsP.forEach(function (fg) { escala(fg, f3); });
        ok = fits();
      }
      if (ok) {
        prev._bloques = prev._bloques.concat(pg._bloques); prev._fin = true;
        pg.parentNode.removeChild(pg); pages.splice(q, 1); q--;
      } else {
        figsP.forEach(function (fg) { escala(fg, 1); });
        hijos.forEach(function (x) { pg.appendChild(x); });
      }
    }

    // ---- rellenar huecos ----
    pages.forEach(function (p) {
      page = p;
      if (!p.children.length) return;
      var figs = Array.prototype.filter.call(p.children, isFig);
      var inner = p.clientWidth;
      // límite de cada figura: que su contenido no pase del ancho de la página
      var fmax = 1.8;
      figs.forEach(function (fg) {
        var els = fg.querySelectorAll('svg, img');
        if (!els.length) return;
        var l = 1e9, r = -1e9;
        els.forEach(function (el) { var bb = el.getBoundingClientRect(); l = Math.min(l, bb.left); r = Math.max(r, bb.right); });
        var cs = getComputedStyle(fg);
        var disp = inner - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight) - parseFloat(cs.borderLeftWidth) * 2 - 4;
        fmax = Math.min(fmax, disp / Math.max(1, r - l));
      });
      if (figs.length && fmax > 1.02) {
        var lo = 1, hi = fmax;
        for (var n = 0; n < 12; n++) {
          var mid = (lo + hi) / 2;
          figs.forEach(function (fg) { escala(fg, mid * (fg._f || 1)); });
          if (fits()) lo = mid; else hi = mid;
        }
        figs.forEach(function (fg) { escala(fg, lo * (fg._f || 1)); });
      }
      // seguridad: si por lo que sea se pasa, se reducen los dibujos de la página hasta que quepa
      if (!fits()) {
        var todas = Array.prototype.filter.call(p.children, isFig);
        var f2 = 1;
        while (!fits() && f2 > 0.5 && todas.length) {
          f2 -= 0.03;
          todas.forEach(function (fg) {
            fg.querySelectorAll('svg, img').forEach(function (el) {
              var w = el.getBoundingClientRect().width;
              if (el._wb === undefined) el._wb = w;
              el.style.width = (el._wb * f2) + 'px'; el.style.maxWidth = 'none'; el.style.maxHeight = 'none'; el.style.height = 'auto';
            });
          });
        }
      }
      // aire repartido entre bloques (solo en páginas que siguen dentro del mismo punto)
      if (p._fin) return;
      var bls = p._bloques;
      if (bls.length < 2) return;
      var esp = [];
      for (var k = 1; k < bls.length; k++) {
        var sp = document.createElement('div');
        sp.style.height = '0px';
        p.insertBefore(sp, bls[k][0]);
        esp.push(sp);
      }
      var lo2 = 0, hi2 = Math.min(H * 0.035, H * 0.15 / esp.length);
      for (var m = 0; m < 12; m++) {
        var md = (lo2 + hi2) / 2;
        esp.forEach(function (s) { s.style.height = md + 'px'; });
        if (fits()) lo2 = md; else hi2 = md;
      }
      esp.forEach(function (s) { s.style.height = lo2 + 'px'; });
    });

    // números de página en el índice
    var h2s = [];
    pages.forEach(function (p, n) { p.querySelectorAll('h2').forEach(function () { h2s.push(n + 1); }); });
    document.querySelectorAll('.indice li .pg').forEach(function (el, n) { if (h2s[n]) el.textContent = h2s[n]; });

    var last = pages[pages.length - 1];
    last.style.breakAfter = 'auto'; last.style.pageBreakAfter = 'auto'; last.style.height = 'auto';
    pages.forEach(function (p) {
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
