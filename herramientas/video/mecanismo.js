// Escenas «mecanismo»: animación molecular (membrana, núcleo, moléculas que se mueven, se unen y se fosforilan).
// Coordenadas lógicas: lienzo de 1200 × 600 (se escala al hueco de la escena).
"use strict";
(function () {
  const NS = "http://www.w3.org/2000/svg";
  const PAL = {
    verde: ["#2e7d5b", "#bfe5d2"], morado: ["#6a3fa0", "#dccbf2"], naranja: ["#e0761a", "#fcd3a8"],
    azul: ["#2f6fb0", "#c4dbf3"], rojo: ["#c8443a", "#f6c6c0"], amarillo: ["#b88a00", "#ffd23f"],
    rosa: ["#b8407e", "#f6cde3"], gris: ["#6b6f78", "#e3e3df"], turquesa: ["#13837f", "#bfe9e6"],
  };
  const col = c => PAL[c] || PAL.azul;
  const el = (tag, at, padre) => { const e = document.createElementNS(NS, tag); for (const k in at) e.setAttribute(k, at[k]); if (padre) padre.appendChild(e); return e; };
  const ease = x => x <= 0 ? 0 : x >= 1 ? 1 : (x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);

  // ---------- formas de moléculas (dibujadas centradas en 0,0) ----------
  function texto(g, s, x, y, tam, color, peso) {
    const t = el("text", { x, y, "text-anchor": "middle", "dominant-baseline": "middle", "font-family": "Nunito", "font-weight": peso || 800, "font-size": tam || 18, fill: color || "#1f2430" }, g);
    t.textContent = s; return t;
  }
  const FORMAS = {
    citocina(g, rc, a, s) { // haz de cuatro hélices
      const [o, f] = col(a.color || "naranja");
      [[-16, -8, -12], [8, -14, 10], [-8, 12, 8], [16, 8, -10]].forEach(([x, y, r], k) => {
        const h = rc.ellipse(x, y, 22, 46, { stroke: o, strokeWidth: 2.2, fill: f, fillStyle: "solid", roughness: 1, seed: s + k });
        h.setAttribute("transform", `rotate(${r} ${x} ${y})`); g.appendChild(h);
      });
    },
    cadena(g, rc, a, s) { // cadena de receptor que atraviesa la membrana (la membrana pasa por y=0)
      const [o, f] = col(a.color || "verde");
      const op = k => ({ stroke: o, strokeWidth: 2.4, fill: f, fillStyle: "solid", roughness: 1.1, seed: s + k });
      const dominios = a.dominios || 2;
      for (let k = 0; k < dominios; k++) g.appendChild(rc.ellipse(0, -52 - 46 * k, 50, 48, op(k)));
      g.appendChild(rc.rectangle(-7, -30, 14, 64, op(5)));                       // hélice transmembrana
      if (a.cola !== false) g.appendChild(rc.curve([[0, 34], [6, 70], [-4, 105], [2, 140]], { stroke: o, strokeWidth: 5, roughness: 1, seed: s + 6 })); // cola
      (a.tirosinas === false || a.cola === false ? [] : [78, 120]).forEach((y, k) => { // tirosinas (Y)
        const yy = y, d = a.lado === "izq" ? -1 : 1;
        g.appendChild(rc.linearPath([[0, yy], [12 * d, yy - 2]], { stroke: o, strokeWidth: 2.5, seed: s + 10 + k }));
        texto(g, "Y", 20 * d, yy - 2, 14, o);
      });
      if (a.partes) { // rotula las partes de la cadena
        const d = (a.partes.lado || (a.x < 600 ? "izq" : "der")) === "izq" ? -1 : 1, xx = d * 64, anc = d > 0 ? "start" : "end";
        const pt = (s2, y) => { const tx = texto(g, s2, xx, y, 11.5, "#5b6170", 700); tx.setAttribute("text-anchor", anc);
          tx.setAttribute("paint-order", "stroke"); tx.setAttribute("stroke", "#fbfaf6"); tx.setAttribute("stroke-width", 4);
          g.appendChild(el("line", { x1: d * 60, y1: y, x2: d * 8, y2: y, stroke: "#9aa0ab", "stroke-width": 1.2 })); };
        pt(a.partes.ext || "dominios extracelulares", -52 - 23 * ((a.dominios || 2) - 1)); pt("hélice transmembrana", 0);
        if (a.cola !== false) pt(a.partes.cola || "cola citoplasmática", 55);
        if (a.cola !== false && a.tirosinas !== false) pt("tirosinas (Y)", 112);
      }
      if (a.caja) { const [co, cf] = col(a.caja.color || "rojo"); g.appendChild(rc.rectangle(-26, 132, 52, 30, { stroke: co, strokeWidth: 2.2, fill: cf, fillStyle: "solid", roughness: 1, seed: s + 20 })); texto(g, a.caja.texto || "DD", 0, 148, 13, co); }
      if (a.texto) texto(g, a.texto, 0, -52 - 46 * (dominios - 1) - 40, 19, o);
    },
    jak(g, rc, a, s) { // quinasa: forma de «alubia»
      const [o, f] = col(a.color || "morado");
      g.appendChild(rc.path("M -34 -6 C -36 -30, 10 -34, 30 -18 C 44 -6, 36 22, 12 24 C 0 25, -2 10, -14 14 C -30 20, -34 10, -34 -6 Z",
        { stroke: o, strokeWidth: 2.4, fill: f, fillStyle: "solid", roughness: 1, seed: s }));
      texto(g, a.texto || "JAK", 2, 0, 16, o);
    },
    stat(g, rc, a, s) { // factor de transcripción con su dominio SH2
      const [o, f] = col(a.color || "azul");
      g.appendChild(rc.ellipse(0, 0, 96, 38, { stroke: o, strokeWidth: 2.4, fill: f, fillStyle: "solid", roughness: 1, seed: s }));
      g.appendChild(rc.circle(a.lado === "izq" ? -50 : 50, -8, 24, { stroke: o, strokeWidth: 2.2, fill: "#fff", fillStyle: "solid", roughness: 1, seed: s + 1 }));
      texto(g, a.texto || "STAT", -4, 1, 16, o);
      texto(g, "SH2", a.lado === "izq" ? -50 : 50, -8, 9, o, 700);
    },
    fosfato(g, rc, a, s) {
      el("circle", { r: 13, fill: "#ffd23f", stroke: "#b88a00", "stroke-width": 2.2 }, g);
      texto(g, "P", 0, 1, 15, "#7a5a00");
    },
    ovalo(g, rc, a, s) { // molécula genérica
      const [o, f] = col(a.color || "gris");
      g.appendChild(rc.ellipse(0, 0, a.w || 90, a.h || 50, { stroke: o, strokeWidth: 2.4, fill: f, fillStyle: "solid", roughness: 1.1, seed: s }));
      if (a.texto) texto(g, a.texto, 0, 1, a.tam || 16, o);
    },
    trimero(g, rc, a, s) { // ligando de tres subunidades (familia TNF)
      const [o, f] = col(a.color || "rojo");
      [[-16, 8], [16, 8], [0, -18]].forEach(([x, y], k) => g.appendChild(rc.circle(x, y, 34, { stroke: o, strokeWidth: 2.2, fill: f, fillStyle: "solid", roughness: 1, seed: s + k })));
      if (a.texto) texto(g, a.texto, 0, 40, 15, o);
    },
    celula(g, rc, a, s) { // célula entera (macrófago, neutrófilo, linfocito, dendrítica, epitelial…)
      const [o, f] = col(a.color || "morado"), R = a.r || 70, tipo = a.forma || "generica";
      const op = k => ({ stroke: o, strokeWidth: 2.6, fill: f, fillStyle: "solid", roughness: 1.4, seed: s + k });
      if (tipo === "macrofago") g.appendChild(rc.path(`M ${-R} 0 C ${-R} ${-R * .9}, ${-R * .2} ${-R * 1.1}, ${R * .3} ${-R * .9} C ${R * 1.1} ${-R * .7}, ${R * 1.1} ${R * .5}, ${R * .5} ${R * .8} C 0 ${R * 1.1}, ${-R * 1.2} ${R * .9}, ${-R} 0 Z`, op(0)));
      else if (tipo === "dendritica") { [0, 72, 144, 216, 288].forEach((ang, k) => { const r = ang * Math.PI / 180; g.appendChild(rc.line(0, 0, Math.cos(r) * R * 1.5, Math.sin(r) * R * 1.5, { stroke: o, strokeWidth: 9, roughness: 1.5, seed: s + 10 + k })); }); g.appendChild(rc.circle(0, 0, R * 1.5, op(0))); }
      else if (tipo === "epitelial") g.appendChild(rc.rectangle(-R, -R * .8, 2 * R, 1.6 * R, op(0)));
      else g.appendChild(rc.circle(0, 0, 2 * R, op(0)));
      const n = { stroke: o, strokeWidth: 2, fill: "#fff", fillStyle: "solid", roughness: 1.2, seed: s + 3 };
      if (tipo === "neutrofilo") [[-R * .35, -R * .1], [0, R * .15], [R * .35, -R * .1]].forEach(([x, y], k) => g.appendChild(rc.circle(x, y, R * .45, { ...n, seed: s + 4 + k })));
      else if (tipo === "linfocito") g.appendChild(rc.circle(0, 0, R * 1.45, n));
      else g.appendChild(rc.ellipse(-R * .1, R * .05, R * .8, R * .6, n));
      if (a.texto) texto(g, a.texto, 0, R + 22, 17, o);
    },
    gpcr(g, rc, a, s) { // receptor de siete hélices (la membrana pasa por y=0)
      const [o, f] = col(a.color || "azul");
      for (let k = 0; k < 7; k++) g.appendChild(rc.rectangle(-63 + k * 18, -26, 14, 52, { stroke: o, strokeWidth: 1.8, fill: f, fillStyle: "solid", roughness: .9, seed: s + k }));
      for (let k = 0; k < 6; k++) { const x = -56 + k * 18, y = k % 2 ? 26 : -26, d = k % 2 ? 1 : -1; g.appendChild(rc.curve([[x, y], [x + 9, y + 12 * d], [x + 18, y]], { stroke: o, strokeWidth: 2, roughness: .8, seed: s + 9 + k })); }
      if (a.texto) texto(g, a.texto, 0, -52, 16, o);
    },
    poro(g, rc, a, s) { // poro de gasdermina D en la membrana
      const [o, f] = col(a.color || "rojo");
      [-1, 1].forEach((d, k) => g.appendChild(rc.rectangle(d * 22 - 9, -30, 18, 60, { stroke: o, strokeWidth: 2.2, fill: f, fillStyle: "solid", roughness: 1, seed: s + k })));
      if (a.texto) texto(g, a.texto, 0, -46, 15, o);
    },
    virus(g, rc, a, s) {
      const [o, f] = col(a.color || "rojo");
      for (let k = 0; k < 10; k++) { const r = k * Math.PI / 5; g.appendChild(rc.line(Math.cos(r) * 22, Math.sin(r) * 22, Math.cos(r) * 34, Math.sin(r) * 34, { stroke: o, strokeWidth: 3, seed: s + k })); }
      g.appendChild(rc.polygon([0, 1, 2, 3, 4, 5].map(k => [Math.cos(k * Math.PI / 3) * 25, Math.sin(k * Math.PI / 3) * 25]), { stroke: o, strokeWidth: 2.4, fill: f, fillStyle: "solid", roughness: 1, seed: s + 20 }));
      if (a.texto) texto(g, a.texto, 0, 48, 14, o);
    },
    palo(g, rc, a, s) { // molécula de adhesión anclada (selectina, integrina, ICAM…): sale hacia arriba (o hacia abajo con abajo:true)
      const [o, f] = col(a.color || "verde"), d = a.abajo ? 1 : -1, L = a.largo || 50;
      g.appendChild(rc.line(0, 0, 0, d * L, { stroke: o, strokeWidth: 4, seed: s }));
      g.appendChild(rc.ellipse(0, d * (L + 10), 26, 20, { stroke: o, strokeWidth: 2.2, fill: f, fillStyle: "solid", roughness: 1, seed: s + 1 }));
      if (a.texto) texto(g, a.texto, 0, d * (L + 34), 13, o);
    },
    anillo(g, rc, a, s) { // anillo (zonas de la sinapsis, compartimentos)
      const [o, f] = col(a.color || "gris");
      g.appendChild(rc.circle(0, 0, a.d || 200, { stroke: o, strokeWidth: a.grosor || 3, fill: a.relleno ? f : undefined, fillStyle: "solid", roughness: 1.1, seed: s }));
      if (a.texto) texto(g, a.texto, 0, -(a.d || 200) / 2 - 16, 16, o);
    },
    // ---------- LABORATORIO ----------
    vaso(g, rc, a, s) { // vaso de precipitados: nivel (0-1) y tinte (0 → color 1, 1 → color 2)
      const W = a.w || 180, H = a.h || 220;
      const clip = el("clipPath", { id: "vc" + s }, g); el("path", { d: `M ${-W / 2 + 6} ${-H / 2} L ${-W / 2 + 12} ${H / 2 - 8} Q ${-W / 2 + 14} ${H / 2} 0 ${H / 2} Q ${W / 2 - 14} ${H / 2} ${W / 2 - 12} ${H / 2 - 8} L ${W / 2 - 6} ${-H / 2} Z` }, clip);
      const liq = el("rect", { x: -W / 2, y: H / 2, width: W, height: 0, fill: a.liquido || "#cfe8ff", opacity: .85, "clip-path": `url(#vc${s})` }, g);
      const sup = el("line", { x1: -W / 2, x2: W / 2, stroke: "#ffffff", "stroke-width": 3, opacity: .7, "clip-path": `url(#vc${s})` }, g);
      g.appendChild(rc.path(`M ${-W / 2 - 8} ${-H / 2 - 6} L ${-W / 2 + 6} ${-H / 2} L ${-W / 2 + 12} ${H / 2 - 8} Q ${-W / 2 + 14} ${H / 2} 0 ${H / 2} Q ${W / 2 - 14} ${H / 2} ${W / 2 - 12} ${H / 2 - 8} L ${W / 2 - 6} ${-H / 2}`, { stroke: "#5b6170", strokeWidth: 3, roughness: .8, seed: s }));
      for (let k = 1; k <= 4; k++) el("line", { x1: W / 2 - 34, x2: W / 2 - 18, y1: H / 2 - k * H / 5, y2: H / 2 - k * H / 5, stroke: "#9aa0ab", "stroke-width": 1.5 }, g);
      const c1 = a.liquido || "#cfe8ff", c2 = a.liquido2 || c1;
      const mix = (x, y, p) => { const h = q => [1, 3, 5].map(i => parseInt(q.slice(i, i + 2), 16)); const A = h(x), B = h(y); return "rgb(" + A.map((v, i) => Math.round(v + (B[i] - v) * p)).join(",") + ")"; };
      g._din = c => { const hh = (H - 10) * Math.max(0, Math.min(1, c.nivel ?? 0.6)); liq.setAttribute("y", H / 2 - hh); liq.setAttribute("height", hh);
        sup.setAttribute("y1", H / 2 - hh); sup.setAttribute("y2", H / 2 - hh); liq.setAttribute("fill", mix(c1, c2, Math.max(0, Math.min(1, c.tinte || 0)))); };
    },
    bureta(g, rc, a, s) { // bureta vertical: nivel (0-1); gota (0/1) hace caer gotas hasta a.caida (px por debajo de la punta)
      const H = a.h || 300, top = -H / 2, bot = H / 2;
      const liq = el("rect", { x: -9, y: top, width: 18, height: 0, fill: a.liquido || "#ffd6e0", opacity: .9 }, g);
      g.appendChild(rc.rectangle(-10, top, 20, H - 40, { stroke: "#5b6170", strokeWidth: 2.4, roughness: .6, seed: s }));
      g.appendChild(rc.linearPath([[-10, bot - 40], [-3, bot - 10], [-3, bot], [3, bot], [3, bot - 10], [10, bot - 40]], { stroke: "#5b6170", strokeWidth: 2.2, roughness: .5, seed: s + 1 }));
      g.appendChild(rc.rectangle(-18, bot - 30, 36, 8, { stroke: "#2f6fb0", strokeWidth: 2, fill: "#c4dbf3", fillStyle: "solid", roughness: .6, seed: s + 2 }));
      for (let k = 1; k < 10; k++) el("line", { x1: 10, x2: 18, y1: top + k * (H - 40) / 10, y2: top + k * (H - 40) / 10, stroke: "#9aa0ab", "stroke-width": 1.2 }, g);
      const gotas = [0, 1, 2].map(() => el("ellipse", { rx: 4, ry: 6, fill: a.liquido || "#ff8fab", opacity: 0 }, g));
      const caida = a.caida || 120;
      g._din = (c, lt) => { const hh = (H - 40) * Math.max(0, Math.min(1, c.nivel ?? 0.9)); liq.setAttribute("y", top + (H - 40) - hh); liq.setAttribute("height", hh);
        gotas.forEach((d, k) => { if (!(c.gota > 0.5)) { d.setAttribute("opacity", 0); return; } const u = ((lt * 1.4 + k / 3) % 1); d.setAttribute("cx", 0); d.setAttribute("cy", bot + 6 + u * caida); d.setAttribute("opacity", u < .92 ? .9 : 0); }); };
    },
    phmetro(g, rc, a, s) { // pH-metro: muestra la propiedad ph (número) en pantalla
      g.appendChild(rc.rectangle(-75, -55, 150, 110, { stroke: "#1f2430", strokeWidth: 2.6, fill: "#e9edf2", fillStyle: "solid", roughness: .7, seed: s }));
      el("rect", { x: -60, y: -42, width: 120, height: 54, rx: 6, fill: "#1d3b2a" }, g);
      const tx = texto(g, "7,00", 0, -14, 34, "#9cff9c", 800); tx.setAttribute("font-family", "monospace");
      texto(g, "pH", 0, 32, 18, "#1f2430", 800);
      const L = a.cable || 160; g.appendChild(rc.curve([[50, 55], [90, 55 + L * .4], [a.sondaX || 120, 55 + L]], { stroke: "#1f2430", strokeWidth: 2.2, roughness: .6, seed: s + 1 }));
      g.appendChild(rc.rectangle((a.sondaX || 120) - 6, 55 + L, 12, 70, { stroke: "#1f2430", strokeWidth: 2, fill: "#d8dde3", fillStyle: "solid", roughness: .5, seed: s + 2 }));
      g._din = c => { const v = (c.ph ?? 7); tx.textContent = v.toFixed(2).replace(".", ","); tx.setAttribute("fill", v < 6.5 ? "#ff9c9c" : v > 7.5 ? "#9cc9ff" : "#9cff9c"); };
    },
    proton(g, rc, a, s) { // el H⁺ como una pelota
      el("circle", { r: a.r || 15, fill: "#ffd23f", stroke: "#b88a00", "stroke-width": 2.4 }, g);
      texto(g, "H⁺", 0, 1, 14, "#7a5a00");
    },
    ion(g, rc, a, s) { // ion o molécula pequeña dentro del vaso (círculo con su fórmula)
      const t = a.texto || "", cols = { "H₃O⁺": ["#c8443a", "#f9d2cd"], "OH⁻": ["#2f6fb0", "#cfe2f7"] };
      const [o, f] = cols[t] || col(a.color || "gris"); const R = a.r || Math.max(18, 5 * t.length + 6);
      el("circle", { r: R, fill: f, stroke: o, "stroke-width": 2.2 }, g);
      texto(g, t, 0, 1, a.tam || 13, o);
    },
    nota(g, rc, a, s) { // rótulo de texto flotante
      const t = texto(g, a.texto || "", 0, 0, a.tam || 20, col(a.color || "gris")[0], 800);
      t.setAttribute("paint-order", "stroke"); t.setAttribute("stroke", "#fbfaf6"); t.setAttribute("stroke-width", 6);
    },
    adn(g, rc, a, s) { // doble hélice horizontal
      const W = a.w || 320, fase = 0;
      const p1 = [], p2 = [];
      for (let x = -W / 2; x <= W / 2; x += 8) { p1.push([x, 16 * Math.sin(x / 22 + fase)]); p2.push([x, -16 * Math.sin(x / 22 + fase)]); }
      for (let x = -W / 2 + 6; x < W / 2; x += 16) el("line", { x1: x, y1: 16 * Math.sin(x / 22), x2: x, y2: -16 * Math.sin(x / 22), stroke: "#9aa0ab", "stroke-width": 2 }, g);
      g.appendChild(rc.curve(p1, { stroke: "#2f6fb0", strokeWidth: 3, roughness: .6, seed: s }));
      g.appendChild(rc.curve(p2, { stroke: "#c8443a", strokeWidth: 3, roughness: .6, seed: s + 1 }));
      if (a.texto) texto(g, a.texto, 0, 36, 15, "#5b6170", 700);
    },
    arn(g, rc, a, s) { // ARNm que «crece» (propiedad crece 0→1)
      const pts = []; for (let x = 0; x <= (a.w || 200); x += 6) pts.push([x, 7 * Math.sin(x / 9)]);
      const c = rc.curve(pts, { stroke: "#e0761a", strokeWidth: 3.5, roughness: .5, seed: s });
      c.classList.add("arn"); g.appendChild(c);
      if (a.texto) { const tx = texto(g, a.texto, (a.w || 200) / 2, -20, 14, "#e0761a"); tx.classList.add("arn-txt"); }
    },
  };

  // ---------- escenario: membrana, núcleo, compartimentos ----------
  function fondo(svg, rc, e, s) {
    const g = el("g", {}, svg);
    const yM = e.membrana === undefined ? 210 : e.membrana;
    const lip = [];
    if (e.fondo === "vaso") { // luz del vaso arriba, endotelio, tejido abajo
      el("rect", { x: 0, y: 0, width: 1200, height: yM - 20, fill: "#fde3e1", opacity: .55 }, g);
      for (let x = 0; x < 1200; x += 120) g.appendChild(rc.rectangle(x + 3, yM - 20, 114, 40, { stroke: "#c8443a", strokeWidth: 2, fill: "#f6c6c0", fillStyle: "solid", roughness: 1.2, seed: s + x }));
      const r1 = texto(g, e.fuera || "Sangre", 70, 40, 17, "#c8443a", 700); r1.setAttribute("font-style", "italic");
      const r2 = texto(g, e.dentro || "Tejido", 60, yM + 60, 17, "#8b8f99", 700); r2.setAttribute("font-style", "italic");
      return [];
    }
    if (yM !== null) {
      el("rect", { x: 0, y: yM + 26, width: 1200, height: 600 - yM, fill: "#f3eee4", opacity: .55 }, g); // citoplasma
      for (let x = 6; x < 1200; x += 20) {
        const a = el("g", {}, g);
        [[-1, yM - 16], [1, yM + 16]].forEach(([d, y]) => {
          el("line", { x1: x - 3, y1: y + 6 * d * -1, x2: x - 3, y2: y + 18 * -d, stroke: "#c9a46a", "stroke-width": 1.6 }, a);
          el("line", { x1: x + 3, y1: y + 6 * d * -1, x2: x + 3, y2: y + 18 * -d, stroke: "#c9a46a", "stroke-width": 1.6 }, a);
          el("circle", { cx: x, cy: y, r: 7.5, fill: "#f1c27d", stroke: "#b8874a", "stroke-width": 1.4 }, a);
        });
        lip.push({ a, x });
      }
      const r1 = texto(g, e.fuera || "Exterior", 70, yM - 60, 17, "#8b8f99", 700); r1.setAttribute("font-style", "italic");
      const r2 = texto(g, e.dentro || "Citoplasma", 76, yM + 70, 17, "#8b8f99", 700); r2.setAttribute("font-style", "italic");
    }
    if (e.nucleo) {
      const n = e.nucleo;
      g.appendChild(rc.ellipse(n.x, n.y, n.w, n.h, { stroke: "#7d5ba6", strokeWidth: 3, fill: "#f2ebfa", fillStyle: "solid", roughness: 1.2, seed: s + 3 }));
      g.appendChild(rc.ellipse(n.x, n.y, n.w - 18, n.h - 16, { stroke: "#b49ad6", strokeWidth: 1.6, roughness: 1.2, seed: s + 4 }));
      texto(g, n.texto || "Núcleo", n.x - n.w / 2 + 70, n.y - n.h / 2 + 34, 18, "#7d5ba6");
    }
    return lip;
  }

  // ---------- construcción + animación ----------
  window.construyeMecanismo = function (e, cuerpo, anim, s0, beatsIni, rough) {
    const caja = document.createElement("div"); caja.className = "mecanismo-lienzo"; cuerpo.appendChild(caja);
    const svg = el("svg", { viewBox: "0 0 1200 600", width: "100%", height: "100%", preserveAspectRatio: "xMidYMid meet" });
    caja.appendChild(svg); const rc = rough.svg(svg);
    const lipidos = fondo(svg, rc, e, s0);
    const capaMol = el("g", {}, svg), capaFx = el("g", {}, svg), capaEtq = el("g", {}, svg);
    if ((e.actores || []).some(a => a.tipo === "fosfato")) { const lg = document.createElement("div"); lg.className = "mecanismo-leyenda"; lg.innerHTML = '<span class="pf">P</span> = grupo fosfato'; caja.appendChild(lg); }
    let primeraCadena = true;

    // actores
    const A = {};
    (e.actores || []).forEach((a, k) => {
      if (a.tipo === "cadena" && primeraCadena && a.partes !== false && !e.sinPartes) { a = Object.assign({ partes: {} }, a); primeraCadena = false; }
      const g = el("g", {}, capaMol);
      const forma = el("g", {}, g);
      (FORMAS[a.tipo] || FORMAS.ovalo)(forma, rc, a, s0 + 13 * k);
      const nombre = a.nombre !== undefined ? a.nombre
        : a.tipo === "citocina" ? (a.etiqueta || a.texto || "Citocina")
        : a.tipo === "cadena" && !a.etiqueta ? (a.texto || "Receptor")
        : a.tipo === "virus" && !a.texto ? "Virus" : a.tipo === "adn" && !a.texto ? "ADN" : a.tipo === "gpcr" && !a.texto ? "Receptor de 7 hélices"
        : null;
      let callout = null;
      if (nombre) {
        const R = { citocina: 30, cadena: 30, virus: 36, adn: 60, gpcr: 70, vaso: 95, bureta: 22, phmetro: 80, ion: 20, proton: 16 }[a.tipo] || 30;
        const lado = a.lado_etq || (a.tipo === "cadena" ? ((a.x || 600) < 600 ? "izq" : "der") : "der");
        const off = a.tipo === "cadena" ? { der: [70, -150], izq: [-70, -150], arriba: [0, -175], abajo: [0, 190] }[lado]
          : { der: [R + 18, -R - 6], izq: [-R - 18, -R - 6], arriba: [0, -175], abajo: [0, R + 30] }[lado];
        const gg = el("g", {}, capaEtq);
        const ln = el("line", { stroke: "#5b6170", "stroke-width": 1.5 }, gg);
        const tx = texto(gg, nombre, 0, 0, 16, "#1f2430", 800); tx.setAttribute("paint-order", "stroke"); tx.setAttribute("stroke", "#fbfaf6"); tx.setAttribute("stroke-width", 5);
        if (lado === "der") tx.setAttribute("text-anchor", "start"); if (lado === "izq") tx.setAttribute("text-anchor", "end");
        callout = { gg, ln, tx, off, R, lado, cadena: a.tipo === "cadena" };
        a = Object.assign({}, a, { etiqueta: undefined });
      }
      if (a.etiqueta && !callout && a.tipo !== "citocina") { const t = texto(g, a.etiqueta, a.ex || 0, a.ey === undefined ? 44 : a.ey, 16, "#1f2430", 800); t.setAttribute("paint-order", "stroke"); t.setAttribute("stroke", "#fbfaf6"); t.setAttribute("stroke-width", 5); }
      const ini = Object.assign({ x: 600, y: 300, rot: 0, s: 1, o: 1, agita: 0, crece: 1 }, a);
      A[a.id] = { callout, g, forma, ini, kfs: [], fase: k * 1.7, arn: forma.querySelector(".arn path") || forma.querySelector(".arn"), arnTxt: forma.querySelector(".arn-txt") };
    });
    // fotogramas clave desde las frases
    const efectos = [], rotulos = [], camaras = [];
    const cam0 = Object.assign({ x: 600, y: 300, z: 1 }, e.camara || {});
    (e.beats || []).forEach((b, j) => {
      const t0 = beatsIni[j] || 0;
      Object.entries(b.mueve || {}).forEach(([id, p]) => {
        if (!A[id]) return;
        const { dur, retraso, ...props } = p;
        A[id].kfs.push({ t: t0 + (retraso || 0), dur: dur || 1.3, props });
      });
      (b.efecto ? [].concat(b.efecto) : []).forEach(f => efectos.push({ ...f, t: t0 + (f.retraso || 0) }));
      if (b.rotulo) rotulos.push({ t: t0, texto: b.rotulo });
      if (b.camara) camaras.push({ t: t0 + (b.camara.retraso || 0), dur: b.camara.dur || 1.6, ...b.camara });
    });
    Object.values(A).forEach(a => a.kfs.sort((x, y) => x.t - y.t));
    efectos.forEach(f => { f.nodo = el("circle", { r: 10, fill: "none", stroke: f.color || "#ffb000", "stroke-width": 4, opacity: 0 }, capaFx); });
    const rot = document.createElement("div"); rot.className = "mecanismo-rotulo"; caja.appendChild(rot);

    const estado = (a, lt) => {
      let cur = Object.assign({}, a.ini);
      for (const kf of a.kfs) {
        if (lt < kf.t) break;
        const p = ease((lt - kf.t) / kf.dur), dest = Object.assign({}, cur, kf.props);
        for (const k of ["x", "y", "rot", "s", "o", "agita", "crece", "dx", "dy", "nivel", "tinte", "ph", "gota"]) if (dest[k] !== undefined) cur[k] = (cur[k] ?? dest[k]) + (dest[k] - (cur[k] ?? dest[k])) * p;
        if (kf.props.en !== undefined && p > 0) cur.en = kf.props.en;
        if (kf.props.en === null && p > 0) { delete cur.en; }
      }
      return cur;
    };
    anim.push({ tipo: "fn", cue: 0, fn(lt) {
      const pos = {};
      const calc = id => {
        if (pos[id]) return pos[id];
        const a = A[id], c = estado(a, lt);
        if (c.en && A[c.en]) { const P = calc(c.en); c.x = P.x + (c.dx || 0); c.y = P.y + (c.dy || 0); }
        const bob = c.fijo ? 0 : 2.2, ag = c.agita || 0;
        c.vx = c.x + bob * Math.sin(lt * 1.3 + a.fase) + ag * 3.5 * Math.sin(lt * 31 + a.fase);
        c.vy = c.y + bob * Math.cos(lt * 1.1 + a.fase * 1.3) + ag * 3.5 * Math.cos(lt * 27 + a.fase);
        return (pos[id] = c);
      };
      Object.keys(A).forEach(id => {
        const a = A[id], c = calc(id);
        a.g.setAttribute("transform", `translate(${c.vx} ${c.vy}) rotate(${c.rot}) scale(${c.s})`);
        a.g.setAttribute("opacity", Math.max(0, Math.min(1, c.o)));
        if (a.arn) { const L = a.arn.getTotalLength(); a.arn.style.strokeDasharray = L; a.arn.style.strokeDashoffset = L * (1 - c.crece); }
        if (a.arnTxt) a.arnTxt.setAttribute("opacity", Math.min(1, c.crece * 3));
        if (a.forma._din) a.forma._din(c, lt);
        if (a.callout) {
          const C = a.callout, lx = c.vx + C.off[0] * c.s, ly = c.vy + C.off[1] * (C.lado === "arriba" ? 1 : c.s);
          C.tx.setAttribute("x", lx + (C.lado === "der" ? 4 : C.lado === "izq" ? -4 : 0)); C.tx.setAttribute("y", ly);
          const ex = C.lado === "der" ? c.vx + C.R * .8 * c.s : C.lado === "izq" ? c.vx - C.R * .8 * c.s : c.vx;
          const ey = C.lado === "arriba" ? ly + 12 : C.lado === "abajo" ? c.vy + C.R * c.s : C.cadena ? c.vy - 120 : c.vy - C.R * .5 * c.s;
          C.ln.setAttribute("x1", ex); C.ln.setAttribute("y1", ey); C.ln.setAttribute("x2", lx); C.ln.setAttribute("y2", ly + (C.lado === "abajo" ? -12 : C.lado === "arriba" ? 0 : 4));
          C.gg.setAttribute("opacity", Math.max(0, Math.min(1, c.o)));
          if (C.lado === "arriba") C.ln.setAttribute("opacity", 0); // encima: sin raya (el nombre ya está justo encima)
        }
      });
      efectos.forEach(f => {
        const q = (lt - f.t) / (f.dur || 0.9);
        if (q < 0 || q > 1 || !pos[f.en]) { f.nodo.setAttribute("opacity", 0); return; }
        f.nodo.setAttribute("cx", pos[f.en].vx + (f.dx || 0)); f.nodo.setAttribute("cy", pos[f.en].vy + (f.dy || 0));
        f.nodo.setAttribute("r", 10 + (f.radio || 50) * q); f.nodo.setAttribute("opacity", 0.9 * (1 - q));
      });
      let cam = Object.assign({}, cam0);
      camaras.forEach(k => { if (lt >= k.t) { const p = ease((lt - k.t) / k.dur); ["x", "y", "z"].forEach(q => { if (k[q] !== undefined) cam[q] += (k[q] - cam[q]) * p; }); } });
      const vw = 1200 / cam.z, vh = 600 / cam.z;
      const vx = Math.min(1200 - vw, Math.max(0, cam.x - vw / 2)), vy = Math.min(600 - vh, Math.max(0, cam.y - vh / 2));
      svg.setAttribute("viewBox", `${vx} ${vy} ${vw} ${vh}`);
      lipidos.forEach(l => l.a.setAttribute("transform", `translate(0 ${1.6 * Math.sin(lt * 1.5 + l.x / 60)})`));
      let r = null; rotulos.forEach(x => { if (x.t <= lt) r = x; });
      rot.textContent = r ? r.texto : ""; rot.style.opacity = r ? Math.min(1, (lt - r.t) / 0.4) : 0;
    } });
  };
})();
