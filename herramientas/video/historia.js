/* Motor de vídeos «historia» (narrador en segunda persona, frases cortas, subtítulos cinéticos, HUD).
   window.inicia(guion, linea) y window.situa(t): todo depende solo de t (determinista, para renderizar en paralelo).
   linea = salida de tts_historia.py: {frases:[{ini, fin, palabras:[{w,t,d,clave}]}], total}. */
(function () {
  const W = 1280, H = 720;
  const { tubo, halo, debye, radioGiro, luces, azar, suave, entre, mezcla, molPuntos, construyeMol, dmax } = window.TRES;
  let G, L, R, esc, cam, ESCENA;
  const $ = s => document.querySelector(s);

  // ---------------- subtítulos cinéticos ----------------
  const norm = w => w.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[^a-z0-9]/g, "");
  function alinea(fr, texto) { // pone la palabra escrita en el guion (con tildes) y su marca de clave
    const tok = []; let dentro = false;
    texto.replace(/\|/g, " ").split(/\s+/).filter(Boolean).forEach(w => { const a = w.startsWith("*"), b = /\*[^\w]*$/.test(w); if (a) dentro = true; tok.push({ w: w.replace(/\*/g, ""), clave: dentro }); if (b) dentro = false; });
    let j = 0;
    fr.palabras.forEach(p => { const n = norm(p.w); busca: for (let k = j; k < Math.min(tok.length, j + 4); k++) for (let m = 1; m <= 3 && k + m <= tok.length; m++) { const grupo = tok.slice(k, k + m), g = norm(grupo.map(x => x.w).join("")); if (g === n || (m === 1 && g.startsWith(n))) { p.w = grupo.map(x => x.w).join(" "); p.clave = grupo.some(x => x.clave); j = k + m; break busca; } } });
  }
  function trozos(fr) { // agrupa las palabras: las claves (y números) van solas y en grande
    const out = []; let cur = null;
    fr.palabras.forEach(p => {
      const clave = p.clave || /\d/.test(p.w);
      if (clave) { if (cur) out.push(cur); out.push({ ws: [p], clave: true, t: p.t }); cur = null; return; }
      if (!cur || cur.ws.length >= 3 || cur.clave) { if (cur) out.push(cur); cur = { ws: [], clave: false, t: p.t }; }
      cur.ws.push(p);
    });
    if (cur) out.push(cur);
    // une claves seguidas («radio de giro», «velocidad de la luz»)
    const fus = [];
    out.forEach(c => { const u = fus[fus.length - 1]; if (u && u.clave && c.clave && c.t - (u.ws[u.ws.length - 1].t + u.ws[u.ws.length - 1].d) < .25) u.ws.push(...c.ws); else fus.push(c); });
    return fus;
  }
  const txt = c => c.ws.map(p => p.w.replace(/[.,;:]+$/, "")).join(" ");
  function subtitulos(t) {
    const caja = $("#subs");
    const i = L.frases.findIndex((f, k) => t >= f.ini - .05 && t < (L.frases[k + 1] ? L.frases[k + 1].ini - .05 : f.fin + 1));
    if (i < 0) { caja.innerHTML = ""; return; }
    const f = L.frases[i]; if (!f._tr) { alinea(f, G.frases[i].t); f._tr = trozos(f); }
    if (t > f.fin + .6) { caja.innerHTML = ""; return; }
    const tr = f._tr; let k = -1; tr.forEach((c, j) => { if (t >= c.t - .04) k = j; });
    if (k < 0) { caja.innerHTML = ""; return; }
    const c = tr[k], pop = 1 + .22 * (1 - suave((t - c.t) / .14));
    if (c.clave) {
      const prev = k > 0 && !tr[k - 1].clave ? `<div class="peq">${txt(tr[k - 1])}</div>` : "";
      caja.innerHTML = `${prev}<div class="plancha" style="transform:rotate(-1.5deg) scale(${pop.toFixed(3)})"><span class="gran">${txt(c)}</span></div>`;
    } else caja.innerHTML = `<div class="med" style="display:inline-block;transform:scale(${pop.toFixed(3)})">${txt(c)}</div>`;
  }
  // ---------------- HUD ----------------
  function hud(t) {
    let h = null; G.frases.forEach((f, k) => { if (f.hud && t >= L.frases[k].ini) h = { ...f.hud, t: L.frases[k].ini }; });
    const d = $("#hud");
    if (!h) { d.style.opacity = 0; return; }
    d.style.opacity = entre(t, h.t, .3); d.querySelector(".et").textContent = h.et; d.querySelector(".v").textContent = h.v;
    d.style.transform = `scale(${(1 + .15 * (1 - suave((t - h.t) / .25))).toFixed(3)})`;
  }
  // ---------------- etiquetas que siguen a objetos 3D ----------------
  const tags = {};
  function tag(id, v3, texto, op, clase) {
    let e = tags[id]; if (!e) { e = tags[id] = document.createElement("div"); $("#etiquetas").appendChild(e); }
    e.className = "tag " + (clase || ""); e.textContent = texto;
    if (!op || !v3) { e.style.opacity = 0; return; }
    const p = v3.clone().project(cam); e.style.left = ((p.x + 1) / 2 * W) + "px"; e.style.top = ((1 - p.y) / 2 * H) + "px"; e.style.opacity = p.z < 1 ? op : 0;
  }
  function ocultaTags() { Object.values(tags).forEach(e => e.style.opacity = 0); }

  // planos: el plano activo es el de la última frase con "plano"; T = inicios de las frases desde que empezó el plano
  const abrePlano = f => f.plano || f.tres || f.pizarra;
  const nombrePlano = (f, k) => f.plano || (f.tres ? "tres:" + k : "piz:" + k);
  function planoEn(t) {
    let p = null, k0 = 0;
    G.frases.forEach((f, k) => { if (abrePlano(f) && t >= L.frases[k].ini - .35) { p = nombrePlano(f, k); k0 = k; } });
    const T = L.frases.slice(k0).map(f => f.ini - L.frases[k0].ini + .35);
    return { p, lt: t - L.frases[k0].ini + .35, T, k0 };
  }

  // =====================================================================================
  //   ESCENA «saxs_foton»: eres un fotón de rayos X que atraviesa una disolución de lisozima
  // =====================================================================================
  const ESCENAS = {};
  ESCENAS.saxs_foton = function () {
    const S = new THREE.Scene(); luces(S);
    S.add(new THREE.AmbientLight(0x6070a0, .6));
    const grupos = {}; const gr = n => { const g = new THREE.Group(); g.visible = false; S.add(g); grupos[n] = g; return g; };
    const rnd = azar(7);
    // estrellas / polvo de fondo
    const pg = new THREE.BufferGeometry(), pp = []; for (let k = 0; k < 1500; k++) pp.push((rnd() - .5) * 3000, (rnd() - .5) * 2000, -400 - rnd() * 1500);
    pg.setAttribute("position", new THREE.Float32BufferAttribute(pp, 3));
    const polvo = new THREE.Points(pg, new THREE.PointsMaterial({ color: 0x6d7cff, size: 2.2, transparent: true, opacity: .5 })); S.add(polvo);

    const M = molPuntos({ mol: "1LYZ" }), geoL = tubo(M.pts, M.ss, 1.25);
    const matL = () => new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .4, metalness: .05, transparent: true, opacity: 1 });
    const fotonSp = () => { const s = halo(0xfff2a8, 14); s.material.opacity = 1; return s; };

    // --- fotón protagonista (núcleo + halo + estela) ---
    const foton = new THREE.Group(); S.add(foton);
    const nucleo = new THREE.Mesh(new THREE.SphereGeometry(1.6, 16, 12), new THREE.MeshBasicMaterial({ color: 0xffffff })); foton.add(nucleo);
    const h1 = halo(0xffe27a, 16); h1.material.opacity = 1; foton.add(h1);
    const h2 = halo(0xff9a3c, 40); h2.material.opacity = .5; foton.add(h2);
    const estelaN = 40, estG = new THREE.BufferGeometry(); estG.setAttribute("position", new THREE.Float32BufferAttribute(new Array(estelaN * 3).fill(0), 3));
    const estela = new THREE.Line(estG, new THREE.LineBasicMaterial({ color: 0xffd36b, transparent: true, opacity: .8 })); S.add(estela);
    function ponFoton(pos, dir, largo) { // estela recta hacia atrás
      foton.position.copy(pos); const a = estG.attributes.position;
      for (let k = 0; k < estelaN; k++) { const p = pos.clone().addScaledVector(dir, -largo * k / estelaN); a.setXYZ(k, p.x, p.y, p.z); }
      a.needsUpdate = true; foton.visible = estela.visible = true;
    }
    function ponFotonCamino(pts) { foton.position.copy(pts[pts.length - 1]); const a = estG.attributes.position; for (let k = 0; k < estelaN; k++) { const p = pts[Math.max(0, pts.length - 1 - k)]; a.setXYZ(k, p.x, p.y, p.z); } a.needsUpdate = true; foton.visible = estela.visible = true; }

    // --- GANCHO: una lisozima grande en la oscuridad ---
    const gG = gr("gancho"); const lisG = new THREE.Mesh(geoL, matL()); gG.add(lisG);
    const nubeG = (() => { const g = new THREE.BufferGeometry(), a = []; M.pts.forEach(v => { for (let j = 0; j < 6; j++) a.push(v.x + (rnd() - .5) * 5, v.y + (rnd() - .5) * 5, v.z + (rnd() - .5) * 5); }); g.setAttribute("position", new THREE.Float32BufferAttribute(a, 3)); return g; })();

    // --- ANILLO: sincrotrón ---
    const gA = gr("anillo");
    const RA = 120;
    const toro = new THREE.Mesh(new THREE.TorusGeometry(RA, 4, 20, 160), new THREE.MeshStandardMaterial({ color: 0x8a93b5, metalness: .7, roughness: .3, emissive: 0x101a40 })); toro.rotation.x = Math.PI / 2; gA.add(toro);
    const brillo = new THREE.Mesh(new THREE.TorusGeometry(RA, 1.2, 8, 160), new THREE.MeshBasicMaterial({ color: 0x4fb0ff, transparent: true, opacity: .8 })); brillo.rotation.x = Math.PI / 2; gA.add(brillo);
    const elec = []; for (let k = 0; k < 36; k++) { const s = halo(0x7fd3ff, 9); s.material.opacity = 1; gA.add(s); elec.push(s); }
    const suelo = new THREE.Mesh(new THREE.CircleGeometry(400, 64), new THREE.MeshStandardMaterial({ color: 0x0c1024, roughness: .9 })); suelo.rotation.x = -Math.PI / 2; suelo.position.y = -12; gA.add(suelo);
    const rej = new THREE.GridHelper(800, 40, 0x24306a, 0x18204a); rej.position.y = -11.5; gA.add(rej);

    // --- VIAJE: la onda ---
    const gV = gr("viaje");
    const ondaN = 400, ondaG = new THREE.BufferGeometry(); ondaG.setAttribute("position", new THREE.Float32BufferAttribute(new Array(ondaN * 3).fill(0), 3));
    const onda = new THREE.Line(ondaG, new THREE.LineBasicMaterial({ color: 0x7fd3ff })); gV.add(onda);
    const rayas = []; for (let k = 0; k < 160; k++) { const m = new THREE.Mesh(new THREE.BoxGeometry(18 + rnd() * 30, .35, .35), new THREE.MeshBasicMaterial({ color: 0x3d4fa8, transparent: true, opacity: .6 })); m.userData = { y: (rnd() - .5) * 90, z: (rnd() - .5) * 90 - 20, x0: rnd() * 600, v: 120 + rnd() * 160 }; gV.add(m); rayas.push(m); }
    const atomo = new THREE.Group(); gV.add(atomo);
    atomo.add(new THREE.Mesh(new THREE.SphereGeometry(1.2, 16, 12), new THREE.MeshStandardMaterial({ color: 0xff7a5c, emissive: 0x401008 })));
    const nubeA = new THREE.Mesh(new THREE.SphereGeometry(5, 24, 18), new THREE.MeshBasicMaterial({ color: 0x7fd3ff, transparent: true, opacity: .18, depthWrite: false })); atomo.add(nubeA);

    // --- CAPILAR con lisozimas girando ---
    const gC = gr("capilar");
    const capR = 90;
    const vidrio = new THREE.Mesh(new THREE.CylinderGeometry(capR, capR, 700, 64, 1, true), new THREE.MeshStandardMaterial({ color: 0x9fd8ff, transparent: true, opacity: .13, roughness: .05, metalness: .2, side: THREE.DoubleSide, depthWrite: false })); gC.add(vidrio);
    const borde = new THREE.Mesh(new THREE.CylinderGeometry(capR + .8, capR + .8, 700, 64, 1, true), new THREE.MeshBasicMaterial({ color: 0xbfe6ff, wireframe: true, transparent: true, opacity: .05 })); gC.add(borde);
    const lisos = []; for (let k = 0; k < 46; k++) { const m = new THREE.Mesh(geoL, matL()); const r = Math.sqrt(rnd()) * (capR - 24), a = rnd() * 6.28; m.userData = { p: new THREE.Vector3(Math.cos(a) * r, (rnd() - .5) * 600, Math.sin(a) * r), e: [rnd() * 6, rnd() * 6, rnd() * 6], v: [.3 + rnd() * .5, .2 + rnd() * .5, .1 + rnd() * .3] }; m.scale.setScalar(.55); gC.add(m); lisos.push(m); }
    const burb = (() => { const g = new THREE.BufferGeometry(), a = []; for (let k = 0; k < 900; k++) { const r = Math.sqrt(rnd()) * capR, q = rnd() * 6.28; a.push(Math.cos(q) * r, (rnd() - .5) * 700, Math.sin(q) * r); } g.setAttribute("position", new THREE.Float32BufferAttribute(a, 3)); return new THREE.Points(g, new THREE.PointsMaterial({ color: 0x6fc3ff, size: 1.4, transparent: true, opacity: .45 })); })(); gC.add(burb);
    // haz de compañeros y beam stop
    const XS = 520;
    const stop = new THREE.Mesh(new THREE.BoxGeometry(30, 60, 60), new THREE.MeshStandardMaterial({ color: 0x3a3f4f, metalness: .8, roughness: .35 })); stop.position.set(XS, 0, 0); gC.add(stop);
    const chispa = halo(0xffb347, 120); chispa.position.set(XS - 16, 0, 0); gC.add(chispa);
    const comp = []; for (let k = 0; k < 70; k++) { const s = halo(0xfff2a8, 7); s.userData = { y: (rnd() - .5) * 26, z: (rnd() - .5) * 26, f: rnd(), v: 260 + rnd() * 60 }; gC.add(s); comp.push(s); }

    // --- CHOQUE: una lisozima de cerca con su nube de electrones ---
    const gX = gr("choque");
    const lisX = new THREE.Mesh(geoL, matL()); gX.add(lisX);
    const nube = new THREE.Points(nubeG, new THREE.PointsMaterial({ color: 0x7fd3ff, size: 1.1, transparent: true, opacity: .0, blending: THREE.AdditiveBlending, depthWrite: false })); gX.add(nube);
    const lineaRecta = new THREE.Line(new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(0, 0, 0), new THREE.Vector3(260, 0, 0)]), new THREE.LineDashedMaterial({ color: 0xffffff, dashSize: 5, gapSize: 4, transparent: true, opacity: 0 })); lineaRecta.computeLineDistances(); gX.add(lineaRecta);
    const ANG = 14 * Math.PI / 180; // exagerado para que se vea
    const arcoPts = []; for (let k = 0; k <= 30; k++) { const a = ANG * k / 30; arcoPts.push(new THREE.Vector3(Math.cos(a) * 110, Math.sin(a) * 110, 0)); }
    const arco = new THREE.Line(new THREE.BufferGeometry().setFromPoints(arcoPts), new THREE.LineBasicMaterial({ color: 0xffd23f, transparent: true, opacity: 0 })); gX.add(arco);

    // --- DETECTOR con anillos que se van formando ---
    const gD = gr("detector");
    const DET = 240, cv = document.createElement("canvas"); cv.width = cv.height = 1024; const cx = cv.getContext("2d");
    const texD = new THREE.CanvasTexture(cv); texD.colorSpace = THREE.SRGBColorSpace;
    const panel = new THREE.Mesh(new THREE.PlaneGeometry(DET, DET), new THREE.MeshBasicMaterial({ map: texD })); gD.add(panel);
    const marco = new THREE.Mesh(new THREE.BoxGeometry(DET + 16, DET + 16, 6), new THREE.MeshStandardMaterial({ color: 0x2a2f3f, metalness: .7, roughness: .4 })); marco.position.z = -3.6; gD.add(marco);
    const bs = new THREE.Mesh(new THREE.CylinderGeometry(5, 5, 14, 24), new THREE.MeshStandardMaterial({ color: 0x555a66, metalness: .8, roughness: .3 })); bs.rotation.x = Math.PI / 2; bs.position.z = 8; gD.add(bs);
    // distribución de los puntos: intensidad de la lisozima calculada (Debye) con los anillos realzados
    const QM = .45, qs = []; for (let q = .004; q <= QM; q += .004) qs.push(q);
    const Iq = debye(M.pts, qs).map((v, k) => v * Math.exp(-7 * qs[k] * qs[k]));
    const lI = Iq.map(v => Math.log(v)), tr = lI.map((v, k) => { let s = 0, n = 0; for (let j = k - 10; j <= k + 10; j++) if (lI[j] !== undefined) { s += lI[j]; n++; } return s / n; });
    const peso = qs.map((q, k) => Math.exp(.12 * tr[k] + 7 * (lI[k] - tr[k])) * q);
    const acum = []; let s0 = 0; peso.forEach(p => { s0 += p; acum.push(s0); });
    const NP = 90000, puntos = [], rr = azar(99);
    for (let k = 0; k < NP; k++) { const u = rr() * s0; let j = acum.findIndex(a => a >= u); const q = qs[j] + (rr() - .5) * .004; const a = rr() * 6.2832; const r = q / QM * 500; puntos.push([512 + Math.cos(a) * r, 512 + Math.sin(a) * r]); }
    let dibujados = -1;
    function detector(n, primero) {
      if (n < dibujados || dibujados < 0) { cx.fillStyle = "#0a0c16"; cx.fillRect(0, 0, 1024, 1024); cx.strokeStyle = "rgba(90,110,180,.18)"; cx.lineWidth = 1; for (let k = 0; k <= 1024; k += 64) { cx.beginPath(); cx.moveTo(k, 0); cx.lineTo(k, 1024); cx.moveTo(0, k); cx.lineTo(1024, k); cx.stroke(); } dibujados = 0; }
      cx.fillStyle = "rgba(255,214,120,.42)";
      for (let k = dibujados; k < n; k++) { const [x, y] = puntos[k]; cx.fillRect(x, y, 2.2, 2.2); }
      if (primero) { cx.fillStyle = "#fff"; cx.beginPath(); cx.arc(primero[0], primero[1], 7, 0, 6.3); cx.fill(); }
      dibujados = n; texD.needsUpdate = true;
    }
    const PRIMERO = [512 + 120, 512 - 40]; // donde cae el fotón protagonista
    const circ = new THREE.Mesh(new THREE.RingGeometry(.975, 1, 160), new THREE.MeshBasicMaterial({ color: 0x7fd3ff, transparent: true, opacity: 0, side: THREE.DoubleSide })); circ.position.z = 1; gD.add(circ);
    const zona = new THREE.Mesh(new THREE.CircleGeometry(1, 64), new THREE.MeshBasicMaterial({ color: 0x43d17a, transparent: true, opacity: 0, depthWrite: false })); zona.position.z = .8; gD.add(zona);
    const zonaExt = new THREE.Mesh(new THREE.RingGeometry(70, 118, 96), new THREE.MeshBasicMaterial({ color: 0xff6b55, transparent: true, opacity: 0, depthWrite: false, side: THREE.DoubleSide })); zonaExt.position.z = .8; gD.add(zonaExt);

    // --- SILUETA ---
    const gS = gr("silueta");
    const lisS = new THREE.Mesh(geoL, matL()); gS.add(lisS);
    const fant = []; const rf = azar(5); for (let k = 0; k < 36; k++) { const m = new THREE.Mesh(geoL, new THREE.MeshBasicMaterial({ color: 0xffc46b, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending })); m.rotation.set(rf() * 6.3, rf() * 6.3, rf() * 6.3); gS.add(m); fant.push(m); }
    const rg = radioGiro(M.pts).rg;
    const esferaRG = new THREE.Mesh(new THREE.SphereGeometry(rg, 48, 32), new THREE.MeshStandardMaterial({ color: 0xffd23f, transparent: true, opacity: 0, roughness: .25, depthWrite: false })); gS.add(esferaRG);
    const radioL = new THREE.Mesh(new THREE.CylinderGeometry(.5, .5, rg, 10), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0 })); radioL.rotation.z = Math.PI / 2; radioL.position.x = rg / 2; gS.add(radioL);
    const red = new THREE.Group(); gS.add(red); const mr = []; for (let i = 0; i < 3; i++) for (let j = 0; j < 2; j++) { const m = new THREE.Mesh(geoL, matL()); m.scale.setScalar(.35); m.position.set(38 + i * 14, -8 + j * 14, 0); red.add(m); mr.push(m); }
    const cruz = new THREE.Group(); red.add(cruz); [1, -1].forEach(sg => { const b = new THREE.Mesh(new THREE.BoxGeometry(70, 5, 2), new THREE.MeshBasicMaterial({ color: 0xff3b2f, transparent: true, opacity: 0 })); b.rotation.z = sg * .78; b.position.set(52, -1, 10); cruz.add(b); });

    // --- gráfica 2D (SVG) ---
    const svg = $("#grafica"), NSs = "http://www.w3.org/2000/svg";
    const el = (n, a, p) => { const e = document.createElementNS(NSs, n); for (const k in a) e.setAttribute(k, a[k]); (p || svg).appendChild(e); return e; };
    el("rect", { x: 0, y: 0, width: 520, height: 400, rx: 18, fill: "rgba(10,12,24,.86)", stroke: "#fff", "stroke-width": 3 });
    const gx = 70, gy = 40, gw = 420, gh = 290;
    el("line", { x1: gx, y1: gy + gh, x2: gx + gw, y2: gy + gh, stroke: "#fff", "stroke-width": 3 }); el("line", { x1: gx, y1: gy, x2: gx, y2: gy + gh, stroke: "#fff", "stroke-width": 3 });
    const tx = (s, a) => { const e = el("text", Object.assign({ fill: "#fff", "font-family": "Anton", "font-size": 24 }, a)); e.textContent = s; return e; };
    tx("q (Å⁻¹)", { x: gx + gw - 80, y: gy + gh + 44 }); tx("I(q)", { x: 14, y: gy + 20 });
    const qsG = []; for (let q = .004; q <= .4; q += .004) qsG.push(q);
    const curv = pts => { const I = debye(pts, qsG).map((v, k) => v * Math.exp(-7 * qsG[k] * qsG[k])); return I.map((v, k) => [gx + qsG[k] / .4 * gw, gy + (-Math.log10(v)) / 3.6 * gh]); };
    const c1 = curv(M.pts);
    const MH = molPuntos({ mol: "2HHB" }), c2 = curv(MH.pts.filter((_, k) => k % 2 === 0));
    const p1 = el("path", { fill: "none", stroke: "#ffd23f", "stroke-width": 5 }), p2 = el("path", { fill: "none", stroke: "#7fd3ff", "stroke-width": 4, "stroke-dasharray": "10 7" });
    const l1 = tx("lisozima", { fill: "#ffd23f", x: gx + 190, y: gy + 120, opacity: 0 }), l2 = tx("hemoglobina (más grande)", { fill: "#7fd3ff", x: gx + 40, y: gy + 250, opacity: 0 });
    const dPath = (c, p) => { const n = Math.max(2, Math.floor(c.length * p)); return "M" + c.slice(0, n).map(v => v[0].toFixed(1) + "," + Math.min(gy + gh, v[1]).toFixed(1)).join("L"); };

    const V = (x, y, z) => new THREE.Vector3(x, y, z);
    const B = (T, j) => T[Math.min(j, T.length - 1)];

    return function (t, P) {
      Object.values(grupos).forEach(g => g.visible = false); foton.visible = estela.visible = false; ocultaTags();
      svg.style.opacity = 0; $("#titulo").style.opacity = 0; polvo.visible = true;
      const lt = P.lt, T = P.T;
      cam.fov = 40; cam.up.set(0, 1, 0);
      switch (P.p) {
        case "gancho": {
          gG.visible = true; lisG.rotation.set(.3, lt * .25, 0);
          const d = mezcla(150, 75, suave(lt / 9)); cam.position.set(Math.sin(lt * .08) * 30, 14, d); cam.lookAt(0, 0, 0);
          const x = mezcla(-260, -30, suave((lt - .5) / 7)); ponFoton(V(x, 6, 10), V(1, 0, 0), 80);
          break;
        }
        case "anillo": {
          gA.visible = true;
          elec.forEach((s, k) => { const a = k / elec.length * 6.283 + lt * 1.4; s.position.set(Math.cos(a) * RA, 0, Math.sin(a) * RA); });
          const tS = B(T, 3) + .9; // «te sueltan»
          const aS = 0; const pS = V(Math.cos(aS) * RA, 0, Math.sin(aS) * RA), dS = V(0, 0, 1);
          if (lt > tS) { const d = (lt - tS) * 150; ponFoton(pS.clone().addScaledVector(dS, d), dS, Math.min(d, 60)); tag("tu", foton.position.clone().add(V(0, 6, 0)), "TÚ", entre(lt, tS, .3)); }
          else if (lt > B(T, 0) + .3) { const a = lt * 1.4; ponFoton(V(Math.cos(a) * RA, 0, Math.sin(a) * RA), V(-Math.sin(a), 0, Math.cos(a)), 30); tag("tu", foton.position.clone().add(V(0, 6, 0)), "TÚ", entre(lt, B(T, 0) + .3, .4)); }
          const orb = lt * .12; const fol = entre(lt, tS, 1.6);
          const camA = V(Math.sin(orb) * 330, 160 - 60 * entre(lt, B(T, 1), 3), Math.cos(orb) * 330);
          const camB = foton.position.clone().add(V(50, 22, -40));
          cam.position.copy(camA.lerp(camB, fol)); cam.lookAt(V(0, 0, 0).lerp(foton.position, fol));
          tag("sinc", V(-RA * .7, 14, -RA * .7), "SINCROTRÓN", entre(lt, B(T, 1), .5) * (1 - fol), "blanco");
          tag("el", elec[5].position.clone().add(V(0, 7, 0)), "electrones", entre(lt, B(T, 2), .5) * (1 - fol), "azul");
          break;
        }
        case "viaje": {
          gV.visible = true; polvo.visible = false;
          const xF = lt * 40; ponFoton(V(xF, 0, 0), V(1, 0, 0), 30);
          const lam = 14, a = ondaG.attributes.position; for (let k = 0; k < ondaN; k++) { const x = xF - 200 + k * .75; a.setXYZ(k, x, 7 * Math.sin((x - xF) * 2 * Math.PI / lam), 0); } a.needsUpdate = true;
          rayas.forEach(m => { const u = m.userData; m.position.set(xF + 300 - ((u.x0 + lt * u.v) % 600), u.y, u.z); });
          const pA = entre(lt, B(T, 1), .8); atomo.visible = pA > 0; atomo.position.set(xF + 18, -20, 0); atomo.scale.setScalar(Math.max(.01, pA) * (lam / 10));
          cam.position.set(xF - 10, 10, 75); cam.lookAt(xF + 8, -4, 0);
          tag("lam", V(xF - lam * 1.5, 12, 0), "λ = 1 Å", entre(lt, .4, .5), "azul");
          tag("at", V(xF + 18, -6, 0), "átomo", pA, "blanco");
          break;
        }
        case "capilar": {
          gC.visible = true; chispa.material.opacity = 0; comp.forEach(s => s.material.opacity = 0);
          lisos.forEach(m => { const u = m.userData; m.position.copy(u.p); m.rotation.set(u.e[0] + lt * u.v[0], u.e[1] + lt * u.v[1], u.e[2] + lt * u.v[2]); });
          const dive = entre(lt, B(T, 1) - .3, 4);
          cam.position.set(mezcla(-420, -40, dive), mezcla(60, 10, dive), mezcla(380, 150, dive)); cam.lookAt(mezcla(0, 20, dive), 0, 0);
          ponFoton(V(mezcla(-600, -160, suave(lt / 10)), 0, 0), V(1, 0, 0), 70);
          tag("cap", V(0, 170, capR), "CAPILAR", entre(lt, .8, .5) * (1 - dive), "blanco");
          tag("lis", lisos[3].position.clone().add(V(0, 16, 0)), "lisozima", entre(lt, B(T, 1) + 1.5, .5), "");
          break;
        }
        case "hermanos": {
          gC.visible = true;
          lisos.forEach(m => { const u = m.userData; m.position.copy(u.p); m.rotation.set(u.e[0] + lt * u.v[0], u.e[1] + lt * u.v[1], u.e[2] + lt * u.v[2]); });
          let imp = 0;
          comp.forEach((s, k) => { const u = s.userData; const x = -500 + ((u.f * 1020 + lt * u.v) % 1020); s.position.set(Math.min(x, XS - 16), u.y, u.z); s.material.opacity = x < XS - 16 ? .95 : 0; if (x > XS - 30 && x < XS + 10) imp++; });
          chispa.material.opacity = Math.min(1, .25 + imp * .2) * (0.7 + .3 * Math.sin(lt * 40));
          const tNo = B(T, 2);
          const xF = -260 + Math.min(lt, tNo) * 26 + Math.max(0, lt - tNo) * 60;
          const yF = lt > tNo ? (lt - tNo) * 8 : 0;
          ponFoton(V(xF, yF, 0), V(1, lt > tNo ? .12 : 0, 0).normalize(), 60); h2.material.opacity = .9;
          tag("tu", foton.position.clone().add(V(0, 12, 0)), "TÚ", 1);
          tag("bs", V(XS, 42, 0), "BEAM STOP", entre(lt, B(T, 1) + 1.2, .5), "blanco");
          const pc = entre(lt, B(T, 1), 3);
          cam.position.set(mezcla(-200, 150, pc), 120, mezcla(360, 420, pc)); cam.lookAt(mezcla(-60, 250, pc), 0, 0);
          if (lt > tNo) { cam.position.set(xF - 60, 50, 170); cam.lookAt(xF + 40, yF, 0); }
          break;
        }
        case "choque": {
          gX.visible = true; polvo.visible = true; h2.material.opacity = .5;
          lisX.rotation.set(.2, .6 + lt * .05, 0);
          nube.material.opacity = .55 * entre(lt, .3, 1.2); nube.rotation.copy(lisX.rotation);
          const tC = 2.2; // momento del roce
          const P0 = V(-220, 2, 0), P1 = V(-8, 2, 0);
          if (lt < tC) { const p = suave(lt / tC); ponFoton(P0.clone().lerp(P1, p), V(1, 0, 0), 60); }
          else { const d = (lt - tC) * 55; const dir = V(Math.cos(ANG), Math.sin(ANG), 0); const pts = []; for (let k = 0; k < 40; k++) { const s = d * k / 39; pts.push(k === 0 ? P1.clone().addScaledVector(V(-1, 0, 0), 60) : P1.clone().addScaledVector(dir, s)); } ponFotonCamino([P1.clone().add(V(-60, 0, 0)), P1.clone(), P1.clone().addScaledVector(dir, d)]); }
          lineaRecta.position.copy(P1); arco.position.copy(P1);
          lineaRecta.material.opacity = entre(lt, B(T, 1), .6) * .9; arco.material.opacity = entre(lt, B(T, 1) + .5, .6);
          tag("ang", P1.clone().add(V(118, 8, 0)), "2θ ≈ 0,5°  (dibujo exagerado)", entre(lt, B(T, 1) + .6, .6), "");
          tag("e", V(-20, 26, 0), "electrones", entre(lt, .6, .5) * (1 - entre(lt, B(T, 1), .5)), "azul");
          tag("tu", foton.position.clone().add(V(0, 8, 0)), "TÚ", 1);
          const pc = suave((lt - tC) / 6);
          cam.position.set(mezcla(-60, 60, pc), 30, mezcla(120, 190, pc)); cam.lookAt(mezcla(-30, 60, pc), 6, 0);
          break;
        }
        case "detector": {
          gD.visible = true; circ.material.opacity = zona.material.opacity = zonaExt.material.opacity = 0;
          const tH = 3.0, p = Math.min(1, lt / tH);
          const dst = V((PRIMERO[0] - 512) / 1024 * DET, -(PRIMERO[1] - 512) / 1024 * DET, 0);
          const org = V(-40, 80, 600);
          detector(0, lt > tH ? PRIMERO : null);
          if (lt < tH) ponFoton(org.clone().lerp(dst, suave(p)), dst.clone().sub(org).normalize(), 60);
          const fl = lt > tH ? Math.max(0, 1 - (lt - tH) / .6) : 0; if (fl > 0) { foton.visible = true; foton.position.copy(dst); h2.material.opacity = fl; }
          cam.position.set(mezcla(-160, -30, suave(lt / 5)), 40, mezcla(380, 230, suave(lt / 5))); cam.lookAt(0, 0, 0);
          tag("det", V(0, DET / 2 + 14, 0), "DETECTOR", entre(lt, .8, .5), "blanco");
          tag("pt", dst.clone().add(V(0, 6, 0)), "tu punto", entre(lt, B(T, 1), .5), "");
          break;
        }
        case "anillos": {
          gD.visible = true;
          const n = Math.floor(NP * suave(Math.min(1, lt / 7)) ** 1.2); detector(n, lt < 3 ? PRIMERO : null);
          cam.position.set(Math.sin(lt * .05) * 20, 0, mezcla(230, 190, suave(lt / 8))); cam.lookAt(0, 0, 0);
          const tq = B(T, 3), tc = B(T, 4), tf = B(T, 5);
          const rq = (q) => q / QM * 500 / 1024 * DET;
          const pq = entre(lt, tq, .5) * (1 - entre(lt, tc, .4)); const rAct = rq(mezcla(.05, .2, suave((lt - tq) / 4)));
          circ.scale.setScalar(rAct); circ.material.opacity = pq;
          tag("q", V(rAct * .72, rAct * .72, 0), "un anillo = un valor de q", pq, "azul");
          zona.scale.setScalar(rq(.09)); zona.material.opacity = .35 * entre(lt, tc, .5) * (1 - entre(lt, tf, .4));
          tag("gr", V(0, rq(.09) + 4, 0), "q pequeño → LO GRANDE", entre(lt, tc, .5) * (1 - entre(lt, tf, .4)), "");
          zonaExt.material.opacity = .3 * entre(lt, tf, .5);
          tag("de", V(0, -rq(.36), 0), "q grande → detalles", entre(lt, tf, .5), "rojo");
          tag("az", V(-DET * .3, DET * .42, 0), "todas las direcciones iguales", entre(lt, B(T, 2), .5) * (1 - entre(lt, tq, .4)), "blanco");
          break;
        }
        case "curva": {
          gD.visible = true; detector(NP, null);
          cam.position.set(95, 0, 330); cam.lookAt(95, 0, 0);
          svg.style.opacity = entre(lt, .2, .6);
          p1.setAttribute("d", dPath(c1, Math.min(1, lt / 4))); l1.setAttribute("opacity", lt > 2.5 ? 1 : 0);
          const p = entre(lt, B(T, 1) + 1, .01) ? Math.min(1, (lt - B(T, 1) - 1) / 3) : 0; p2.setAttribute("d", p > 0 ? dPath(c2, p) : ""); l2.setAttribute("opacity", p > .5 ? 1 : 0);
          circ.scale.setScalar(Math.max(1, (lt / 4) * DET / 2 * .98)); circ.material.opacity = lt < 4.2 ? .9 : 0; zona.material.opacity = zonaExt.material.opacity = 0;
          break;
        }
        case "silueta": {
          gS.visible = true;
          lisS.rotation.set(.3, lt * .22, 0); fant.forEach(m => { m.position.set(0, 0, 0); });
          const pSil = entre(lt, B(T, 1), 2.5);
          lisS.material.opacity = 1 - .85 * pSil; fant.forEach(m => m.material.opacity = .022 * pSil);
          const pRG = entre(lt, B(T, 2) + .3, 1); esferaRG.material.opacity = .35 * pRG; radioL.material.opacity = pRG;
          const pR = entre(lt, B(T, 4), .6); mr.forEach(m => m.material.opacity = pR); red.visible = pR > 0; cruz.children.forEach(b => b.material.opacity = entre(lt, B(T, 4) + 1.2, .3));
          tag("rg", V(rg / 2, 4, 0), "RG = 14 Å", pRG, "");
          tag("sil", V(0, 30, 0), "SILUETA", entre(lt, B(T, 1) + 1, .5) * (1 - pRG), "");
          tag("cr", V(52, 24, 0), "cristal", pR, "blanco");
          const d = mezcla(120, 95, suave(lt / 12)); cam.position.set(Math.sin(lt * .07) * 20 + 26 * pR, 10, d + 20 * pR); cam.lookAt(24 * pR, 0, 0);
          break;
        }
        case "final": {
          gS.visible = true; red.visible = false; lisS.material.opacity = .15; fant.forEach(m => m.material.opacity = .02); esferaRG.material.opacity = .2; radioL.material.opacity = 0;
          lisS.rotation.set(.3, lt * .22, 0);
          cam.position.set(0, 10, 130 + lt * 3); cam.lookAt(0, 0, 0);
          $("#titulo").style.opacity = entre(lt, .2, .6); $("#titulo").style.transform = `scale(${(1.15 - .15 * suave(lt / .8)).toFixed(3)})`;
          break;
        }
      }
      cam.updateProjectionMatrix();
      // gauge de energía: siempre al 100 % (dispersión elástica); late en la frase de la energía
      const vis = P.p && P.p !== "gancho" && P.p !== "final" ? 1 : 0;
      const kE = G.frases.findIndex(f => /energía/.test(f.t)), late = kE >= 0 && t > L.frases[kE].ini && t < L.frases[kE].fin + .5 ? 1 : 0;
      ["#gauge", "#gaugeEt", "#gaugeV"].forEach(s => $(s).style.opacity = vis);
      $("#gauge").style.boxShadow = late ? `0 0 ${18 + 12 * Math.sin(t * 12)}px #43d17a` : "none";
      R.render(S, cam);
    };
  };


  // =====================================================================================
  //   ESCENA «saxs_rg»: eres un átomo de la lisozima → radio de giro, despliegue, Dmax, forma
  // =====================================================================================
  ESCENAS.saxs_rg = function () {
    const S = new THREE.Scene(); luces(S); S.add(new THREE.AmbientLight(0x6070a0, .6));
    const grupos = {}; const gr = n => { const g = new THREE.Group(); g.visible = false; S.add(g); grupos[n] = g; return g; };
    const rnd = azar(11), V = (x, y, z) => new THREE.Vector3(x, y, z), B = (T, j) => T[Math.min(j, T.length - 1)];
    const pg = new THREE.BufferGeometry(), pp = []; for (let k = 0; k < 1500; k++) pp.push((rnd() - .5) * 3000, (rnd() - .5) * 2000, -400 - rnd() * 1500);
    pg.setAttribute("position", new THREE.Float32BufferAttribute(pp, 3));
    S.add(new THREE.Points(pg, new THREE.PointsMaterial({ color: 0x6d7cff, size: 2.2, transparent: true, opacity: .5 })));
    const matT = () => new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .4, metalness: .05, transparent: true, opacity: 1 });
    function molMesh(id, grosor) { const M = molPuntos({ mol: id }), g = new THREE.Group(); M.trozos.forEach(([a, b]) => g.add(new THREE.Mesh(tubo(M.pts.slice(a, b), M.ss.slice(a, b), grosor || 1.25), matT()))); g.userData.M = M; return g; }
    const opa = (g, o) => g.traverse(m => { if (m.material) { m.material.opacity = o; m.visible = o > .01; } });
    const esferaT = (r, c, o) => new THREE.Mesh(new THREE.SphereGeometry(r, 48, 32), new THREE.MeshStandardMaterial({ color: c, transparent: true, opacity: o || 0, roughness: .25, depthWrite: false }));
    const barra = (c, r) => new THREE.Mesh(new THREE.CylinderGeometry(r || .5, r || .5, 1, 12), new THREE.MeshBasicMaterial({ color: c, transparent: true, opacity: 0 }));
    function entreDos(m, a, b) { const d = b.clone().sub(a), L = d.length(); m.position.copy(a).addScaledVector(d, .5); m.scale.set(1, Math.max(.001, L), 1); m.quaternion.setFromUnitVectors(V(0, 1, 0), d.normalize()); }

    // --- GANCHO: una pelota y luego la lisozima ---
    const gG = gr("gancho");
    const pelota = esferaT(16, 0xff8a3d, 1); gG.add(pelota); const radP = barra(0xffffff, .5); gG.add(radP);
    const lisG = molMesh("1LYZ"); gG.add(lisG);

    // --- GALERÍA: cuatro proteínas a la misma escala ---
    const gA = gr("galeria");
    const gal = [["1LYZ", "Lisozima", -150], ["2HHB", "Hemoglobina", -60], ["1CLL", "Calmodulina", 45], ["1CAG", "Colágeno (trozo)", 140]].map(([id, n, x]) => { const m = molMesh(id, id === "1CAG" ? 1.2 : 1.25); m.position.x = x; gA.add(m); return { m, n }; });
    gal[3].m.rotation.z = 1.2;

    // --- la lisozima átomo a átomo ---
    const gL = gr("lis");
    const ML = molPuntos({ mol: "1LYZ" }), N = ML.pts.length, P0 = ML.pts.map(v => v.clone());
    const RG0 = radioGiro(P0).rg, DM = dmax(P0), YO = DM.a, OTRO = DM.b;
    let P1 = construyeMol({ mol: "1LYZ", tipo: "desplegada" }).pts; { const r1 = radioGiro(P1).rg; P1 = P1.map(v => v.multiplyScalar(35 / r1)); }
    const tuboL = new THREE.Mesh(tubo(P0, ML.ss, 1.25), matT()); gL.add(tuboL);
    const bolas = new THREE.InstancedMesh(new THREE.SphereGeometry(1.5, 14, 10), new THREE.MeshStandardMaterial({ roughness: .35 }), N); gL.add(bolas);
    const rmax = Math.max(...P0.map(v => v.length()));
    const colD = P0.map(v => new THREE.Color().setHSL(.62 - .62 * Math.min(1, v.length() / rmax), .85, .55)), blanco = new THREE.Color(0xdde3f5);
    const cadG = new THREE.BufferGeometry(); cadG.setAttribute("position", new THREE.Float32BufferAttribute(new Array(N * 3).fill(0), 3));
    const cadena = new THREE.Line(cadG, new THREE.LineBasicMaterial({ color: 0xb9c4e8, transparent: true, opacity: 0 })); gL.add(cadena);
    const linG = new THREE.BufferGeometry(); linG.setAttribute("position", new THREE.Float32BufferAttribute(new Array(N * 6).fill(0), 3));
    const lineas = new THREE.LineSegments(linG, new THREE.LineBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0 })); gL.add(lineas);
    const centro = new THREE.Mesh(new THREE.SphereGeometry(2.2, 20, 14), new THREE.MeshBasicMaterial({ color: 0xffffff })); gL.add(centro);
    const haloC = halo(0xffffff, 18); gL.add(haloC);
    const yoH = halo(0xffe27a, 16); gL.add(yoH);
    const miLinea = barra(0xffd23f, .6); gL.add(miLinea);
    const esfRG = esferaT(1, 0xffd23f); gL.add(esfRG);
    const linDM = barra(0x4fb0ff, .8); gL.add(linDM);
    const dm = new THREE.Object3D();
    function ponAtomos(P, fCol, escala) {
      const c = new THREE.Color();
      for (let k = 0; k < N; k++) { dm.position.copy(P[k]); dm.scale.setScalar(k === YO ? 1.8 * escala : escala); dm.updateMatrix(); bolas.setMatrixAt(k, dm.matrix); c.copy(blanco).lerp(colD[k], fCol); if (k === YO) c.set(0xffe27a); bolas.setColorAt(k, c); }
      bolas.instanceMatrix.needsUpdate = true; bolas.instanceColor.needsUpdate = true;
      const a = cadG.attributes.position; P.forEach((v, k) => a.setXYZ(k, v.x, v.y, v.z)); a.needsUpdate = true;
      const l = linG.attributes.position; P.forEach((v, k) => { l.setXYZ(2 * k, 0, 0, 0); l.setXYZ(2 * k + 1, v.x, v.y, v.z); }); l.needsUpdate = true;
    }
    const mezclaP = u => P0.map((v, k) => v.clone().lerp(P1[k], u));

    // --- PESA: lisozima frente a calmodulina ---
    const gP = gr("pesa");
    const pes = [["1LYZ", -70], ["1CLL", 60]].map(([id, x]) => { const m = molMesh(id); m.position.x = x; gP.add(m); const M = m.userData.M, r = radioGiro(M.pts).rg, d = dmax(M.pts); const e = esferaT(r, 0xffd23f); e.position.x = x; gP.add(e); const l = barra(0x4fb0ff, .8); gP.add(l); entreDos(l, M.pts[d.a].clone().add(V(x, 0, 0)), M.pts[d.b].clone().add(V(x, 0, 0))); return { m, e, l, x, r, d }; });

    // --- COCIENTE: esfera, lisozima y colágeno ---
    const gQ = gr("cociente");
    const esfQ = esferaT(18, 0xffb347, .9); esfQ.position.x = -120; gQ.add(esfQ);
    const lisQ = molMesh("1LYZ"); gQ.add(lisQ);
    const colQ = molMesh("1CAG", 1.2); colQ.position.x = 125; colQ.rotation.z = 1.2; gQ.add(colQ);

    return function (t, P) {
      Object.values(grupos).forEach(g => g.visible = false); ocultaTags(); $("#titulo").style.opacity = 0;
      const lt = P.lt, T = P.T; cam.fov = 40;
      switch (P.p) {
        case "gancho": {
          gG.visible = true; lisG.rotation.set(.3, lt * .25, 0); pelota.rotation.y = lt * .3;
          const pM = entre(lt, B(T, 2), 1.2); pelota.material.opacity = 1 - pM; pelota.visible = pM < 1; opa(lisG, pM);
          radP.material.opacity = entre(lt, B(T, 1) + .6, .4) * (1 - pM); entreDos(radP, V(0, 0, 0), V(16, 0, 0).applyAxisAngle(V(0, 1, 0), -.5));
          tag("r", V(8, 4, 8), "radio", radP.material.opacity, "");
          cam.position.set(Math.sin(lt * .1) * 20, 10, mezcla(140, 90, suave(lt / 8))); cam.lookAt(0, 0, 0);
          break;
        }
        case "galeria": {
          gA.visible = true;
          gal.forEach((g, k) => { const a = k === 0 ? entre(lt, .2, .6) : entre(lt, B(T, k + 1) - .2, .6); opa(g.m, a); g.m.rotation.y = .4 + lt * .2; tag("g" + k, V(g.m.position.x, -62, 0), g.n, a * (k === 0 ? 1 : 1), k === 3 ? "azul" : "blanco"); });
          const foco = [0, 0, 1, 2, 3, -1][Math.min(T.findIndex((x, j) => j + 1 >= T.length || lt < T[j + 1]), 5)];
          const cx = foco < 0 ? 0 : mezcla(0, gal[foco].m.position.x, .35);
          cam.position.set(cx, 20, 360); cam.lookAt(cx, 0, 0);
          if (lt > B(T, 5)) tag("f", V(0, 75, 0), "FORMA → FUNCIÓN", entre(lt, B(T, 5) + .5, .5), "");
          break;
        }
        case "atomo": {
          gL.visible = true; const pT = 1 - entre(lt, .5, 1.5); tuboL.material.opacity = .25 + .75 * pT;
          ponAtomos(P0, entre(lt, B(T, 4), 1), 1 - pT * .6); cadena.material.opacity = 0; lineas.material.opacity = 0; esfRG.material.opacity = 0; linDM.material.opacity = 0;
          const pc = entre(lt, B(T, 2), .5); centro.visible = haloC.visible = pc > 0; haloC.material.opacity = pc;
          yoH.position.copy(P0[YO]); yoH.material.opacity = entre(lt, B(T, 1), .5);
          miLinea.material.opacity = entre(lt, B(T, 3), .5); entreDos(miLinea, V(0, 0, 0), P0[YO].clone().multiplyScalar(Math.min(1, (lt - B(T, 3)) / .8 + .001)));
          tag("tu", P0[YO].clone().add(V(0, 5, 0)), "TÚ", entre(lt, B(T, 1), .5));
          tag("c", V(0, -6, 0), "centro", pc * (1 - entre(lt, B(T, 4), .5)), "blanco");
          tag("ri", P0[YO].clone().multiplyScalar(.5).add(V(0, 4, 0)), "r i = " + P0[YO].length().toFixed(0) + " Å", miLinea.material.opacity, "azul");
          const yo = P0[YO].clone(), fc = entre(lt, B(T, 1) - .3, 2.5) * (1 - entre(lt, B(T, 3) + .5, 2));
          const cA = V(Math.sin(lt * .08) * 30, 20, 95), cB = yo.clone().multiplyScalar(1.6).add(V(10, 8, 20));
          cam.position.copy(cA.lerp(cB, fc)); cam.lookAt(V(0, 0, 0).lerp(yo, fc * .8));
          break;
        }
        case "lineas": {
          gL.visible = true; tuboL.material.opacity = .15; ponAtomos(P0, 1, .6); centro.visible = haloC.visible = true; haloC.material.opacity = 1;
          const pL = entre(lt, .3, 1.5); lineas.material.opacity = .5 * pL * (B(T, 1) < lt && lt < B(T, 2) ? .7 + .3 * Math.sin(lt * 9) : 1);
          miLinea.material.opacity = 1; entreDos(miLinea, V(0, 0, 0), P0[YO]); yoH.material.opacity = 1; yoH.position.copy(P0[YO]);
          const pR = entre(lt, B(T, 2), 1.5); esfRG.material.opacity = .3 * pR; esfRG.scale.setScalar(RG0 * suave(pR)); lineas.material.opacity *= 1 - .6 * pR;
          tag("rg", V(0, RG0 + 4, 0), "RG = 14 Å", entre(lt, B(T, 2) + .8, .5), "");
          tag("tu", P0[YO].clone().add(V(0, 5, 0)), "TÚ (lejos: pesas más)", entre(lt, B(T, 4), .5) * (1 - entre(lt, B(T, 5), .5)));
          tag("cu", V(-30, 32, 0), "√( media de r i² )", entre(lt, B(T, 1) + .5, .5) * (1 - entre(lt, B(T, 3), .5)), "azul");
          cam.position.set(Math.sin(lt * .1) * 95, 25, Math.cos(lt * .1) * 95); cam.lookAt(0, 0, 0);
          break;
        }
        case "despliega": {
          gL.visible = true; tuboL.material.opacity = 0; tuboL.visible = false;
          const u = suave(entre(lt, .6, 6)), Pu = mezclaP(u); ponAtomos(Pu, 1, .7); cadena.material.opacity = .8; lineas.material.opacity = 0; miLinea.material.opacity = 1; entreDos(miLinea, V(0, 0, 0), Pu[YO]);
          yoH.position.copy(Pu[YO]); yoH.material.opacity = 1; centro.visible = true; haloC.material.opacity = 1;
          const rgU = radioGiro(Pu).rg; esfRG.scale.setScalar(rgU); esfRG.material.opacity = .22;
          tag("rg", V(0, rgU + 5, 0), "RG = " + rgU.toFixed(0) + " Å", 1, "");
          tag("tu", Pu[YO].clone().add(V(0, 5, 0)), "TÚ", 1);
          const d = mezcla(95, 230, u); cam.position.set(Math.sin(lt * .08) * d * .3, 30, d); cam.lookAt(0, 0, 0);
          if (lt > B(T, 4)) tag("des", V(0, -rgU - 12, 0), "DESNATURALIZADA", entre(lt, B(T, 4) + .4, .4), "rojo");
          break;
        }
        case "dmax": {
          gL.visible = true; const u = 1 - suave(entre(lt, 0, 1.8)), Pu = mezclaP(u); ponAtomos(Pu, 1, .8); cadena.material.opacity = .5 * u;
          tuboL.visible = true; tuboL.material.opacity = .35 * (1 - u); lineas.material.opacity = 0; miLinea.material.opacity = 0;
          const r = radioGiro(Pu).rg; esfRG.scale.setScalar(r); esfRG.material.opacity = .15 * (1 - entre(lt, B(T, 1), .5));
          yoH.position.copy(Pu[YO]); yoH.material.opacity = 1; centro.visible = false; haloC.material.opacity = 0;
          const pD = entre(lt, B(T, 1) + .4, 1.5); linDM.material.opacity = pD > 0 ? 1 : 0; entreDos(linDM, Pu[YO], Pu[YO].clone().lerp(Pu[OTRO], Math.max(.001, suave(pD))));
          tag("tu", Pu[YO].clone().add(V(0, 5, 0)), "TÚ", 1);
          tag("ot", Pu[OTRO].clone().add(V(0, -6, 0)), "el más lejano", entre(lt, B(T, 1) + 1.5, .4), "azul");
          tag("dm", Pu[YO].clone().lerp(Pu[OTRO], .5).add(V(0, 8, 0)), "Dmax = 44 Å", entre(lt, B(T, 2) + .4, .4), "azul");
          cam.position.set(Math.sin(lt * .07 + .4) * 110, 20, Math.cos(lt * .07 + .4) * 110); cam.lookAt(0, 0, 0);
          break;
        }
        case "pesa": {
          gP.visible = true;
          pes.forEach((q, k) => { const a = k === 0 ? 1 : entre(lt, .3, .8); opa(q.m, a); q.m.rotation.y = .3 + lt * .15 * (k ? 1 : -1); q.e.rotation.copy(q.m.rotation);
            const pR = entre(lt, B(T, 2), .8); q.e.material.opacity = .25 * pR; q.e.scale.setScalar(1); q.e.position.x = q.x;
            q.l.material.opacity = pR; q.l.visible = false; // la línea se recoloca con la rotación
            tag("n" + k, V(q.x, -58, 0), k ? "Calmodulina · 144 residuos" : "Lisozima · 129 residuos", a, "blanco");
            tag("v" + k, V(q.x, q.r + 8, 0), `RG ${q.r.toFixed(0)} Å · Dmax ${q.d.d.toFixed(0)} Å`, pR, k ? "rojo" : ""); });
          cam.position.set(0, 20, 300); cam.lookAt(0, 0, 0);
          if (lt > B(T, 3)) tag("rep", V(0, 80, 0), "cómo se reparte la masa", entre(lt, B(T, 3) + .5, .5), "azul");
          break;
        }
        case "cociente": {
          gQ.visible = true; lisQ.rotation.y = lt * .2; colQ.rotation.y = lt * .15; esfQ.material.opacity = .9;
          const a2 = entre(lt, B(T, 2), .5), a3 = entre(lt, B(T, 3), .5), a4 = entre(lt, B(T, 4), .5);
          opa(lisQ, .15 + .85 * a3); opa(colQ, .15 + .85 * a4); esfQ.material.opacity = .15 + .75 * a2;
          tag("q1", V(-120, -40, 0), "esfera: 2,6", a2, "");
          tag("q2", V(0, -45, 0), "≈ 3 → globular", a3, "blanco");
          tag("q3", V(125, -62, 0), "≫ 3 → alargada", a4, "rojo");
          tag("fr", V(0, 65, 0), "Dmax / RG", entre(lt, B(T, 1), .5), "azul");
          if (lt > B(T, 5)) { lisQ.scale.setScalar(1 + .12 * Math.sin((lt - B(T, 5)) * 5)); tag("lg", V(0, 45, 0), "+ ligando → cambia RG", entre(lt, B(T, 5) + .4, .4), ""); } else lisQ.scale.setScalar(1);
          cam.position.set(0, 20, 330); cam.lookAt(0, 0, 0);
          break;
        }
        case "final": {
          gL.visible = true; tuboL.visible = true; tuboL.material.opacity = .3; ponAtomos(P0, 1, .6); cadena.material.opacity = 0; lineas.material.opacity = .15; miLinea.material.opacity = 0; linDM.material.opacity = 0;
          esfRG.scale.setScalar(RG0); esfRG.material.opacity = .25; centro.visible = true; yoH.material.opacity = 0;
          cam.position.set(Math.sin(lt * .1) * 120, 15, Math.cos(lt * .1) * 120); cam.lookAt(0, 0, 0);
          $("#titulo").style.opacity = entre(lt, .2, .6); $("#titulo").style.transform = `scale(${(1.15 - .15 * suave(lt / .8)).toFixed(3)})`;
          break;
        }
      }
      cam.updateProjectionMatrix(); R.render(S, cam);
    };
  };

  ESCENAS.vacia = function () {
    const S = new THREE.Scene(), rnd = azar(3), pg = new THREE.BufferGeometry(), pp = [];
    for (let k = 0; k < 1800; k++) pp.push((rnd() - .5) * 3000, (rnd() - .5) * 2000, -400 - rnd() * 1500);
    pg.setAttribute("position", new THREE.Float32BufferAttribute(pp, 3));
    S.add(new THREE.Points(pg, new THREE.PointsMaterial({ color: 0x6d7cff, size: 2.2, transparent: true, opacity: .5 })));
    return function (t, P) { ocultaTags(); $("#titulo").style.opacity = 0; cam.fov = 40; cam.position.set(Math.sin(t * .02) * 80, 0, 600); cam.lookAt(0, 0, 0); cam.updateProjectionMatrix();
      if (P.p === "final") { $("#titulo").style.opacity = entre(P.lt, .2, .6); $("#titulo").style.transform = `scale(${(1.15 - .15 * suave(P.lt / .8)).toFixed(3)})`; }
      R.render(S, cam); };
  };
  // planos genéricos: escenarios 3D/gráficas de tres.js («tres») y pizarra de ecuaciones («pizarra»)
  const EXTRA = {};
  function preparaExtras() {
    const ks = G.frases.map((f, k) => abrePlano(f) ? k : -1).filter(k => k >= 0);
    ks.forEach((k0, n) => {
      const f = G.frases[k0], k1 = n + 1 < ks.length ? ks[n + 1] : G.frases.length;
      const T = L.frases.slice(k0, k1).map(x => x.ini - L.frases[k0].ini + .35);
      if (f.tres) {
        const div = document.createElement("div"); div.style.cssText = "position:absolute;inset:0;opacity:0"; $("#tresCapa").appendChild(div);
        const anim = []; window.construyeTres(Object.assign({ beats: T.map(() => ({})) }, f.tres), div, anim, T);
        EXTRA["tres:" + k0] = { div, fn: anim[0].fn };
      } else if (f.pizarra) EXTRA["piz:" + k0] = { piz: f.pizarra };
    });
  }
  function extras(P) {
    Object.entries(EXTRA).forEach(([k, e]) => { if (e.div) { const on = k === P.p; e.div.style.opacity = on ? 1 : 0; if (on) e.fn(P.lt); } });
    const pz = $("#pizarra"), e = EXTRA[P.p];
    if (e && e.piz) {
      if (pz._k !== P.p) { pz._k = P.p; pz.innerHTML = (e.piz.titulo ? `<div class="tt">${e.piz.titulo}</div>` : "") + e.piz.lineas.map(l => `<div class="l ${l.c || ""}">${l.t}</div>`).join(""); let fs = 38; pz.style.fontSize = fs + "px"; while (pz.scrollHeight > pz.clientHeight + 2 && fs > 20) { fs -= 2; pz.style.fontSize = fs + "px"; } }
      pz.style.opacity = entre(P.lt, 0, .4);
      [...pz.querySelectorAll(".l")].forEach((d, j) => { const a = entre(P.lt, P.T[Math.min(e.piz.lineas[j].en || 0, P.T.length - 1)] - .1, .4); d.style.opacity = a; d.style.transform = `translateX(${((1 - a) * 30).toFixed(1)}px)`; });
    } else pz.style.opacity = 0;
  }
  window.inicia = function (guion, linea) {
    G = guion; L = linea;
    R = new THREE.WebGLRenderer({ canvas: $("#gl"), antialias: true, preserveDrawingBuffer: true });
    R.setPixelRatio(1); R.setSize(W, H, false); R.setClearColor(0x05070f, 1); R.outputColorSpace = THREE.SRGBColorSpace;
    cam = new THREE.PerspectiveCamera(40, W / H, .5, 6000);
    ESCENA = ESCENAS[guion.escena || "vacia"]();
    preparaExtras();
    $("#marca").textContent = guion.marca || "";
    if (guion.titulo) { $("#titulo .g").textContent = guion.titulo.g; $("#titulo .s").textContent = guion.titulo.s || ""; if (guion.titulo.tam) $("#titulo .g").style.fontSize = guion.titulo.tam + "px"; }
    return Promise.all([document.fonts.ready].concat(window.ESPERAS || []));
  };
  window.situa = function (t) {
    const P = planoEn(t);
    ESCENA(t, P); extras(P);
    // fundido a negro entre planos
    let f = 1; G.frases.forEach((fr, k) => { if (abrePlano(fr) && k > 0) { const a = L.frases[k].ini - .35; f = Math.min(f, Math.min(1, Math.abs(t - a) / .3)); } });
    $("#gl").style.opacity = f.toFixed(3);
    subtitulos(t); hud(t);
  };
})();
