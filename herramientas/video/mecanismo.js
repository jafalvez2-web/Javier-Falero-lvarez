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
      if (a.texto !== "") texto(g, a.texto || "", 0, 2, 15, o);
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
    const capaMol = el("g", {}, svg), capaFx = el("g", {}, svg);

    // actores
    const A = {};
    (e.actores || []).forEach((a, k) => {
      const g = el("g", {}, capaMol);
      const forma = el("g", {}, g);
      (FORMAS[a.tipo] || FORMAS.ovalo)(forma, rc, a, s0 + 13 * k);
      if (a.etiqueta) { const t = texto(g, a.etiqueta, a.ex || 0, a.ey === undefined ? 44 : a.ey, 16, "#1f2430", 800); t.setAttribute("paint-order", "stroke"); t.setAttribute("stroke", "#fbfaf6"); t.setAttribute("stroke-width", 5); }
      const ini = Object.assign({ x: 600, y: 300, rot: 0, s: 1, o: 1, agita: 0, crece: 1 }, a);
      A[a.id] = { g, forma, ini, kfs: [], fase: k * 1.7, arn: forma.querySelector(".arn path") || forma.querySelector(".arn"), arnTxt: forma.querySelector(".arn-txt") };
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
        for (const k of ["x", "y", "rot", "s", "o", "agita", "crece", "dx", "dy"]) if (dest[k] !== undefined) cur[k] = (cur[k] ?? dest[k]) + (dest[k] - (cur[k] ?? dest[k])) * p;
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
