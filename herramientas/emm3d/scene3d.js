// Dibujos 3D de PROCESOS (no de proteínas concretas) con three.js en Chromium, con etiquetas.
// Uso: node scene3d.js escenas.js outdir [nombre1 nombre2 ...]
// escenas.js exporta { nombre: { w, h, build: function(T, S, H) {...; return {cam:[x,y,z], target:[x,y,z], fov, labels:[...], title} } } }
// Las funciones build se ejecutan DENTRO del navegador (se pasan como texto).
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
const scenes = require(path.resolve(process.argv[2]));
const out = process.argv[3]; fs.mkdirSync(out, { recursive: true });
const only = process.argv.slice(4);
const lib = fs.readFileSync(path.join(__dirname, 'node_modules/three/build/three.min.js'), 'utf8');

// Ayudas que viven en el navegador
const helpers = `
window.mkH = function(T, S){
  const H = {};
  const mat = (c, o={}) => new T.MeshStandardMaterial(Object.assign({color:c, roughness:0.45, metalness:0.05}, o));
  H.mat = mat;
  H.glass = (c='#bfe3ff', op=0.18) => new T.MeshPhysicalMaterial({color:c, transparent:true, opacity:op, roughness:0.05, metalness:0, depthWrite:false, side:T.DoubleSide});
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
    await p.setContent(`<html><head><style>
      body{margin:0;background:white;font-family:'DejaVu Sans',Arial,sans-serif}
      #wrap{position:relative;width:${W}px;height:${Hh}px;overflow:hidden}
      .lab{position:absolute;font-size:15px;line-height:1.22;color:#111;background:rgba(255,255,255,0.93);border:1.3px solid #444;border-radius:6px;padding:4px 7px;max-width:250px}
      .lab b{color:#000} .tit{position:absolute;left:14px;top:8px;font-size:19px;font-weight:bold;color:#222}
      .num{display:inline-block;background:#222;color:#fff;border-radius:50%;width:21px;height:21px;text-align:center;line-height:21px;font-size:13px;margin-right:5px;font-weight:bold}
      svg{position:absolute;left:0;top:0}
    </style></head><body><div id="wrap"></div><script>${lib}</script><script>${helpers}</script></body></html>`);
    const ok = await p.evaluate(([src, W, Hh]) => {
      const T = THREE; const S = new T.Scene(); S.background = new T.Color('#ffffff');
      const H = mkH(T, S);
      const build = eval('(' + src + ')');
      const r = build(T, S, H);
      S.add(new T.HemisphereLight('#ffffff', '#b9b9c8', 1.25));
      const dl = new T.DirectionalLight('#ffffff', 1.6); dl.position.set(...(r.light || [5, 9, 7])); S.add(dl);
      const dl2 = new T.DirectionalLight('#ffffff', 0.45); dl2.position.set(-6, 2, -4); S.add(dl2);
      const cam = new T.PerspectiveCamera(r.fov || 35, W / Hh, 0.1, 500); cam.position.set(...r.cam); cam.lookAt(new T.Vector3(...r.target));
      const ren = new T.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); ren.setPixelRatio(2); ren.setSize(W, Hh);
      ren.toneMapping = T.NoToneMapping; ren.outputColorSpace = T.SRGBColorSpace;
      const wrap = document.getElementById('wrap'); wrap.appendChild(ren.domElement); ren.render(S, cam);
      const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); svg.setAttribute('width', W); svg.setAttribute('height', Hh); wrap.appendChild(svg);
      const proj = q => { const v = new T.Vector3(...q).project(cam); return [(v.x + 1) / 2 * W, (1 - v.y) / 2 * Hh]; };
      for (const L of (r.labels || [])) {
        const d = document.createElement('div'); d.className = 'lab'; d.innerHTML = L.t; if (L.w) d.style.maxWidth = L.w + 'px'; if (L.c) d.style.borderColor = L.c;
        wrap.appendChild(d);
        let bx, by;
        if (L.at) { const [x, y] = proj(L.at); bx = x + (L.dx || 0); by = y + (L.dy || 0); } else { bx = L.x; by = L.y; }
        const bw = d.offsetWidth, bh = d.offsetHeight; const left = bx - bw / 2, top = by - bh / 2;
        d.style.left = left + 'px'; d.style.top = top + 'px';
        if (L.at && !L.noline) { const [x, y] = proj(L.at);
          const cx = Math.max(left, Math.min(x, left + bw)), cy = Math.max(top, Math.min(y, top + bh));
          const ln = document.createElementNS('http://www.w3.org/2000/svg', 'line');
          ln.setAttribute('x1', cx); ln.setAttribute('y1', cy); ln.setAttribute('x2', x); ln.setAttribute('y2', y);
          ln.setAttribute('stroke', L.c || '#333'); ln.setAttribute('stroke-width', '1.6'); svg.appendChild(ln);
          const c = document.createElementNS('http://www.w3.org/2000/svg', 'circle'); c.setAttribute('cx', x); c.setAttribute('cy', y); c.setAttribute('r', 3.2); c.setAttribute('fill', L.c || '#333'); svg.appendChild(c); }
      }
      if (r.title) { const t = document.createElement('div'); t.className = 'tit'; t.innerHTML = r.title; wrap.appendChild(t); }
      if (r.svg) svg.insertAdjacentHTML('beforeend', r.svg);
      return true;
    }, [sc.build.toString(), W, Hh]);
    await p.waitForTimeout(150);
    await p.screenshot({ path: path.join(out, name + '.png') });
    console.log(name, ok ? 'ok' : 'fail');
    await p.close();
  }
  await b.close();
})();
