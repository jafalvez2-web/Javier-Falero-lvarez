/* Escenas 3D (Three.js) para el motor de vídeo.
   Tipo de escena: { "tipo": "tres", "escenario": "<nombre>", ...parámetros, "beats": [...] }
   Todo es determinista: cada fotograma se dibuja en función del tiempo local lt (segundos desde que empieza la escena)
   y de los inicios de las frases (T[j]). Un único WebGLRenderer compartido pinta en un lienzo 2D propio de cada escena. */
(function () {
  const NS = "http://www.w3.org/2000/svg";
  const W = 1240, H = 614;
  let R = null;
  function renderer() {
    if (R) return R;
    R = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true });
    R.setPixelRatio(1); R.setSize(W, H, false); R.setClearColor(0x000000, 0);
    R.outputColorSpace = THREE.SRGBColorSpace;
    return R;
  }
  const suave = x => { x = Math.max(0, Math.min(1, x)); return x * x * (3 - 2 * x); };
  const entre = (lt, a, d) => suave((lt - a) / (d || 1));
  const mezcla = (a, b, p) => a + (b - a) * p;
  function azar(sem) { let s = sem >>> 0; return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; }
  const C = { tinta: "#2b2b3a", naranja: "#e0761a", morado: "#6b4fbb", verde: "#2f8f5b", azul: "#2f6fb8", rojo: "#c8453a", gris: "#8a8a99" };

  // ---------- capa de etiquetas (SVG encima del 3D) ----------
  function capaEtiquetas(caja) {
    const svg = document.createElementNS(NS, "svg"); svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.style.cssText = "position:absolute;inset:0;width:100%;height:100%;pointer-events:none;overflow:visible";
    caja.appendChild(svg);
    const lista = {};
    return {
      svg,
      pon(id, x, y, txt, op, color, dx, dy) { // punto (x,y) en px, etiqueta desplazada (dx,dy)
        let e = lista[id];
        if (!e) {
          e = lista[id] = { g: document.createElementNS(NS, "g") }; svg.appendChild(e.g);
          e.l = document.createElementNS(NS, "line"); e.c = document.createElementNS(NS, "circle"); e.r = document.createElementNS(NS, "rect"); e.t = document.createElementNS(NS, "text");
          [e.l, e.c, e.r, e.t].forEach(n => e.g.appendChild(n));
          e.t.setAttribute("font-family", "Nunito"); e.t.setAttribute("font-weight", "800"); e.t.setAttribute("font-size", "19");
          e.r.setAttribute("rx", 9); e.r.setAttribute("fill", "#fff"); e.c.setAttribute("r", 4);
        }
        const col = color || C.tinta; dx = dx ?? 60; dy = dy ?? -40;
        e.g.setAttribute("opacity", op);
        const w0 = 11 * txt.length + 18;
        let lx = x + dx, ly = y + dy;
        if (dx >= 0) lx = Math.min(lx, W - 8 - w0); else lx = Math.max(lx, 8 + w0);
        lx = Math.max(8, Math.min(W - 8, lx)); ly = Math.max(24, Math.min(H - 20, ly));
        e.l.setAttribute("x1", x); e.l.setAttribute("y1", y); e.l.setAttribute("x2", lx); e.l.setAttribute("y2", ly);
        e.l.setAttribute("stroke", col); e.l.setAttribute("stroke-width", 2);
        e.c.setAttribute("cx", x); e.c.setAttribute("cy", y); e.c.setAttribute("fill", col);
        if (e.t.textContent !== txt) e.t.textContent = txt;
        const w = 11 * txt.length + 18;
        const rx = dx >= 0 ? lx : lx - w;
        e.r.setAttribute("x", rx); e.r.setAttribute("y", ly - 16); e.r.setAttribute("width", w); e.r.setAttribute("height", 30);
        e.r.setAttribute("stroke", col); e.r.setAttribute("stroke-width", 2);
        e.t.setAttribute("x", rx + 9); e.t.setAttribute("y", ly + 6); e.t.setAttribute("fill", col);
      },
    };
  }
  function proyecta(v, cam) { const p = v.clone().project(cam); return [(p.x + 1) / 2 * W, (1 - p.y) / 2 * H, p.z]; }

  // ---------- gráfica (SVG) ----------
  function grafica(padre, x0, y0, w, h, ej) {
    const g = document.createElementNS(NS, "g"); g.setAttribute("transform", `translate(${x0},${y0})`); padre.appendChild(g);
    const mk = (tag, at) => { const n = document.createElementNS(NS, tag); for (const k in at) n.setAttribute(k, at[k]); g.appendChild(n); return n; };
    mk("rect", { x: -70, y: -46, width: w + 100, height: h + 120, rx: 18, fill: "#fff", opacity: .92, stroke: "#e4e0d6", "stroke-width": 2 });
    mk("line", { x1: 0, y1: h, x2: w, y2: h, stroke: C.tinta, "stroke-width": 2.5 });
    mk("line", { x1: 0, y1: h, x2: 0, y2: 0, stroke: C.tinta, "stroke-width": 2.5 });
    const tx = (t, at) => { const n = mk("text", Object.assign({ "font-family": "Nunito", "font-weight": 700, "font-size": 17, fill: C.tinta }, at)); n.textContent = t; return n; };
    tx(ej.x, { x: w / 2, y: h + 52, "text-anchor": "middle", "font-size": 19, "font-weight": 800 });
    const yl = tx(ej.y, { x: -50, y: h / 2, "text-anchor": "middle", "font-size": 19, "font-weight": 800 }); yl.setAttribute("transform", `rotate(-90 -50 ${h / 2})`);
    const sx = v => (v - ej.x0) / (ej.x1 - ej.x0) * w, sy = v => h - (v - ej.y0) / (ej.y1 - ej.y0) * h;
    (ej.marcasX || []).forEach(v => { mk("line", { x1: sx(v), y1: h, x2: sx(v), y2: h + 6, stroke: C.tinta, "stroke-width": 2 }); tx(String(v).replace(".", ","), { x: sx(v), y: h + 26, "text-anchor": "middle" }); });
    (ej.marcasY || []).forEach(v => { mk("line", { x1: -6, y1: sy(v), x2: 0, y2: sy(v), stroke: C.tinta, "stroke-width": 2 }); tx(String(v).replace(".", ","), { x: -10, y: sy(v) + 6, "text-anchor": "end" }); });
    if (ej.titulo) tx(ej.titulo, { x: w / 2, y: -16, "text-anchor": "middle", "font-size": 21, "font-weight": 800, fill: C.morado });
    return { g, mk, tx, sx, sy, w, h };
  }
  const camino = (pts) => pts.map((p, i) => (i ? "L" : "M") + p[0].toFixed(1) + " " + p[1].toFixed(1)).join(" ");

  // ---------- proteína desde window.PDB ----------
  function proteina(id, sem) {
    const d = window.PDB[id];
    const ca = d.ca.map(a => new THREE.Vector3(a[2], a[3], a[4]));
    const centro = ca.reduce((s, v) => s.add(v), new THREE.Vector3()).multiplyScalar(1 / ca.length);
    ca.forEach(v => v.sub(centro));
    const num = d.ca.map(a => a[0]);
    const ss = num.map(n => d.helices.some(([a, b]) => n >= a && n <= b) ? "h" : d.laminas.some(([a, b]) => n >= a && n <= b) ? "e" : "c");
    // cadena desplegada: paseo aleatorio con persistencia (3,8 Å entre Cα)
    const rnd = azar(sem || 7), des = []; let dir = new THREE.Vector3(1, 0.2, 0).normalize(), p = new THREE.Vector3();
    for (let i = 0; i < ca.length; i++) {
      des.push(p.clone());
      const r = new THREE.Vector3(rnd() - .5, rnd() - .5, rnd() - .5).multiplyScalar(2.6);
      dir = dir.add(r).normalize(); p = p.clone().add(dir.clone().multiplyScalar(3.8)); if (p.length() > 30) { dir.add(p.clone().normalize().multiplyScalar(-1.2)).normalize(); }
    }
    const cd = des.reduce((s, v) => s.add(v), new THREE.Vector3()).multiplyScalar(1 / des.length); des.forEach(v => v.sub(cd));
    const lat = d.lat.map(a => ({ res: a[0], rn: a[1], nm: a[2], v: new THREE.Vector3(a[3], a[4], a[5]).sub(centro) }));
    return { ca, des, ss, num, lat };
  }
  const COL_SS = { h: new THREE.Color("#e0604f"), e: new THREE.Color("#2fa69a"), c: new THREE.Color("#b9b6c8") };
  function tubo(pts, ss, radio, u) {
    u = u || 0; const GR = new THREE.Color("#b9b6c8");
    const curva = new THREE.CatmullRomCurve3(pts, false, "catmullrom", 0.5);
    const seg = pts.length * 8, geo = new THREE.TubeGeometry(curva, seg, radio, 10, false);
    const col = [], n = geo.attributes.position.count, anillo = 11;
    for (let i = 0; i < n; i++) { const k = Math.floor(i / anillo) / seg; const r = Math.min(pts.length - 1, Math.round(k * (pts.length - 1))); const c = COL_SS[ss[r]].clone().lerp(GR, Math.min(1, u * 1.3)); col.push(c.r, c.g, c.b); }
    geo.setAttribute("color", new THREE.Float32BufferAttribute(col, 3));
    return geo;
  }

  // ===================== ESCENARIOS =====================
  const ESC = {};

  // --- Fluorímetro: lámpara → monocromador de excitación → cubeta → emisión a 90° → monocromador de emisión → detector ---
  ESC.fluorimetro = function (e, caja, T) {
    const esc = new THREE.Scene(), cam = new THREE.PerspectiveCamera(38, W / H, 0.1, 500);
    esc.add(new THREE.HemisphereLight(0xffffff, 0xd8d2c4, 1.3)); const dl = new THREE.DirectionalLight(0xffffff, 1.6); dl.position.set(10, 20, 14); esc.add(dl);
    const mat = (c, o) => new THREE.MeshStandardMaterial(Object.assign({ color: c, roughness: .55, metalness: .05 }, o || {}));
    const caja3 = (w, h, d, c, x, y, z, o) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat(c, o)); m.position.set(x, y, z); esc.add(m); return m; };
    // mesa
    caja3(44, 0.6, 26, "#efe9dc", 0, -2.6, 0);
    // lámpara
    caja3(4, 4, 4, "#5b5b70", -16, 0, 0); const bombilla = new THREE.Mesh(new THREE.SphereGeometry(1.1, 24, 16), new THREE.MeshBasicMaterial({ color: 0xfff6d8 })); bombilla.position.set(-16, 0.6, 2.2); esc.add(bombilla);
    // monocromador de excitación (caja translúcida con prisma)
    const mono1 = caja3(6, 4, 5, "#c9c2e6", -8, 0, 0, { transparent: true, opacity: .35 });
    const prisma = new THREE.Mesh(new THREE.CylinderGeometry(1.3, 1.3, 2.4, 3), mat("#e8f4ff", { transparent: true, opacity: .7 })); prisma.position.set(-8, 0, 0); esc.add(prisma);
    // abanico de colores dentro del monocromador
    const arco = []; const cols = ["#7b3fe4", "#3f5fe4", "#2fb0e4", "#3fd16b", "#f2d33a", "#f28a2a", "#e0412f"];
    cols.forEach((c, k) => { const l = new THREE.Mesh(new THREE.CylinderGeometry(.08, .08, 3.2, 6), new THREE.MeshBasicMaterial({ color: c, transparent: true, opacity: 0 })); l.rotation.z = Math.PI / 2; l.rotation.y = (k - 3) * 0.09; l.position.set(-6.2, 0, (k - 3) * 0.15); esc.add(l); arco.push(l); });
    // cubeta
    const cub = caja3(2.4, 4.4, 2.4, "#dff0ff", 0, 0.2, 0, { transparent: true, opacity: .35 });
    const liq = caja3(2.1, 3.2, 2.1, "#bfe0ff", 0, -0.35, 0, { transparent: true, opacity: .55, emissive: new THREE.Color("#3f6fff"), emissiveIntensity: 0 });
    // moléculas de proteína en la cubeta (bolitas)
    const rnd = azar(3), mols = [];
    for (let k = 0; k < 14; k++) { const m = new THREE.Mesh(new THREE.SphereGeometry(.16, 12, 8), mat("#c9b0ff", { emissive: new THREE.Color("#5a78ff"), emissiveIntensity: 0 })); m.position.set((rnd() - .5) * 1.7, -0.35 + (rnd() - .5) * 2.6, (rnd() - .5) * 1.7); m.userData.f = rnd() * 6; esc.add(m); mols.push(m); }
    // monocromador de emisión y detector (a 90°, hacia +z)
    const mono2 = caja3(5, 4, 5, "#c2e6d6", 0, 0, -8, { transparent: true, opacity: .35 });
    const det = caja3(4, 4, 3.6, "#4b5b6a", 0, 0, -14);
    // pantalla del detector con un mini espectro
    const lienzo = document.createElement("canvas"); lienzo.width = 256; lienzo.height = 160; const tex = new THREE.CanvasTexture(lienzo);
    const pant = new THREE.Mesh(new THREE.PlaneGeometry(3.2, 2), new THREE.MeshBasicMaterial({ map: tex })); pant.position.set(0, 0.2, -12.15); esc.add(pant);
    // haces
    const haz = (c, r) => new THREE.Mesh(new THREE.CylinderGeometry(r, r, 1, 12), new THREE.MeshBasicMaterial({ color: c, transparent: true, opacity: 0 }));
    const hBlanco = haz("#fff3c4", .22); hBlanco.rotation.z = Math.PI / 2; esc.add(hBlanco);
    const hExc = haz("#7b3fe4", .2); hExc.rotation.z = Math.PI / 2; esc.add(hExc);
    const hEmi = haz("#3f7bff", .2); hEmi.rotation.x = Math.PI / 2; esc.add(hEmi);
    const hDet = haz("#3f7bff", .16); hDet.rotation.x = Math.PI / 2; esc.add(hDet);
    const rayos = []; for (let k = 0; k < 10; k++) { const r = haz("#5a8cff", .07); const a = k / 10 * Math.PI * 2; r.userData.a = a; esc.add(r); rayos.push(r); }
    const estira = (m, a, b, p, eje) => { const L = (b - a) * p; m.scale.y = Math.max(0.001, Math.abs(L)); m.position[eje] = a + L / 2; };
    const et = capaEtiquetas(caja);
    const B = j => T[Math.min(j, T.length - 1)];
    const GE = grafica(et.svg, 800, 110, 360, 210, { x: "λ de emisión (nm)", y: "Intensidad", x0: 300, x1: 420, y0: 0, y1: 1.15, marcasX: [300, 340, 380, 420], titulo: "Lo que registra el detector" });
    GE.g.setAttribute("opacity", 0);
    const curE = GE.mk("path", { fill: "none", stroke: C.azul, "stroke-width": 4.5 });
    const gE = GE.mk("line", { stroke: C.rojo, "stroke-width": 2, "stroke-dasharray": "5 5", opacity: 0 });
    const tE = GE.tx("máx ≈ 340 nm", { "text-anchor": "middle", fill: C.rojo, "font-weight": 800, opacity: 0 });
    const barr = GE.mk("line", { stroke: C.verde, "stroke-width": 3, opacity: 0 });
    return function (lt) {
      // cámara: vista general girando despacio, luego se acerca a la cubeta y al final mira el detector
      const giro = 0.45 + 0.12 * Math.sin(lt * 0.15);
      let objetivo = new THREE.Vector3(-4, 0, -4), dist = 44, alt = 22, ang = giro;
      const pC = entre(lt, B(2), 2) * (1 - entre(lt, B(4), 2)), pD = entre(lt, B(4), 2);
      objetivo.lerp(new THREE.Vector3(0, 0, 0), pC); dist = mezcla(dist, 18, pC); alt = mezcla(alt, 8, pC);
      objetivo.lerp(new THREE.Vector3(0, 0, -8), pD); dist = mezcla(dist, 30, pD); ang = mezcla(ang, 0.55, pD); alt = mezcla(alt, 13, pD);
      cam.position.set(objetivo.x + dist * Math.sin(ang), objetivo.y + alt, objetivo.z + dist * Math.cos(ang)); cam.lookAt(objetivo);
      // luz blanca de la lámpara → monocromador
      const pL = entre(lt, B(1) + 0.3, 1.2); estira(hBlanco, -14, -8, pL, "x"); hBlanco.material.opacity = .85 * pL;
      arco.forEach((l, k) => { l.material.opacity = entre(lt, B(1) + 1.2 + k * .08, .5) * .9; });
      bombilla.material.color.set(pL > 0 ? 0xffffff : 0xfff6d8);
      // solo sale el violeta (295 nm) hacia la cubeta
      const pE = entre(lt, B(1) + 2.6, 1.5); estira(hExc, -5, 0, pE, "x"); hExc.material.opacity = .9 * pE;
      // las moléculas se excitan y emiten en todas direcciones
      const pG = entre(lt, B(2) + 1.0, 1.5);
      liq.material.emissiveIntensity = 0.5 * pG;
      mols.forEach((m, k) => { const pul = 0.5 + 0.5 * Math.sin(lt * 4 + m.userData.f); m.material.emissiveIntensity = pG * (0.6 + 0.8 * pul); m.position.y += Math.sin(lt * 0.8 + k) * 0.0015; });
      const pR = entre(lt, B(3), 1.2);
      rayos.forEach((r, k) => { const a = r.userData.a + lt * 0.05, L = 1 + 4 * pR * (0.6 + 0.4 * Math.sin(lt * 3 + k)); r.scale.y = L; r.material.opacity = .55 * pR; r.rotation.set(0, 0, 0); r.rotation.z = Math.PI / 2; r.rotation.y = -a; r.position.set(Math.cos(a) * (1.3 + L / 2), 0.2 * Math.sin(k), Math.sin(a) * (1.3 + L / 2)); });
      // la que sale a 90° entra al monocromador de emisión y al detector
      const pN = entre(lt, B(4) + 0.6, 1.4); estira(hEmi, -1.2, -5.5, pN, "z"); hEmi.material.opacity = .9 * pN;
      const pM = entre(lt, B(4) + 2.0, 1.2); estira(hDet, -10.5, -12.2, pM, "z"); hDet.material.opacity = .9 * pM; hDet.material.color.set("#3f7bff");
      // mini espectro en la pantalla
      const g = lienzo.getContext("2d"); g.fillStyle = "#14261c"; g.fillRect(0, 0, 256, 160);
      const pS = entre(lt, B(5), 2.5);
      g.strokeStyle = "#7dffb0"; g.lineWidth = 4; g.beginPath();
      for (let i = 0; i <= 100 * pS; i++) { const lam = 300 + i * 1.2, y = Math.exp(-Math.pow((lam - 340) / 22, 2)); const X = 16 + i * 2.24, Y = 140 - y * 110; i ? g.lineTo(X, Y) : g.moveTo(X, Y); }
      g.stroke(); g.fillStyle = "#7dffb0"; g.font = "bold 18px monospace"; g.fillText(pS > .9 ? "máx ≈ 340 nm" : "", 60, 26); tex.needsUpdate = true;
      const pGE = entre(lt, B(5), .8);
      cam.setViewOffset(W, H, 230 * pGE, 0, W, H);
      renderer().render(esc, cam);
      GE.g.setAttribute("opacity", pGE);
      { const q = Math.max(0, Math.min(1, (lt - B(5) - .6) / 3.2)), lamMax = 300 + 120 * q, pts = [];
        for (let l = 300; l <= lamMax; l += 1.5) pts.push([GE.sx(l), GE.sy(Math.exp(-Math.pow((l - 340) / (l < 340 ? 18 : 28), 2)))]);
        curE.setAttribute("d", pts.length > 1 ? camino(pts) : "");
        barr.setAttribute("x1", GE.sx(lamMax)); barr.setAttribute("x2", GE.sx(lamMax)); barr.setAttribute("y1", 0); barr.setAttribute("y2", GE.h); barr.setAttribute("opacity", q > 0 && q < 1 ? .8 : 0);
        const ok = q > .45 ? 1 : 0; gE.setAttribute("opacity", ok); tE.setAttribute("opacity", ok);
        gE.setAttribute("x1", GE.sx(340)); gE.setAttribute("x2", GE.sx(340)); gE.setAttribute("y1", GE.h); gE.setAttribute("y2", GE.sy(1) - 6);
        tE.setAttribute("x", GE.sx(340)); tE.setAttribute("y", GE.sy(1) - 12); }
      // etiquetas
      const L = (id, v, txt, desde, col, dx, dy) => { const [x, y] = proyecta(v, cam); const op = Array.isArray(desde) ? entre(lt, desde[0], .6) * (1 - entre(lt, desde[1], .6)) : entre(lt, desde, .6); et.pon(id, x, y, txt, op, col, dx, dy); };
      L("lam", new THREE.Vector3(-16, 2, 0), "Lámpara (luz blanca)", [B(1), B(3)], C.tinta, -40, -60);
      L("m1", new THREE.Vector3(-8, 2, 0), "Monocromador: elijo 295 nm", [B(1) + 1.2, B(3)], C.morado, 20, -80);
      L("exc", new THREE.Vector3(-2.5, 0, 0), "Excitación 295 nm (solo Trp)", B(1) + 2.8, C.morado, -30, 70);
      L("cub", new THREE.Vector3(0, 2.4, 0), "Cubeta con la proteína", [B(2), B(5)], C.azul, 40, -60);
      L("emi", new THREE.Vector3(1.6, 0, 1.6), "Emite en todas direcciones", [B(3), B(5)], C.azul, 60, 40);
      L("m2", new THREE.Vector3(2.5, 1, -8), "Monocromador de emisión (a 90°)", [B(4) + .6, B(5)], C.verde, 60, -30);
      L("det", new THREE.Vector3(0, 2, -14), "Detector", B(4) + 2.0, C.tinta, 40, -50);
      
    };
  };

  // --- Desplegamiento real: proteína 3D (PDB) + su espectro de emisión + sigmoide λmax frente a [urea] ---
  ESC.despliegue = function (e, caja, T) {
    const id = e.pdb || "1PGA", trpRes = e.trp || 43;
    const P = proteina(id, 11);
    const esc = new THREE.Scene(), cam = new THREE.PerspectiveCamera(36, W / H, 0.1, 800);
    esc.add(new THREE.HemisphereLight(0xffffff, 0xcfc8b8, 1.25)); const dl = new THREE.DirectionalLight(0xffffff, 1.5); dl.position.set(20, 30, 40); esc.add(dl);
    const grupo = new THREE.Group(); esc.add(grupo);
    const matTubo = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .45, metalness: .05 });
    let malla = new THREE.Mesh(tubo(P.ca, P.ss, 0.9), matTubo); grupo.add(malla);
    // Trp: anillo indol en bolas y palos
    const trp = P.lat.filter(a => a.res === trpRes), caTrp = P.ca[P.num.indexOf(trpRes)].clone();
    const matTrp = new THREE.MeshStandardMaterial({ color: "#f2c230", emissive: new THREE.Color("#6a5cff"), emissiveIntensity: 0, roughness: .35 });
    const bolasTrp = trp.map(a => { const m = new THREE.Mesh(new THREE.SphereGeometry(a.nm.startsWith("N") ? .62 : .55, 18, 12), matTrp); grupo.add(m); return { m, off: a.v.clone().sub(caTrp) }; });
    const brillo = new THREE.PointLight(0x6a5cff, 0, 30); grupo.add(brillo);
    // núcleo hidrofóbico: otras cadenas laterales apolares en gris
    const apol = ["PHE", "TYR", "LEU", "VAL", "ALA"].map(x => x);
    const nucleo = P.lat.filter(a => a.res !== trpRes && ["PHE", "TYR", "LEU"].includes(a.rn)).map(a => { const ia = P.num.indexOf(a.res); const m = new THREE.Mesh(new THREE.SphereGeometry(.45, 12, 8), new THREE.MeshStandardMaterial({ color: "#9a97a8", roughness: .6 })); grupo.add(m); return { m, ia, off: a.v.clone().sub(P.ca[ia]) }; });
    // agua
    const rnd = azar(5), aguas = [];
    for (let k = 0; k < 46; k++) {
      const g = new THREE.Group(); const o = new THREE.Mesh(new THREE.SphereGeometry(.55, 12, 8), new THREE.MeshStandardMaterial({ color: "#e0412f", roughness: .4 }));
      const h1 = new THREE.Mesh(new THREE.SphereGeometry(.32, 10, 6), new THREE.MeshStandardMaterial({ color: "#ffffff" })), h2 = h1.clone();
      h1.position.set(.55, .35, 0); h2.position.set(-.55, .35, 0); g.add(o, h1, h2);
      const dir = new THREE.Vector3(rnd() - .5, rnd() - .5, rnd() - .5).normalize();
      g.userData = { dir, r: 21 + rnd() * 9, f: rnd() * 6, cerca: k < 9 ? new THREE.Vector3(rnd() - .5, rnd() - .5, rnd() - .5).normalize().multiplyScalar(3.4) : null };
      grupo.add(g); aguas.push(g);
    }
    // gráficas
    const et = capaEtiquetas(caja);
    const G1 = grafica(et.svg, 760, 80, 400, 200, { x: "λ de emisión (nm)", y: "Intensidad", x0: 300, x1: 420, y0: 0, y1: 1.15, marcasX: [300, 330, 350, 400], titulo: "Espectro de emisión del Trp" });
    const nat = G1.mk("path", { fill: "none", stroke: C.morado, "stroke-width": 3, "stroke-dasharray": "7 6", opacity: 0 });
    const act = G1.mk("path", { fill: "none", stroke: C.azul, "stroke-width": 4.5 });
    const guia = G1.mk("line", { stroke: C.rojo, "stroke-width": 2, "stroke-dasharray": "5 5" });
    const lmx = G1.tx("", { x: 0, y: -2, "text-anchor": "middle", fill: C.rojo, "font-weight": 800 });
    const G2 = grafica(et.svg, 760, 80, 400, 200, { x: "[urea] (M)", y: "λmax (nm)", x0: 0, x1: 8, y0: 325, y1: 356, marcasX: [0, 2, 4, 6, 8], marcasY: [330, 340, 350], titulo: "Curva de desplegamiento" });
    G2.g.setAttribute("opacity", 0);
    const sig = G2.mk("path", { fill: "none", stroke: C.verde, "stroke-width": 4 });
    const pts = []; for (let k = 0; k <= 16; k++) pts.push(G2.mk("circle", { r: 6, fill: C.verde, opacity: 0 }));
    const cmV = G2.mk("line", { stroke: C.rojo, "stroke-width": 2.5, "stroke-dasharray": "6 5", opacity: 0 }), cmH = G2.mk("line", { stroke: C.rojo, "stroke-width": 2.5, "stroke-dasharray": "6 5", opacity: 0 });
    const cmT = G2.tx("Cm", { "text-anchor": "middle", fill: C.rojo, "font-size": 24, "font-weight": 800, opacity: 0 });
    const zonas = [G2.tx("plegada", { x: 40, y: 160, fill: C.morado, opacity: 0 }), G2.tx("desplegada", { x: 300, y: 30, fill: C.azul, opacity: 0 })];
    const CM = e.cm || 4, fr = u => 1 / (1 + Math.exp(-(u - CM) * 2.2)); // fracción desplegada (curva dibujada para explicar)
    const B = j => T[Math.min(j, T.length - 1)];
    const espectro = (lmax, I) => { const p = []; for (let l = 300; l <= 420; l += 2) { const s = l < lmax ? 17 : 27; p.push([G1.sx(l), G1.sy(I * Math.exp(-Math.pow((l - lmax) / s, 2)))]); } return camino(p); };
    const guion = e.pasos || {}; // claves: despliega (frase), curva (frase), cm (frase), vuelta (frase)
    const bD = guion.despliega ?? 2, bC = guion.curva ?? 4, bM = guion.cm ?? 6;
    let uAnt = -1; const this_agua = { k: 20 };
    return function (lt) {
      // u = fracción desplegada de la molécula que vemos
      let u, urea = 0;
      const pCurva = entre(lt, B(bC), 0.8);
      if (lt < B(bC)) { u = entre(lt, B(bD) + 0.5, 5) * (1 - entre(lt, B(bD + 1) + 0.5, 3)); }
      else { urea = 8 * Math.max(0, Math.min(1, (lt - B(bC) - 1) / Math.max(4, (B(bM) - B(bC) - 1.5)))); u = fr(urea); }
      // cadena
      const pts3 = P.ca.map((v, i) => { const w = Math.min(1, Math.max(0, u * 1.25 - (i % 7) * 0.02)); return v.clone().lerp(P.des[i], suave(w)).add(new THREE.Vector3(Math.sin(lt * 1.7 + i), Math.cos(lt * 1.3 + i * .7), Math.sin(lt + i * 1.3)).multiplyScalar(0.15 + 0.5 * u)); });
      if (Math.abs(u - uAnt) > 1e-3 || true) { malla.geometry.dispose(); malla.geometry = tubo(pts3, P.ss, 0.9, u); uAnt = u; }
      const ia = P.num.indexOf(trpRes), dT = pts3[ia].clone().sub(caTrp);
      const trpCentro = new THREE.Vector3();
      bolasTrp.forEach(b => { b.m.position.copy(caTrp).add(b.off).add(dT); trpCentro.add(b.m.position); }); trpCentro.multiplyScalar(1 / bolasTrp.length);
      nucleo.forEach(n => n.m.position.copy(pts3[n.ia]).add(n.off));
      // brillo del Trp: color según λ (330 violeta → 350 azul)
      const pExc = entre(lt, B(1), 1);
      const lam = 330 + 20 * u, I = 1 - 0.38 * u;
      const col = new THREE.Color("#6a4cff").lerp(new THREE.Color("#2f8cff"), u);
      matTrp.emissive.copy(col); matTrp.emissiveIntensity = pExc * (0.55 + 0.35 * Math.sin(lt * 5)) * I;
      brillo.color.copy(col); brillo.intensity = pExc * 60 * I; brillo.position.copy(trpCentro);
      // agua: lejos cuando está plegada; las más cercanas rodean al Trp al exponerse
      aguas.forEach((a, k) => {
        const d = a.userData, lejos = d.dir.clone().multiplyScalar(d.r + 2 * Math.sin(lt * .5 + d.f));
        a.position.copy(d.cerca ? lejos.lerp(trpCentro.clone().add(d.cerca), suave(u * 1.2 - 0.1)) : lejos.multiplyScalar(1 + 0.35 * u));
        a.rotation.set(lt * .7 + d.f, lt * .5 + k, 0);
      });
      // cámara: la proteína a la izquierda, girando despacio
      const zoom = mezcla(1, 1.35, entre(lt, B(1), 2) * (1 - entre(lt, B(bD), 2)));
      const R0 = mezcla(58, 78, u) / zoom;
      cam.position.set(R0 * Math.sin(lt * 0.18), 10 + 6 * Math.sin(lt * .1), R0 * Math.cos(lt * 0.18));
      cam.lookAt(0, 0, 0); cam.setViewOffset(W, H, 250, 0, W, H); // desplaza la proteína hacia la izquierda
      grupo.rotation.y = 0;
      renderer().render(esc, cam);
      // gráfica 1: espectro
      const pG1 = entre(lt, B(1) + 1, 1.5) * (1 - pCurva);
      G1.g.setAttribute("opacity", pG1);
      nat.setAttribute("d", espectro(330, 1)); nat.setAttribute("opacity", u > 0.05 ? .8 : 0);
      act.setAttribute("d", espectro(lam, I)); act.setAttribute("stroke", u > .5 ? C.azul : C.morado);
      guia.setAttribute("x1", G1.sx(lam)); guia.setAttribute("x2", G1.sx(lam)); guia.setAttribute("y1", G1.h); guia.setAttribute("y2", G1.sy(I) - 8);
      lmx.setAttribute("x", G1.sx(lam)); lmx.setAttribute("y", G1.sy(I) - 14); lmx.textContent = "máx " + Math.round(lam) + " nm";
      // gráfica 2: sigmoide con puntos que aparecen según sube la urea
      G2.g.setAttribute("opacity", entre(lt, B(bC) + 0.7, 0.6));
      const cur = []; for (let x = 0; x <= urea + 1e-6; x += 0.1) cur.push([G2.sx(x), G2.sy(330 + 20 * fr(x))]);
      sig.setAttribute("d", cur.length > 1 ? camino(cur) : "");
      pts.forEach((c, k) => { const x = k * 0.5; c.setAttribute("cx", G2.sx(x)); c.setAttribute("cy", G2.sy(330 + 20 * fr(x))); c.setAttribute("opacity", urea >= x ? 1 : 0); });
      const pCm = entre(lt, B(bM), 1);
      [cmV, cmH].forEach(l => l.setAttribute("opacity", pCm));
      cmV.setAttribute("x1", G2.sx(CM)); cmV.setAttribute("x2", G2.sx(CM)); cmV.setAttribute("y1", G2.h); cmV.setAttribute("y2", G2.sy(340));
      cmH.setAttribute("x1", 0); cmH.setAttribute("x2", G2.sx(CM)); cmH.setAttribute("y1", G2.sy(340)); cmH.setAttribute("y2", G2.sy(340));
      cmT.setAttribute("x", G2.sx(CM) + 26); cmT.setAttribute("y", G2.h - 10); cmT.setAttribute("opacity", pCm);
      zonas[0].setAttribute("opacity", entre(lt, B(bC) + 2, 1)); zonas[1].setAttribute("opacity", urea > 6 ? 1 : 0);
      // etiquetas 3D
      const L = (idE, v, txt, op, col, dx, dy) => { const [x, y] = proyecta(v, cam); et.pon(idE, x, y, txt, op, col, dx, dy); };
      L("trp", trpCentro, u < .5 ? "Trp43 (enterrado)" : "Trp43 (expuesto al agua)", entre(lt, B(1), .8), C.naranja, -40, -70);
      const iH = P.num.indexOf(29), iE = P.num.indexOf(4);
      L("hel", pts3[iH], "hélice α", entre(lt, B(0) + 1, .8) * (1 - u), C.rojo, -90, -40);
      L("lam", pts3[iE], "lámina β", entre(lt, B(0) + 1.5, .8) * (1 - u), "#1f8a80", -80, 50);
      { const px = a => proyecta(a.position, cam)[0]; const okA = a => { const [x, y] = proyecta(a.position, cam); return x > 90 && x < 640 && y > 80 && y < H - 60; };
        if (!okA(aguas[this_agua.k])) { let best = 0, bd = 1e9; aguas.forEach((a, k) => { const [x, y] = proyecta(a.position, cam); const d = Math.hypot(x - 520, y - 150); if (okA(a) && d < bd) { bd = d; best = k; } }); this_agua.k = best; } }
      L("agu", aguas[this_agua.k].position, "agua", entre(lt, B(0) + 2, .8), C.rojo, 40, -30);
      if (nucleo.length) L("nuc", nucleo[0].m.position, "núcleo hidrofóbico", entre(lt, B(1) + 2, .8) * (1 - u), C.gris, -100, 60);
    };
  };

  // ---------- integración con escena.html ----------
  window.construyeTres = function (e, cuerpo, anim, beatsIni) {
    const caja = document.createElement("div"); caja.className = "tres-lienzo"; caja.style.cssText = "position:absolute;inset:0"; cuerpo.appendChild(caja);
    const lienzo = document.createElement("canvas"); lienzo.width = W; lienzo.height = H; lienzo.style.cssText = "position:absolute;inset:0;width:100%;height:100%";
    caja.appendChild(lienzo); const g2 = lienzo.getContext("2d");
    const paso = ESC[e.escenario](e, caja, beatsIni);
    anim.push({ tipo: "fn", fn: lt => { paso(lt); g2.clearRect(0, 0, W, H); g2.drawImage(renderer().domElement, 0, 0); } });
  };
})();
