/* Fracciones verticales dentro de los dibujos SVG de los apuntes de Biofísica.
   Regla de Javier: ninguna fracción en horizontal ("a/b"); siempre numerador arriba, raya y denominador abajo.
   Este script busca en cada <text> de los SVG las fracciones escritas con "/" y las redibuja apiladas.
   Se ejecuta al abrir el HTML (también al imprimirlo a PDF con Chrome). */
(function () {
  const NS = 'http://www.w3.org/2000/svg';
  // Barras que NO son fracciones: unidades, parejas de iones, palabras alternativas, rótulos de aparatos
  const NO_L = /^(kJ|J|cal|kcal|mEq|osmol|mOsm|mmol|mol|µF|μF|mV|V|m|km|Ω|Ag|VOLTS|TIME|A|sim|AMPc|AUTOINMUNE|INTERSTICIO|digital|túbulo|motores|ar)$/;
  const NO_R = /^(mol|L|cm|cm²|s|ms|h|div|DIV|AgCl|D|m|antiporte|GMPc|TÓXICA|SANGRE|ouabaína|intestino|sensitivos|R)$/;
  const ION = /[⁺⁻]$/;

  function runsOf(t) {
    const out = [];
    t.childNodes.forEach(n => {
      if (n.nodeType === 3) for (const ch of n.nodeValue) out.push({ ch, sub: null });
      else if (n.nodeName === 'tspan') for (const ch of n.textContent) out.push({ ch, sub: { shift: n.getAttribute('baseline-shift'), size: n.getAttribute('font-size') } });
    });
    return out;
  }
  const isStop = c => /[\s=,;:+«»<]/.test(c) || c === '\u2009' || c === '\u00a0';
  function leftOp(R, k) {
    let j = k - 1; while (j >= 0 && /\s/.test(R[j].ch)) j--;
    const end = j + 1;
    while (j >= 0) {
      const c = R[j].ch;
      if (c === ')' || c === ']') { const o = c === ')' ? '(' : '['; let d = 0; let jj = j; for (; jj >= 0; jj--) { if (R[jj].ch === c) d++; else if (R[jj].ch === o && --d === 0) break; } if (jj < 0) break; j = jj - 1; continue; }
      if (c === ',' && j > 0 && /\d/.test(R[j - 1].ch) && R[j + 1] && /\d/.test(R[j + 1].ch)) { j--; continue; }
      if (isStop(c) || c === '(' || c === '[' || c === '/') break;
      j--;
    }
    return [j + 1, end];
  }
  function rightOp(R, k) {
    let j = k + 1; while (j < R.length && /\s/.test(R[j].ch)) j++;
    const start = j;
    while (j < R.length) {
      const c = R[j].ch;
      if (c === '(' || c === '[') { const cl = c === '(' ? ')' : ']'; let d = 0; let jj = j; for (; jj < R.length; jj++) { if (R[jj].ch === c) d++; else if (R[jj].ch === cl && --d === 0) break; } if (jj >= R.length) break; j = jj + 1; continue; }
      if (c === ',' && /\d/.test((R[j - 1] || {}).ch || '') && R[j + 1] && /\d/.test(R[j + 1].ch)) { j++; continue; }
      if (isStop(c) || c === ')' || c === ']' || c === '/') break;
      j++;
    }
    while (j > start && /[.,;:]/.test(R[j - 1].ch)) j--;
    return [start, j];
  }
  const txt = a => a.map(r => r.ch).join('');
  function unwrap(a) {
    const s = txt(a);
    if (s[0] === '(' && s[s.length - 1] === ')') { let d = 0; for (let i = 0; i < s.length; i++) { d += s[i] === '(' ? 1 : s[i] === ')' ? -1 : 0; if (d === 0 && i < s.length - 1) return a; } return a.slice(1, -1); }
    return a;
  }

  function mkText(t, runs, x, y, anchor, scale) {
    const e = document.createElementNS(NS, 'text');
    for (const at of t.attributes) if (!['x', 'y', 'text-anchor', 'transform', 'dx', 'dy'].includes(at.name)) e.setAttribute(at.name, at.value);
    e.setAttribute('x', x); e.setAttribute('y', y); e.setAttribute('text-anchor', anchor);
    if (scale) e.setAttribute('font-size', scale);
    let i = 0;
    while (i < runs.length) {
      const s = runs[i].sub; let j = i; while (j < runs.length && JSON.stringify(runs[j].sub) === JSON.stringify(s)) j++;
      const piece = txt(runs.slice(i, j));
      if (s) { const sp = document.createElementNS(NS, 'tspan'); if (s.shift) sp.setAttribute('baseline-shift', s.shift); if (s.size) sp.setAttribute('font-size', s.size); sp.textContent = piece; e.append(sp); }
      else e.append(document.createTextNode(piece));
      i = j;
    }
    return e;
  }

  function convert(t) {
    if (t.closest('[data-nofrac]')) return;
    let R = runsOf(t);
    const segs = []; let last = 0, any = false;
    for (let k = 0; k < R.length; k++) {
      if (R[k].ch !== '/') continue;
      const [a, a2] = leftOp(R, k), [b1, b] = rightOp(R, k);
      const L = txt(R.slice(a, a2)).trim(), Rt = txt(R.slice(b1, b)).trim();
      if (!L || !Rt || a < last || NO_L.test(L.split(/[·\s]/).pop()) && NO_R.test(Rt) || ION.test(L) || NO_R.test(Rt) && !/^(\d|Δ|d|1)/.test(L) || L === 'Ω' || /Ω$/.test(L) && Rt === 'cm') continue;
      if (L === 'productos' && Rt === 'reactivos') { /* fracción de verdad */ }
      // exponente e^(x/y): se dibuja pequeño y subido
      let exp = false, aa = a, bb = b;
      if (a >= 2 && R[a - 1].ch === '(' && R[a - 2].ch === '^' && R[b] && R[b].ch === ')') { exp = true; aa = a - 2; bb = b + 1; }
      segs.push({ plain: R.slice(last, aa) });
      segs.push({ num: unwrap(R.slice(a, a2)), den: unwrap(R.slice(b1, b)), exp });
      last = bb; k = bb - 1; any = true;
    }
    if (!any) return;
    segs.push({ plain: R.slice(last) });
    const cs = getComputedStyle(t);
    const fs = parseFloat(cs.fontSize) || 12;
    const anchor = cs.textAnchor || 'start';
    const x = parseFloat(t.getAttribute('x')) || 0, y = parseFloat(t.getAttribute('y')) || 0;
    const g = document.createElementNS(NS, 'g');
    if (t.getAttribute('transform')) g.setAttribute('transform', t.getAttribute('transform'));
    t.replaceWith(g);
    const color = cs.fill && cs.fill !== 'none' ? cs.fill : '#222';
    const pad = fs * 0.18;
    const items = [];
    for (const s of segs) {
      if (s.plain) { if (!s.plain.length) continue; const e = mkText(t, s.plain, 0, y, 'start'); g.append(e); items.push({ e, w: e.getComputedTextLength() }); }
      else {
        const sz = s.exp ? fs * 0.72 : fs;
        const n = mkText(t, s.num, 0, 0, 'middle', s.exp ? sz : null), d = mkText(t, s.den, 0, 0, 'middle', s.exp ? sz : null);
        g.append(n, d);
        const w = Math.max(n.getComputedTextLength(), d.getComputedTextLength()) + 2 * pad;
        const ln = document.createElementNS(NS, 'line'); g.append(ln);
        items.push({ frac: true, n, d, ln, w: w + pad, wf: w, sz, exp: s.exp });
      }
    }
    const W = items.reduce((s, i) => s + i.w, 0);
    let cx = anchor === 'middle' ? x - W / 2 : anchor === 'end' ? x - W : x;
    for (const it of items) {
      if (!it.frac) { it.e.setAttribute('x', cx); cx += it.w; continue; }
      const mid = cx + it.w / 2;
      const bar = it.exp ? y - fs * 0.95 : y - fs * 0.32;
      const hasSub = el => !!el.querySelector('tspan[baseline-shift]');
      it.n.setAttribute('x', mid); it.n.setAttribute('y', bar - it.sz * (hasSub(it.n) ? 0.42 : 0.22));
      it.d.setAttribute('x', mid); it.d.setAttribute('y', bar + it.sz * 0.86);
      it.ln.setAttribute('x1', mid - it.wf / 2); it.ln.setAttribute('x2', mid + it.wf / 2);
      it.ln.setAttribute('y1', bar); it.ln.setAttribute('y2', bar);
      it.ln.setAttribute('stroke', color); it.ln.setAttribute('stroke-width', Math.max(0.8, fs / 14));
      cx += it.w;
    }
  }
  function run() {
    // subíndices de los dibujos: Chrome los baja demasiado al imprimir
    document.querySelectorAll('svg tspan[baseline-shift="sub"]').forEach(t => t.setAttribute('baseline-shift', '-0.22em'));
    document.querySelectorAll('svg text').forEach(t => { try { convert(t); } catch (e) {} }); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run); else run();
})();
