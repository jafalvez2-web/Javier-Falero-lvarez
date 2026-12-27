// SEC realista: (1) columna tal como se ve; (2) superficie de una bola ampliada (red de fibras)
module.exports = {
s_col: { w: 520, h: 900, font: 19, build: function (T, S, H) {
  const tex = (() => { const c = document.createElement('canvas'); c.width = 256; c.height = 1024; const x = c.getContext('2d'); x.fillStyle = '#f3efe6'; x.fillRect(0, 0, 256, 1024);
    for (let i = 0; i < 9000; i++) { const g = 200 + Math.floor(Math.random() * 50); x.fillStyle = `rgb(${g},${g - 6},${g - 18})`; x.beginPath(); x.arc(Math.random() * 256, Math.random() * 1024, 1.3, 0, 7); x.fill(); }
    const t = new T.CanvasTexture(c); t.wrapS = t.wrapT = T.RepeatWrapping; return t; })();
  const bed = (y0, y1, mat) => H.cyl([0, y0, 0], [0, y1, 0], 0.62, '#fff', { material: mat, seg: 64 });
  const white = new T.MeshStandardMaterial({ map: tex, roughness: 0.95 });
  const band = (c) => new T.MeshStandardMaterial({ map: tex, color: c, roughness: 0.9 });
  const mix = (a, b, t) => { const A = new T.Color(a), B = new T.Color(b); return '#' + A.lerp(B, t).getHexString(); };
  const N = 140, y0 = -4.2, y1 = 3.6, dy = (y1 - y0) / N;
  for (let i = 0; i < N; i++) { const y = y0 + (i + .5) * dy; const gR = Math.exp(-0.5 * ((y + 1.95) / 0.32) ** 2), gG = Math.exp(-0.5 * ((y - 0.95) / 0.38) ** 2);
    let c = '#ffffff'; if (gR > 0.02) c = mix('#ffffff', '#d42a2a', gR * 0.95); if (gG > 0.02) c = mix('#ffffff', '#1c9a72', gG * 0.95);
    bed(y0 + i * dy, y0 + (i + 1) * dy + 0.001, c === '#ffffff' ? white : band(c)); }
  H.cyl([0, -4.5, 0], [0, 4.1, 0], 0.72, '#fff', { material: H.glass('#e8f4ff', 0.22), seg: 64, open: true });
  H.cyl([0, 3.6, 0], [0, 4.4, 0], 0.66, '#2b2b2b', { roughness: 0.6 }); H.cyl([0, 4.4, 0], [0, 5.2, 0], 0.1, '#ddd');
  H.cyl([0, -4.6, 0], [0, -4.2, 0], 0.66, '#2b2b2b', { roughness: 0.6 }); H.tube([[0, -4.6, 0], [0, -5.2, 0], [0.5, -5.6, 0], [1.6, -5.6, 0]], 0.08, '#ddd');
  H.box([2.0, -5.6, 0], [0.8, 0.6, 0.6], '#3a3f47');
  return { cam: [0, -0.3, 16.5], target: [0.25, -0.3, 0], fov: 38, labels: [
    { at: [0, 4.8, 0], t: 'entra la muestra con tampón', dx: 0, dy: -18, w: 200, noline: true },
    { at: [0.55, 3.3, 0], t: 'relleno: millones de <b>bolitas</b> de gel (≈ 10–30 µm, como arena fina)', dx: 150, dy: -70, w: 210 },
    { at: [0.55, 0.95, 0], t: 'banda de la proteína <b>pequeña</b>: va <b>retrasada</b>', dx: 150, dy: 0, w: 180, c: '#0f7a5b' },
    { at: [0.55, -1.95, 0], t: 'banda de la proteína <b>grande</b>: va <b>por delante</b>', dx: 150, dy: 0, w: 180, c: '#c01818' },
    { at: [2.0, -5.3, 0], t: 'detector UV (A₂₈₀)', dx: 30, dy: -45, w: 150 },
  ] };
} },
s_beads: { w: 700, h: 640, build: function (T, S, H) {
  const r = H.rnd; const placed = [];
  for (let k = 0; k < 900 && placed.length < 46; k++) { const R = 0.55 + r() * 0.35; const p = [-3.2 + r() * 6.4, -3 + r() * 6, -1.5 + r() * 2.0];
    if (placed.every(q => Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]) > R + q[3] - 0.02)) placed.push([...p, R]); }
  for (const [x, y, z, R] of placed) H.sphere([x, y, z], R, '#efe6cf', { roughness: 0.55, material: new T.MeshPhysicalMaterial({ color: '#efe6cf', roughness: 0.5, transmission: 0, clearcoat: 0.3 }) });
  // flujo de tampón entre las bolitas
  H.tube([[-2.6, 3.6, 0.9], [-1.9, 1.8, 1.1], [-2.3, 0.0, 1.0], [-1.4, -1.8, 1.1], [-1.9, -3.6, 1.0]], 0.05, '#3f8fe0');
  H.cone([-1.95, -3.5, 1.0], [-2.0, -3.95, 1.0], 0.13, '#3f8fe0');
  const b = placed.reduce((a, q) => (q[2] > a[2] && Math.abs(q[0]) < 1.5 && Math.abs(q[1]) < 1.5 ? q : a), placed[0]);
  const ring = new T.Mesh(new T.TorusGeometry(0.32, 0.035, 12, 48), new T.MeshBasicMaterial({ color: '#111' })); ring.position.set(b[0] + 0.15, b[1] + 0.2, b[2] + b[3] + 0.02); S.add(ring);
  window.__ring = [b[0] + 0.15, b[1] + 0.2, b[2] + b[3]];
  return { cam: [0, 0, 11.5], target: [0, 0, 0], fov: 42, labels: [] };
} },
s_zoom: { w: 1400, h: 1000, font: 33, build: function (T, S, H) {
  const r = H.rnd;
  // red de fibras (agarosa/dextrano) por debajo de la superficie y = 0
  for (let i = 0; i < 120; i++) { const p0 = [-4.2 + r() * 8.4, -3.6 + r() * 3.5, -2.2 + r() * 4.4]; const pts = [p0];
    for (let k = 0; k < 3; k++) { const q = pts[pts.length - 1]; pts.push([q[0] + (r() - .5) * 1.6, Math.min(-0.05, q[1] + (r() - .5) * 1.6), q[2] + (r() - .5) * 1.6]); }
    H.tube(pts, 0.035, '#cdb98a', { roughness: 0.8, seg: 30 }); }
  // proteína grande: fuera, no cabe
  H.blob([0.6, 1.2, 0.6], 0.95, '#d83a3a', { bump: 0.14, seed: 3 });
  H.tube([[-3.2, 3.2, 0.6], [-1.0, 1.7, 0.6], [0.0, 1.25, 0.6]], 0.03, '#d83a3a'); H.tube([[1.3, 1.6, 0.6], [2.6, 2.4, 0.6], [3.8, 2.9, 0.6]], 0.03, '#d83a3a');
  H.cone([3.6, 2.8, 0.6], [4.0, 3.0, 0.6], 0.09, '#d83a3a');
  // proteínas pequeñas: dentro de la red
  for (const p of [[-2.6, -0.9, 0.8], [-1.2, -2.0, 1.0], [1.9, -1.4, 0.9], [3.0, -0.6, 1.2], [-0.3, -0.7, 1.3]]) H.blob(p, 0.28, '#13b886', { bump: 0.2, seed: p[0], emissive: '#0a6', emissiveIntensity: 0.25 });
  H.tube([[-3.6, 1.6, 1.0], [-2.9, 0.3, 0.9], [-2.6, -0.9, 0.8], [-1.6, -1.4, 1.0], [-1.2, -2.0, 1.0]], 0.025, '#22a37b');
  return { cam: [0, 4.6, 12.9], target: [0, -0.4, 0], fov: 44, light: [3, 10, 8], labels: [
    { at: [-3.4, -1.6, 1.5], t: 'dentro de una bolita: una <b>red de fibras</b> (agarosa o dextrano), como una esponja. Los <b>poros</b> son los huecos entre fibras', dx: 150, dy: 300, w: 560 },
    { at: [0.6, 2.1, 0.6], t: 'proteína <b>grande</b>: más grande que los huecos → <b>rebota</b> y sigue con el tampón por fuera de las bolitas', dx: 368, dy: -205, w: 520, c: '#c01818' },
    { at: [-1.2, -2.0, 1.0], t: 'proteína <b>pequeña</b>: se mete por los huecos y pasa un rato dentro → se <b>retrasa</b>', dx: -406, dy: -460, w: 350, c: '#0f7a5b' },
  ] };
} },
};
