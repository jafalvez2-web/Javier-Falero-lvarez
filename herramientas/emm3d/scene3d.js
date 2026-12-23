// Dibujos 3D de PROCESOS (no de proteínas concretas) con three.js en Chromium, con etiquetas.
// Uso: node scene3d.js escenas.js outdir [nombre1 nombre2 ...]
// escenas.js exporta { nombre: { w, h, build: function(T, S, H) {...; return {cam:[x,y,z], target:[x,y,z], fov, labels:[...], title} } } }
// Las funciones build se ejecutan DENTRO del navegador (se pasan como texto).
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
const scenes = require(path.resolve(process.argv[2]));
const out = process.argv[3]; fs.mkdirSync(out, { recursive: true });
const only = process.argv.slice(4);
const TH = path.join(__dirname, 'node_modules/three');

// Ayudas que viven en el navegador
const helpers = `
window.mkH = function(T, S){
  const H = {};
  const mat = (c, o={}) => new T.MeshPhysicalMaterial(Object.assign({color:c, roughness:0.38, metalness:0.0, clearcoat:0.25, clearcoatRoughness:0.35}, o));
  H.mat = mat;
  H.glass = (c='#bfe3ff', op=0.18) => new T.MeshPhysicalMaterial({color:c, transparent:true, opacity:op, roughness:0.04, metalness:0, depthWrite:false, side:T.DoubleSide, clearcoat:1, clearcoatRoughness:0.05, envMapIntensity:1.4});
  H.add = (m) => { S.add(m); return m; };
  H.sphere = (p, r, c, o={}) => { const m = new T.Mesh(new T.SphereGeometry(r, 40, 28), o.material || mat(c, o)); m.position.set(...p); return H.add(m); };
  H.box = (p, s, c, o={}) => { const m = new T.Mesh(new T.BoxGeometry(...s), o.material || mat(c, o)); m.position.set(...p); if (o.rot) m.rotation.set(...o.rot); return H.add(m); };
  // cilindro entre dos puntos
  H.cyl = (a, b, r, c, o={}) => {
    const A = new T.Vector3(...a), B = new T.Vector3(...b), d = B.clone().sub(A), L = d.length();
    const g = new T.CylinderGeometry(o.r2 !== undefined ? o.r2 : r, r, L, o.seg || 40, 1, !!o.open);
    const m = new T.Mesh(g, o.material || mat(c, o));
    m.position.copy(A.clone().add(B).multiplyScalar(0.5));
    m.quaternion.setFromUnitVectors(new T.Vector3(0,1,0), d.clone().normalize());
    return H.add(m);
  };
  H.cone = (a, b, r, c, o={}) => H.cyl(a, b, r, c, Object.assign({r2:0}, o));
  H.arrow = (a, b, r, c, o={}) => {
    const A = new T.Vector3(...a), B = new T.Vector3(...b), d = B.clone().sub(A), L = d.length(); const hl = o.head || Math.min(L*0.3, r*6);
    const M = A.clone().add(d.clone().normalize().multiplyScalar(L - hl));
    H.cyl(a, M.toArray(), r, c, o); return H.cone(M.toArray(), b, r*2.6, c, o);
  };
  H.tube = (pts, r, c, o={}) => {
    const curve = new T.CatmullRomCurve3(pts.map(p => new T.Vector3(...p)));
    const m = new T.Mesh(new T.TubeGeometry(curve, o.seg || 200, r, 16, false), o.material || mat(c, o)); return H.add(m);
  };
  // fotón: línea ondulada de a a b con flecha
  H.photon = (a, b, c, o={}) => {
    const A = new T.Vector3(...a), B = new T.Vector3(...b), d = B.clone().sub(A), L = d.length(), u = d.clone().normalize();
    let n = new T.Vector3(0,0,1).cross(u); if (n.length() < 0.1) n = new T.Vector3(0,1,0).cross(u); n.normalize();
    if (o.normal) n = new T.Vector3(...o.normal).normalize();
    const waves = o.waves || 5, amp = o.amp || 0.18, pts = [], N = 160, Lw = L - (o.head || 0.35);
    for (let i = 0; i <= N; i++) { const t = i/N; const s = Math.sin(t*waves*2*Math.PI) * amp * Math.min(1, t*6, (1-t)*6);
      pts.push(A.clone().add(u.clone().multiplyScalar(t*Lw)).add(n.clone().multiplyScalar(s)).toArray()); }
    H.tube(pts, o.r || 0.045, c, {emissive:c, emissiveIntensity:0.35});
    const end = A.clone().add(u.clone().multiplyScalar(Lw));
    return H.cone(end.toArray(), b, (o.r || 0.045)*3, c, {emissive:c, emissiveIntensity:0.35});
  };
  // texto plano en 3D (sprite), para cargas "+", "−", etc.
  H.txt = (s, p, size, c='#000', o={}) => {
    const ratio = Math.max(1, s.length * 0.62); const cv = document.createElement('canvas'); cv.width = Math.round(256*ratio); cv.height = 256; const x = cv.getContext('2d');
    x.font = (o.bold === false ? '' : 'bold ') + '190px DejaVu Sans, Arial'; x.textAlign = 'center'; x.textBaseline = 'middle';
    if (o.bg) { x.fillStyle = o.bg; x.beginPath(); x.arc(128,128,120,0,7); x.fill(); }
    x.fillStyle = c; x.fillText(s, cv.width/2, 138);
    const sp = new T.Sprite(new T.SpriteMaterial({map: new T.CanvasTexture(cv), depthTest: o.depthTest !== false, transparent:true}));
    sp.position.set(...p); sp.scale.set(size*ratio, size, 1); return H.add(sp);
  };
  H.group = () => { const g = new T.Group(); S.add(g); return g; };
  H.rnd = (() => { let s = 12345; return () => (s = (s * 16807) % 2147483647) / 2147483647; })();
  // "proteína" globular abultada (esfera deformada)
  H.blob = (p, r, c, o={}) => {
    const g = new T.SphereGeometry(r, 64, 48); const pos = g.attributes.position; const seed = o.seed || 1;
    for (let i = 0; i < pos.count; i++) { const v = new T.Vector3().fromBufferAttribute(pos, i); const n = v.clone().normalize();
      const k = 1 + (o.bump || 0.12) * (Math.sin(n.x*5+seed)*Math.sin(n.y*4+2*seed)*Math.sin(n.z*6+seed*0.5)); v.copy(n.multiplyScalar(r*k)); pos.setXYZ(i, v.x, v.y, v.z); }
    g.computeVertexNormals(); const m = new T.Mesh(g, o.material || mat(c, o)); m.position.set(...p); if (o.scale) m.scale.set(...o.scale); return H.add(m);
  };
  // hélice alfa como cinta enrollada (tubo helicoidal)
  H.helix = (a, b, R, c, o={}) => {
    const A = new T.Vector3(...a), B = new T.Vector3(...b), d = B.clone().sub(A), L = d.length(), u = d.clone().normalize();
    let n1 = new T.Vector3(0,0,1).cross(u); if (n1.length() < 0.1) n1 = new T.Vector3(1,0,0).cross(u); n1.normalize(); const n2 = u.clone().cross(n1);
    const turns = o.turns || L/0.55, pts = [];
    for (let i = 0; i <= 300; i++) { const t = i/300, ph = t*turns*2*Math.PI;
      pts.push(A.clone().add(u.clone().multiplyScalar(t*L)).add(n1.clone().multiplyScalar(R*Math.cos(ph))).add(n2.clone().multiplyScalar(R*Math.sin(ph))).toArray()); }
    return H.tube(pts, o.r || R*0.28, c, o);
  };
  return H;
};`;

(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  for (const [name, sc] of Object.entries(scenes)) {
    if (only.length && !only.includes(name)) continue;
    const W = sc.w || 1100, Hh = sc.h || 640;
    const p = await b.newPage({ viewport: { width: W, height: Hh }, deviceScaleFactor: 2 });
    p.on('pageerror', e => console.log(name, 'ERR', e.message));
    await p.route('http://emm.local/**', route => {
      const u = new URL(route.request().url()).pathname;
      if (u === '/index.html') return route.fulfill({ contentType: 'text/html', body: html });
      const f = u.startsWith('/jsm/') ? path.join(TH, 'examples', u) : path.join(TH, 'build', u);
      route.fulfill({ contentType: 'application/javascript', body: fs.readFileSync(f, 'utf8') });
    });
    const html = `<html><head><style>
      body{margin:0;background:white;font-family:'DejaVu Sans',Arial,sans-serif}
      #wrap{position:relative;width:${W}px;height:${Hh}px;overflow:hidden}
      .lab{position:absolute;font-size:${sc.font || 21}px;line-height:1.22;color:#1a1a1a;background:rgba(255,255,255,0.95);border:1px solid #8a8a8a;border-radius:5px;padding:4px 8px;max-width:${sc.font ? 250 : 330}px;box-shadow:0 1px 3px rgba(0,0,0,0.12)}
      .lab b{color:#000} .tit{position:absolute;left:14px;top:8px;font-size:19px;font-weight:bold;color:#222}
      .num{display:inline-block;background:#333;color:#fff;border-radius:50%;width:1.35em;height:1.35em;text-align:center;line-height:1.35em;font-size:0.85em;margin-right:5px;font-weight:bold}
      svg{position:absolute;left:0;top:0}
    </style>
    <script type="importmap">{"imports":{"three":"/three.module.js","three/addons/":"/jsm/"}}</script></head>
    <body><div id="wrap"></div><script>${helpers}</script>
    <script type="module">import * as THREE from 'three'; import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
      window.THREE = THREE; window.RoomEnvironment = RoomEnvironment; window.__ready = true;</script></body></html>`;
    await p.goto('http://emm.local/index.html'); await p.waitForFunction(() => window.__ready === true);
    const ok = await p.evaluate(([src, W, Hh, WS]) => {
      const T = THREE; const S = new T.Scene(); S.background = new T.Color('#ffffff');
      const H = mkH(T, S);
      const build = eval('(' + src + ')');
      const r = build(T, S, H);
      const ren = new T.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); ren.setPixelRatio(2); ren.setSize(W, Hh);
      ren.toneMapping = T.ACESFilmicToneMapping; ren.toneMappingExposure = r.exposure || 1.05; ren.outputColorSpace = T.SRGBColorSpace;
      ren.shadowMap.enabled = true; ren.shadowMap.type = T.PCFSoftShadowMap;
      const pm = new T.PMREMGenerator(ren); S.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture;
      S.add(new T.HemisphereLight('#ffffff', '#c8c8d2', 0.35));
      const box = new T.Box3().setFromObject(S); const ctr = box.getCenter(new T.Vector3()), sz = box.getSize(new T.Vector3()).length();
      const dl = new T.DirectionalLight('#ffffff', 1.5); const lp = r.light || [5, 9, 7];
      dl.position.set(ctr.x + lp[0], ctr.y + lp[1], ctr.z + lp[2]); dl.target.position.copy(ctr); S.add(dl.target); S.add(dl);
      dl.castShadow = true; dl.shadow.mapSize.set(2048, 2048); dl.shadow.radius = 6; dl.shadow.bias = -0.0005; dl.shadow.normalBias = 0.02;
      Object.assign(dl.shadow.camera, { left: -sz, right: sz, top: sz, bottom: -sz, near: 0.1, far: sz * 4 }); dl.shadow.camera.updateProjectionMatrix();
      S.traverse(o => { if (o.isMesh) { const m = o.material; const tr = m && (m.transparent && m.opacity < 0.6); o.castShadow = !tr && r.shadows !== false; o.receiveShadow = !tr; } });
      if (r.ground !== undefined) { const g = new T.Mesh(new T.PlaneGeometry(sz * 4, sz * 4), new T.ShadowMaterial({ opacity: 0.16 })); g.rotation.x = -Math.PI / 2; g.position.y = r.ground; g.receiveShadow = true; S.add(g); }
      const cam = new T.PerspectiveCamera(r.fov || 35, W / Hh, 0.1, 500); cam.position.set(...r.cam); cam.lookAt(new T.Vector3(...r.target));
      const wrap = document.getElementById('wrap'); wrap.appendChild(ren.domElement); ren.render(S, cam);
      const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); svg.setAttribute('width', W); svg.setAttribute('height', Hh); wrap.appendChild(svg);
      const proj = q => { const v = new T.Vector3(...q).project(cam); return [(v.x + 1) / 2 * W, (1 - v.y) / 2 * Hh]; };
      const items = [];
      for (const L of (r.labels || [])) {
        const d = document.createElement('div'); d.className = 'lab'; d.innerHTML = L.t; if (L.w) d.style.maxWidth = Math.round(L.w * WS) + 'px'; if (L.c) d.style.borderColor = L.c;
        wrap.appendChild(d);
        let bx, by, ax = null;
        if (L.at) { ax = proj(L.at); bx = ax[0] + (L.dx || 0) * (WS > 1 ? 1.15 : 1); by = ax[1] + (L.dy || 0) * (WS > 1 ? 1.15 : 1); } else { bx = L.x; by = L.y; }
        const bw = d.offsetWidth, bh = d.offsetHeight;
        items.push({ L, d, ax, x: bx - bw / 2, y: by - bh / 2, w: bw, h: bh, fixed: !L.at });
      }
      // reparto: separar cajas que se solapan y mantenerlas dentro del lienzo
      const M = 6;
      for (let it = 0; it < 300; it++) {
        let moved = false;
        for (const a of items) { const nx = Math.max(M, Math.min(W - a.w - M, a.x)), ny = Math.max(M, Math.min(Hh - a.h - M, a.y)); if (nx !== a.x || ny !== a.y) { a.x = nx; a.y = ny; moved = true; } }
        for (let i = 0; i < items.length; i++) for (let k = i + 1; k < items.length; k++) {
          const a = items[i], b = items[k];
          const ox = Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x) + M, oy = Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y) + M;
          if (ox > 0 && oy > 0) { moved = true;
            const sa = a.fixed ? 0 : (b.fixed ? 1 : 0.5), sb = 1 - sa;
            if (oy <= ox) { const sg = (a.y + a.h / 2 <= b.y + b.h / 2) ? -1 : 1; a.y += sg * oy * sa; b.y -= sg * oy * sb; }
            else { const sg = (a.x + a.w / 2 <= b.x + b.w / 2) ? -1 : 1; a.x += sg * ox * sa; b.x -= sg * ox * sb; } }
        }
        if (!moved) break;
      }
      for (const a of items) {
        a.d.style.left = a.x + 'px'; a.d.style.top = a.y + 'px';
        if (a.ax && !a.L.noline) { const [x, y] = a.ax; const L = a.L;
          const cx = Math.max(a.x, Math.min(x, a.x + a.w)), cy = Math.max(a.y, Math.min(y, a.y + a.h));
          const ln = document.createElementNS('http://www.w3.org/2000/svg', 'line');
          ln.setAttribute('x1', cx); ln.setAttribute('y1', cy); ln.setAttribute('x2', x); ln.setAttribute('y2', y);
          ln.setAttribute('stroke', L.c || '#555'); ln.setAttribute('stroke-width', '1.4'); svg.appendChild(ln);
          const c = document.createElementNS('http://www.w3.org/2000/svg', 'circle'); c.setAttribute('cx', x); c.setAttribute('cy', y); c.setAttribute('r', 3.4); c.setAttribute('fill', L.c || '#555'); c.setAttribute('stroke', 'white'); c.setAttribute('stroke-width', '1'); svg.appendChild(c); }
      }
      if (r.title && r.showTitle) { const t = document.createElement('div'); t.className = 'tit'; t.innerHTML = r.title; wrap.appendChild(t); }
      if (r.svg) svg.insertAdjacentHTML('beforeend', r.svg);
      return true;
    }, [sc.build.toString(), W, Hh, sc.font ? 1 : 1.35]);
    await p.waitForTimeout(150);
    await p.screenshot({ path: path.join(out, name + '.png') });
    console.log(name, ok ? 'ok' : 'fail');
    await p.close();
  }
  await b.close();
})();
